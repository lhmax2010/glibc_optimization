"""Collect isolated cohort results and the Task 13 ELF relocation inputs."""
import fcntl
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT/'docs/pm/task13/evidence'))
from device import server_listening
q = shlex.quote


def run(endpoint, raw, archive, manifest, registration, soname):
    raw.mkdir(mode=0o700, parents=True, exist_ok=False)
    deadline = time.monotonic() + 45*60
    sdb = ['sdb', '-s', endpoint]
    log = (raw/'commands.jsonl').open('w', buffering=1)
    receipt = dict(connected=False, cleaned=None, ordinary_uid=None, healthy=None)
    start = time.monotonic()
    scratch = None
    verified = False
    retry = False

    def cmd(argv, timeout=30):
        if not server_listening():
            raise RuntimeError('shared transport server unavailable')
        timeout = min(timeout, max(1, int(deadline-time.monotonic())))
        print(json.dumps(dict(time=time.time(), argv=argv)), file=log)
        r = subprocess.run(argv, capture_output=True, timeout=timeout)
        msg = (r.stdout+r.stderr).decode(errors='replace').replace('\r','').strip()
        print(json.dumps(dict(time=time.time(), rc=r.returncode, output=msg)), file=log)
        return r.returncode, msg

    def connect():
        rc, msg = cmd(['sdb','connect',endpoint], 15)
        return not rc and not re.search('fail|error',msg,re.I) and cmd(sdb+['get-state']) == (0,'device')

    def retry_once():
        nonlocal retry
        if retry:
            raise RuntimeError('transport retry exhausted')
        retry = True
        if not connect():
            raise RuntimeError('targeted reconnect failed')

    def shell(script, timeout=30):
        rc, value = cmd(sdb+['shell','(\n'+script+'\n); printf "\\n%%EXIT %d\\n" "$?"'],timeout)
        match = re.search(r'\n?%EXIT (\d+)$',value)
        if not match:
            retry_once()
            raise RuntimeError('command interrupted; status unknown')
        if rc or int(match[1]):
            raise RuntimeError('remote command failed; see private transcript')
        return value[:match.start()].strip()

    def switch(mode):
        rc, msg = cmd(sdb+['root',mode])
        if rc or 'not supported' in msg.lower():
            raise RuntimeError('privilege transition failed')
        time.sleep(2)
        uid = shell('id -u')
        if not uid.isdigit() or (uid=='0') != (mode=='on'):
            raise RuntimeError('privilege transition unverified')

    def transfer(op, src, dest):
        rc, msg = cmd(sdb+[op,str(src),str(dest)],180)
        if rc or re.search('error:|failed',msg,re.I):
            raise RuntimeError('transfer incomplete')

    try:
        if not connect(): retry_once()
        receipt['connected'] = True
        serial = re.search(r'%SERIAL\s+(\w+)',registration.read_text())[1]
        if shell("tr -d '\\000' </proc/device-tree/serial-number") != serial or shell('uname -m') != 'armv7l':
            raise RuntimeError('registration mismatch')
        verified = True
        health = 'systemctl list-units --failed --no-legend --no-pager | wc -l'
        receipt['initial_failed_units'] = int(shell(health))
        receipt['initial_package'] = shell("rpm -q --qf '%{VERSION}-%{RELEASE}' glibc")
        if shell('id -u') != '0': switch('on')
        def owner(script):
            return shlex.join(['su','-s','/bin/sh','owner','-c',script])
        assert int(shell(owner('id -u'))) > 0
        path = shell(owner('umask 077; mktemp -d /opt/usr/home/owner/.cache/sr-cost.XXXXXXXX'))
        if not re.fullmatch(r'/opt/usr/home/owner/\.cache/sr-cost\.[A-Za-z0-9]{8}',path):
            raise RuntimeError('scratch identity unavailable')
        scratch = q(path)
        transfer('push',manifest,path+'/inputs')
        # Archive dereferenced bytes and an ordered identity manifest for the
        # exact mapped paths. The host checks against the historical snapshots.
        shell('cd '+scratch+' && while IFS= read -r f; do test -f "$f" && stat -Lc "%D %i %s %n" "$f" && echo "$f" >>available; done <inputs >identities; test -s available && tar -chf objects.tar -T available',180)
        transfer('pull',path+'/objects.tar',raw/'objects.tar')
        transfer('pull',path+'/identities',raw/'identities')
        transfer('push',archive,path+'/trials.tar')
        shell('chmod 644 '+scratch+'/trials.tar')
        try:
            shell(owner('cd '+scratch+' && tar xf trials.tar && sh -x cohorts.sh '+q(soname)+' >run.log 2>&1'),550)
            receipt['cohorts_complete'] = True
        finally:
            shell('cd '+scratch+' && tar cf evidence.tar results run.log')
            transfer('pull',path+'/evidence.tar',raw/'evidence.tar')
    finally:
        try:
            if scratch:
                shell('find '+scratch+' -xdev -depth -delete && test ! -e '+scratch)
                receipt['cleaned'] = True
            if verified:
                if shell('id -u') == '0': switch('off')
                receipt['ordinary_uid'] = int(shell('id -u')) > 0
                receipt['final_failed_units'] = int(shell(health))
                receipt['final_package'] = shell("rpm -q --qf '%{VERSION}-%{RELEASE}' glibc")
                receipt['healthy'] = (shell('systemctl is-active basic.target') == 'active'
                    and receipt['initial_failed_units'] == receipt['final_failed_units']
                    and receipt['initial_package'] == receipt['final_package'])
        finally:
            if receipt['connected']:
                rc,_ = cmd(['sdb','disconnect',endpoint])
                receipt['disconnected'] = rc==0 and cmd(sdb+['get-state'])[1]!='device'
            receipt.update(seconds=round(time.monotonic()-start,2), retry=retry)
            (raw/'session.json').write_text(json.dumps(receipt,indent=2)+'\n')
            log.close()


if __name__ == '__main__':
    _, endpoint, raw, archive, manifest, registration, settings = sys.argv
    with (ROOT/'temp/board-glibc-rpi4.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        run(endpoint, Path(raw), Path(archive), Path(manifest), Path(registration),
            json.loads(Path(settings).read_text())['reference_soname'])
