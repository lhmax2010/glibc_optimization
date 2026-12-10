"""Run one bounded, owner-scoped reference-board session. Endpoints and paths are private inputs."""
import argparse
import json
import re
import shlex
import subprocess
import time
from pathlib import Path

def session(args):
    raw=args.raw
    raw.mkdir(parents=True,exist_ok=True)
    old=args.old.read_text().strip()
    parent=str(Path(old).parent)
    assert old.startswith("/") and re.fullmatch(r"memory-window\.[A-Za-z0-9]+",Path(old).name)
    stamp=re.search(r"^BUILD_ID=.*$",args.identity.read_text(),re.M)
    if not stamp:raise RuntimeError("missing recorded reference identity")
    expected=stamp.group().strip()
    q=shlex.quote
    def cmd(words,timeout=8):
        try:
            p=subprocess.run(words,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=timeout)
            return p.stdout.decode(errors='replace').replace('\r','').strip()
        except subprocess.TimeoutExpired:return ''
    sdb=['sdb','-s',args.serial]
    def shell(command,timeout=8):return cmd(sdb+['shell',command],timeout)
    start=time.monotonic();limit=start+44*60
    events=[];receipt=dict(old_cleanup='unverified',scratch_cleanup='not-created',started=False)
    def event(msg):
        events.append([round(time.monotonic()-start,2),msg]);(raw/'events.json').write_text(json.dumps(events))
    def save(): (raw/'session.json').write_text(json.dumps(receipt,indent=2)+'\n')
    before=cmd(['sdb','devices'])
    owned_connection=not any(line.split()[:2]==[args.serial,'device'] for line in before.splitlines())
    loc=None;as_owner=lambda x:x
    clients=[]
    try:
        # First board shell operation checks identity and removes exactly the recorded directory.
        clean_old=(f'test "$(grep "^BUILD_ID=" /etc/os-release)" = {q(expected)} && test -x {q(parent)} '
                   f'&& test ! -L {q(old)} && {{ if test -d {q(old)}; then find {q(old)} -xdev -depth -delete && '
                   f'test ! -e {q(old)} && echo OLD_REMOVED; elif test ! -e {q(old)}; then echo OLD_ABSENT; fi; }}')
        preflight_end=start+12*60
        while time.monotonic()<preflight_end:
            if owned_connection or (raw/'connect-error').exists():
                (raw/'connect-status').write_text(cmd(['sdb','connect',args.serial],5))
            reply=shell(clean_old)
            if reply in ('OLD_REMOVED','OLD_ABSENT'):break
            (raw/'connect-error').write_text(reply)
            time.sleep(6)
        else:raise RuntimeError('reference unreachable or recorded directory could not be verified')
        receipt.update(started=True,old_cleanup=reply.lower());event(reply);save()
        receipt['architecture']=shell('uname -m')
        if receipt['architecture']!='armv7l':raise RuntimeError('unexpected reference architecture')
        version=shell('getconf GNU_LIBC_VERSION')
        if re.fullmatch(r'glibc [0-9.]+',version):receipt['system_glibc']=version
        uid=shell('id -u')
        if uid=='0':
            as_owner=lambda x:shlex.join(['su','-s','/bin/sh',args.owner,'-c',x])
        if shell(as_owner('id -u'))!=args.uid:raise RuntimeError('benchmark owner unavailable')
        loc=shell(as_owner('umask 077; mktemp -d '+q(parent+'/shared-relro.XXXXXXXX')))
        if str(Path(loc).parent)!=parent or not re.fullmatch(r'shared-relro\.[A-Za-z0-9]+',Path(loc).name):
            loc=None;raise RuntimeError('scratch creation failed')
        (raw/'scratch').write_text(loc);receipt['scratch_cleanup']='pending';save()
        def board(command,timeout=10):return shell(as_owner('cd '+q(loc)+' && '+command),timeout)
        cmd(sdb+['push',str(args.archive),loc+'/stage.tar'],75)
        if 'READABLE' not in shell('chmod 644 '+q(loc+'/stage.tar')+' && echo READABLE'):
            raise RuntimeError('archive transfer failed')
        if 'STAGED' not in board('tar -xf stage.tar && test -x ./measure && echo STAGED',45):
            raise RuntimeError('staging failed')
        # In case transport disappears entirely, the owner removes only this scratch after
        # the campaign finishes or the time limit expires. Host cleanup normally disarms it.
        ttl=int(limit-time.monotonic())-70
        def foreground(command):
            proc=subprocess.Popen(sdb+['shell',as_owner('cd '+q(loc)+' && '+command)],
                                  stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            clients.append(proc)
        if board('touch guard && echo ARMED')!='ARMED':
            raise RuntimeError('scratch cleanup guard unavailable')
        guard=('i=0; while test -e guard && test "$i" -lt '+str(ttl//3)+'; do sleep 3; i=$((i+1)); done; '
               'if test -e guard; then cd / && find '+q(loc)+' -xdev -depth -delete; fi')
        foreground('{ '+guard+'; }')
        start_cmd='sh campaign.sh '+q(args.soname)+' >campaign.log 2>&1; test -e done || echo FAILED >done'
        foreground('{ '+start_cmd+'; }')
        event('campaign-start')
        last=0;rows={}
        while time.monotonic()<limit-125:
            response=board('echo BEGIN; if test -f order; then cat order; fi; echo END; cat done 2>/dev/null || :')
            if 'BEGIN' not in response or 'END' not in response:
                cmd(['sdb','connect',args.serial],4);time.sleep(5);continue
            ordertext=response.split('BEGIN',1)[1].split('END',1)[0].strip()
            plan=ordertext.splitlines()
            if plan:(raw/'order').write_text(ordertext+'\n')
            for line in plan[last:]:
                number,work,mode,count,rep,kind=line.split()
                data=board('cat trials/'+number+'.json 2>/dev/null || :')
                if not data.startswith('{'):break
                v=json.loads(data);assert len(v['workers'])==int(count)
                rows[number]=dict(sequence=int(number),workload=work,enabled=int(mode),count=int(count),
                                   replicate=int(rep),kind=kind,**v)
                (raw/'trials.json').write_text(json.dumps(list(rows.values()))+'\n');last+=1
                event('received-'+number)
            result=response.split('END',1)[1].strip()
            if result:
                receipt['campaign']=result
                digest=board('cat reference.sha256 2>/dev/null || :')
                if re.fullmatch(r'[0-9a-f]{64}',digest):
                    receipt['reference_record_sha256']=digest
                if result!='COMPLETE' or last!=len(plan) or not 41<=last<=45:
                    (raw/'failure.log').write_text(board('tail -30 campaign.log; tail -20 debug.0; id'))
                    raise RuntimeError('campaign stopped or results incomplete')
                break
            time.sleep(12)
        else:raise RuntimeError('session time reserve reached')
    finally:
        if loc:
            while time.monotonic()<limit-8:
                # Give any launched workers their finite 20-second lifetime before removing files.
                stop=as_owner('cd '+q(loc)+' && touch STOP && echo STOPPED')
                if 'STOPPED' not in shell(stop):
                    if shell('test -x '+q(parent)+' && test ! -e '+q(loc)+' && echo CLEAN')=='CLEAN':
                        receipt['scratch_cleanup']='verified';break
                    cmd(['sdb','connect',args.serial],4);time.sleep(3);continue
                if receipt.get('campaign')!='COMPLETE':time.sleep(22)
                action=('cd '+q(loc)+' && rm -f guard && cd / && find '+q(loc)+' -xdev -depth -delete; '
                        'test ! -e '+q(loc)+' && echo CLEAN')
                if 'CLEAN' in shell(as_owner(action)):
                    receipt['scratch_cleanup']='verified';break
                time.sleep(2)
        for proc in clients:
            try:proc.wait(timeout=4)
            except subprocess.TimeoutExpired:
                proc.terminate()
                proc.wait(timeout=4)
        if owned_connection:cmd(['sdb','disconnect',args.serial],4)
        receipt.update(elapsed_s=round(time.monotonic()-start,2),connection_opened=bool(owned_connection and receipt['started']))
        save()
    if loc and receipt['scratch_cleanup']!='verified':raise RuntimeError('cleanup unverified')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('serial','soname','owner','uid'):p.add_argument('--'+key,required=True)
    for key in ('raw','archive','old','identity'):p.add_argument('--'+key,required=True,type=Path)
    session(p.parse_args())
