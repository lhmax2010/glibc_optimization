"""Run one locked dedicated-board session, keeping raw transport and identifiers private."""
import argparse
import base64
import fcntl
import json
from pathlib import Path
import re
import shlex
import struct
import subprocess
import time

HERE = Path(__file__).resolve().parent
quote = shlex.quote

def server_listening():
    # Reading the host socket table avoids implicitly starting a missing SDB server.
    for name in ('/proc/net/tcp', '/proc/net/tcp6'):
        for line in Path(name).read_text().splitlines()[1:]:
            fields = line.split()
            if fields[1].endswith(':65F3') and fields[3] == '0A':
                return True
    return False

def session(args):
    raw = args.raw.resolve()
    raw.mkdir(mode=0o700, parents=True, exist_ok=False)
    settings=json.loads((raw.parent/'reference-settings.json').read_text())
    soname=settings['reference_soname']
    stem=settings['reference_stem']
    if not all(re.fullmatch(r'[A-Za-z0-9_.+-]+', item) for item in (soname,stem)):
        raise ValueError('invalid reference filename')
    previous_seconds=0.0
    previous_path=None
    if args.resume:
        prev=json.loads((args.resume/'session.json').read_text())
        previous_seconds=prev['seconds']+prev.get('previous_seconds',0)
        records=[json.loads(line) for line in (args.resume/'commands.jsonl').read_text().splitlines()]
        previous_path=next((r.get('output','').splitlines()[0] for r in records
            if re.fullmatch(r'/[a-zA-Z0-9_./-]+/shared-relro\.[a-zA-Z0-9]{8}\s*%REMOTE_EXIT 0',r.get('output',''))),None)
        if prev['scratch']!='pending':previous_path=None
        if prev['scratch']=='pending' and previous_path is None:
            raise RuntimeError('cannot identify previous scratch')
    started = time.monotonic()
    receipt = {'opened': False, 'scratch': 'not-created', 'product_cleanup': 'not-staged',
               'root_off_verified': False, 'disconnect_verified': False, 'reconnects': 0}
    receipt['previous_seconds']=previous_seconds
    sdb = ['sdb', '-s', args.endpoint]
    commands = (raw/'commands.jsonl').open('a', buffering=1)
    def save():
        receipt['seconds'] = round(time.monotonic() - started, 2)
        (raw/'session.json').write_text(json.dumps(receipt, indent=2)+'\n')
    def elapsed():return previous_seconds + time.monotonic()-started
    def log(**event):
        commands.write(json.dumps(dict(unix=time.time(), **event))+'\n')
    def cmd(argv, *, timeout=20, output=None):
        if not server_listening():
            raise RuntimeError('shared SDB server is not listening')
        log(argv=argv)
        with (raw/'transport.log').open('ab') as errors:
            try:
                result=subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=output or subprocess.PIPE,
                                      stderr=errors, timeout=timeout)
            except subprocess.TimeoutExpired:
                log(timeout=timeout)
                return 124, ''
        value = '' if output else result.stdout.decode(errors='replace').replace('\r','').strip()
        log(rc=result.returncode, output=value if not output else output.name)
        return result.returncode, value
    def connect():
        rc, out=cmd(['sdb','connect',args.endpoint],timeout=12)
        if rc or 'fail' in out.lower() or 'error' in out.lower():
            return False
        rc, state=cmd(sdb+['get-state'])
        return rc == 0 and state.strip()=='device'
    def reconnect():
        if receipt['reconnects'] or elapsed() > 7100:
            receipt['transport_lost']=True
            raise RuntimeError('transport retry exhausted')
        receipt['reconnects']=1
        time.sleep(2)
        if not connect():
            receipt['transport_lost']=True
            raise RuntimeError('targeted connection retry failed')
    def shell(script, *, timeout=20, file=None):
        # A sentinel distinguishes remote status from a dropped transport.
        # Shell operations with side effects are never automatically replayed.
        trailer='\naction_status=$?; printf "\\n%%REMOTE_EXIT %d\\n" "$action_status"'
        argv=sdb+['shell','(\n'+script+'\n)'+trailer]
        if file:
            with file.open('wb') as out:
                rc,_=cmd(argv,timeout=timeout,output=out)
            with file.open('rb') as inp:
                inp.seek(max(0,file.stat().st_size-200))
                value=inp.read().decode(errors='replace').replace('\r','').strip()
        else: rc,value=cmd(argv,timeout=timeout)
        match=re.search(r'%REMOTE_EXIT (\d+)$',value)
        if not match:
            if elapsed() < 7100 and receipt['opened']:
                reconnect()
            raise RuntimeError('remote command completion unverified')
        if rc or int(match[1]): raise RuntimeError(f'remote command exit {rc}/{match[1]}')
        return value[:match.start()].strip()
    def toggle(mode):
        rc,ans=cmd(sdb+['root',mode])
        time.sleep(2)
        if rc or 'not supported' in ans.lower(): raise RuntimeError('root transition unavailable')
        try:
            uid=shell('id -u')
        except RuntimeError:
            uid=shell('id -u') if receipt['reconnects'] and not receipt.get('transport_lost') else ''
        if not uid.isdigit() or ((uid=='0') != (mode=='on')):
            raise RuntimeError('root transition unverified')
        receipt['root_off_verified']=(mode=='off')
    def transfer(src,dst,verb):
        rc,answer=cmd(sdb+[verb,str(src),str(dst)],timeout=120)
        if rc or 'error:' in answer.lower() or 'failed' in answer.lower():
            raise RuntimeError(verb+' failed')
    scratch=None
    guard_pid=None
    try:
        if not connect(): reconnect()
        receipt['opened']=True
        model=shell('tr -d "\\000" </proc/device-tree/model; echo; uname -m')
        if not re.fullmatch(r'Raspberry Pi 4 Model B[^\n]*\narmv7l',model):
            raise RuntimeError('dedicated device model or architecture mismatch')
        receipt['identity_verified']=True
        initial=shell('id -u')
        if not initial.isdigit(): raise RuntimeError('unknown device identity')
        if not args.resume:
            can_read=shell('if head -c1 /proc/1/smaps 2>/dev/null | grep -q .; then echo full; else echo restricted; fi')
            if can_read=='restricted' and initial!='0':toggle('on')
            shell('reference_stem='+quote(stem)+'\n'+(HERE/'register.sh').read_text(), file=raw/'registration',timeout=60)
            shell('cat /proc/uptime /proc/loadavg; head -1 /proc/stat',file=raw/'idle-before')
            time.sleep(300)
            shell('cat /proc/uptime /proc/loadavg; head -1 /proc/stat',file=raw/'idle-after')
            for i in range(1,4):
                receipt[f'sample_{i}_unix']=time.time()
                shell((HERE/'snapshot.sh').read_text(),file=raw/f'snapshot-{i}',timeout=360)
                if i<3: time.sleep(120)
            shell((HERE/'headers.sh').read_text(),file=raw/'headers',timeout=180)
        # The transport creates uploads under its own label. Use administrative
        # access only for staging and cleanup. Execute trials under the owner uid.
        if shell('id -u')!='0':toggle('on')
        receipt['root_off_verified']=False
        if previous_path:
            prior=quote(previous_path)
            shell('if test -e '+prior+'; then test ! -L '+prior+' && find '+prior+' -xdev -depth -delete; fi; test ! -e '+prior)
            receipt['previous_scratch_cleanup']='verified'
            save()
        def owner(script):
            return shlex.join(['su','-s','/bin/sh','owner','-c',script])
        uid=shell(owner('id -u'))
        if uid=='0' or not uid.isdigit(): raise RuntimeError('benchmark requires an ordinary uid')
        path=shell(owner('umask 077; for parent in /opt/usr/home/owner/.cache /opt/usr/home/owner /tmp; '
                         'do test -w "$parent" || continue; mktemp -d "$parent/shared-relro.XXXXXXXX" && exit 0; done; exit 1'))
        if not re.fullmatch(r'/[a-zA-Z0-9_./-]+/shared-relro\.[a-zA-Z0-9]{8}',path):
            raise RuntimeError('scratch path unavailable')
        scratch=quote(path)
        receipt['scratch']='pending'
        save()
        # The owner-scoped cleanup also has a device-side deadline if transport
        # disappears. It exits when the host removes this unique directory.
        ticks=max(1,int((7050-elapsed())/3))
        guard=('i=0; while [ -d '+scratch+' ] && [ "$i" -lt '+str(ticks)+' ]; '
               'do sleep 3; i=$((i+1)); done; if [ -d '+scratch+' ]; '
               'then find '+scratch+' -xdev -depth -delete; fi')
        guard_pid=shell('nohup sh -c '+quote(guard)+' </dev/null >/dev/null 2>&1 & echo $!')
        if not guard_pid.isdigit():raise RuntimeError('cleanup guard launch unverified')
        def work(script,**kwargs):return shell(owner('cd '+scratch+' && '+script),**kwargs)
        transfer(args.payload,path+'/experiment.tar','push')
        shell('chmod 644 '+scratch+'/experiment.tar')
        work('tar -xf experiment.tar && chmod 700 measure fixture-client limited-dlopen lib/ld-linux.so.3')
        lib=shell('for f in '+quote('/lib/'+soname)+' '+quote('/usr/lib/'+soname)+'; do if test -f "$f"; then readlink -f "$f"; break; fi; done')
        if not lib.startswith('/') or '\n' in lib:raise RuntimeError('system reference library missing')
        # The virtual extent sets the centre of the RLIMIT sweep.
        head=shell('dd if='+quote(lib)+' bs=4096 count=1 2>/dev/null | base64')
        binary=base64.b64decode(head)
        off=struct.unpack_from('<I',binary,28)[0]
        size,num=struct.unpack_from('<HH',binary,42)
        loads=[struct.unpack_from('<8I',binary,off+i*size) for i in range(num)]
        span=(max(h[2]+h[5] for h in loads if h[0]==1)-min(h[2] for h in loads if h[0]==1)+1023)//1024
        # An explicit shell trace preserves the full ordered board command log.
        # Collect each component even if an earlier cohort or control failed.
        for component,command,timeout in [
            ('campaign','sh -x campaign.sh '+soname+' >campaign.trace 2>&1',1500),
            ('limits','sh -x limit.sh '+soname+' '+str(span)+' >limit.trace 2>&1',300)]:
            try:
                work(command,timeout=timeout)
                receipt[component]='complete'
            except RuntimeError as exc:
                if 'remote command exit' not in str(exc):raise
                receipt[component]='failed'
            save()
        work('tar cf results.tar $(for f in order trials limits campaign.trace limit.trace reference.sha256 done debug.0; do [ ! -e "$f" ] || echo "$f"; done)')
        transfer(path+'/results.tar',raw/'results.tar','pull')
        if elapsed()>6300:raise RuntimeError('allocator window reserve reached')
        receipt['product_cleanup']='pending'
        transfer(args.product,path+'/allocator.tar','push')
        shell('chown '+uid+' '+scratch+'/allocator.tar && chmod 600 '+scratch+'/allocator.tar')
        work('tar xf allocator.tar && chmod 700 product/ld-linux.so.3 alloc_bench && ./product/ld-linux.so.3 --library-path ./product --list ./alloc_bench >product-resolution && sh -x allocator.sh >allocator.trace 2>&1',timeout=900)
        work('tar cf allocator-results.tar result allocator.trace product-resolution')
        transfer(path+'/allocator-results.tar',raw/'allocator-results.tar','pull')
        work('rm -f product/libc.so.6 product/ld-linux.so.3 allocator.tar private-control && rmdir product && test ! -e product && test ! -e allocator.tar')
        receipt['product_cleanup']='verified'
    except Exception as exc:
        receipt['failure']=str(exc)
        raise
    finally:
        try:
            if scratch and not receipt.get('transport_lost'):
                # A partial result is valuable even if a later trial failed.
                try:
                    if (raw/'results.tar').exists() and (raw/'allocator-results.tar').exists():
                        raise RuntimeError('complete archives received')
                    shell('cd '+scratch+' && tar cf partial.tar $(for f in order trials limits result done debug.0 campaign.trace limit.trace allocator.trace; do [ ! -e "$f" ] || echo "$f"; done) 2>/dev/null')
                    transfer(path+'/partial.tar', raw/'partial.tar','pull')
                except RuntimeError:pass
                shell('cd / && find '+scratch+' -xdev -depth -delete && test ! -e '+scratch)
                receipt['scratch']='verified'
                if guard_pid and guard_pid.isdigit():
                    shell(f"""sleep 4; test ! -e /proc/{guard_pid} || test "$(awk '{{print $3}}' /proc/{guard_pid}/stat)" = Z""")
                if receipt['product_cleanup']=='pending': receipt['product_cleanup']='verified'
            if receipt.get('identity_verified') and not receipt.get('transport_lost'):
                if shell('id -u')=='0':toggle('off')
                final_uid=shell('id -u')
                receipt['root_off_verified']=final_uid.isdigit() and final_uid!='0'
        finally:
            if receipt['opened']:
                rc,out=cmd(['sdb','disconnect',args.endpoint])
                state_rc,state=cmd(sdb+['get-state'],timeout=6)
                receipt['disconnect_verified']=rc==0 and state.strip()!='device'
            save()
            commands.close()

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('endpoint')
    p.add_argument('--resume',type=Path)
    for key in ('payload','product','raw','lock'): p.add_argument(key,type=Path)
    a=p.parse_args()
    with a.lock.open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        session(a)
