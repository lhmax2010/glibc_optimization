"""Targeted, locked transport with private logs for the dedicated-board trial."""
import fcntl
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/'docs/pm/task13/evidence'))
from device import server_listening
q=shlex.quote


class Board:
    def __init__(self,endpoint,registration,private):
        self.endpoint=endpoint
        self.serial=re.search(r'%SERIAL\s+(\w+)',registration.read_text())[1]
        self.private=private
        self.sdb=['sdb','-s',endpoint]
        self.connected=False
        self.identity_verified=False
        self.retry_used=False

    def record(self,**event):
        print(json.dumps(dict(time=time.time(),**event)),file=self.log,flush=True)

    def invoke(self,argv,timeout=25,dest=None):
        if not server_listening(): raise RuntimeError('shared SDB server unavailable')
        self.record(argv=argv)
        remaining=self.deadline-time.monotonic()
        if remaining<=0: raise RuntimeError('device window exhausted')
        with (dest if dest else self.private/'output').open('wb') as out:
            p=subprocess.run(argv,stdout=out,stderr=subprocess.PIPE,timeout=min(timeout,remaining))
        data='' if dest else (self.private/'output').read_text(errors='replace').replace('\r','').strip()
        self.record(rc=p.returncode,stdout=str(dest) if dest else data,stderr=p.stderr.decode(errors='replace'))
        return p.returncode,data

    def connect(self):
        rc,out=self.invoke(['sdb','connect',self.endpoint],12)
        if rc or re.search('fail|error',out,re.I):return False
        self.connected=self.invoke(self.sdb+['get-state'])==(0,'device')
        return self.connected

    def shell(self,script,timeout=25,dest=None):
        rc,value=self.invoke(self.sdb+['shell','(\n'+script+'\n); printf "\\n%%EXIT %d\\n" "$?"'],timeout,dest)
        if dest:
            with dest.open('rb') as f:
                f.seek(max(0,dest.stat().st_size-200))
                value=f.read().decode(errors='replace').replace('\r','').strip()
        match=re.search(r'%EXIT (\d+)$',value)
        if not match:
            if not self.retry_used:
                self.retry_used=True
                self.connect()  # Never replay an interrupted mutation.
            raise RuntimeError('remote command status unavailable')
        if rc or int(match[1]):raise RuntimeError('remote command failed; see private transcript')
        return value[:match.start()].strip()

    def check_identity(self):
        if self.shell("tr -d '\\000' </proc/device-tree/serial-number")!=self.serial or self.shell('uname -m')!='armv7l':
            raise RuntimeError('dedicated board identity mismatch')
        self.identity_verified=True

    def root(self,enable):
        if (self.shell('id -u')=='0') == enable:return
        rc,msg=self.invoke(self.sdb+['root','on' if enable else 'off'])
        if rc or 'not supported' in msg.lower():raise RuntimeError('privilege transition rejected')
        time.sleep(2)
        if (self.shell('id -u')=='0')!=enable:raise RuntimeError('privilege transition unverified')

    def transfer(self,op,src,dst):
        rc,out=self.invoke(self.sdb+[op,str(src),str(dst)],180)
        if rc or re.search('failed|error:',out,re.I):raise RuntimeError('transfer failed')

    def reboot(self):
        old=self.shell('cat /proc/sys/kernel/random/boot_id')
        self.invoke(self.sdb+['shell','sync; systemctl reboot'],15)
        self.connected=False
        # The PM specified two-minute spacing for intentional reboots. Allow
        # the watchdog reboot before the final post-deadline connect attempt.
        start=time.monotonic()
        for when in [120,240,360,480,600,720,840,1800]:
            if start+when>=self.deadline:raise RuntimeError('reboot exceeds approved device window')
            while time.monotonic()<start+when:
                time.sleep(min(30,start+when-time.monotonic()))
            if self.connect():
                self.check_identity()
                if self.shell('cat /proc/sys/kernel/random/boot_id')==old:
                    raise RuntimeError('reboot not verified')
                return
        raise RuntimeError('board unreachable after recovery window')

    def __enter__(self):
        self.lock=(ROOT/'temp/board-glibc-rpi4.lock').open('a')
        fcntl.flock(self.lock,fcntl.LOCK_EX)
        self.started=time.monotonic()
        self.deadline=self.started+45*60
        self.private.mkdir(mode=0o700,parents=True,exist_ok=False)
        self.log=(self.private/'commands.jsonl').open('w')
        try:
            if not self.connect():
                self.retry_used=True
                if not self.connect():raise RuntimeError('targeted retry failed')
            self.check_identity()
        except BaseException:
            self.__exit__(*sys.exc_info())
            raise
        return self

    def __exit__(self,kind,exc,tb):
        try:
            if self.connected and self.identity_verified:
                self.root(False)
                self.record(final_ordinary=self.shell('id -u')!='0')
        finally:
            try:
                if self.connected:
                    rc,_=self.invoke(['sdb','disconnect',self.endpoint])
                    verified=rc==0 and self.invoke(self.sdb+['get-state'])[1]!='device'
                    self.record(disconnected=verified)
                    if not verified:raise RuntimeError('disconnect unverified')
            finally:
                self.record(seconds=round(time.monotonic()-self.started,2))
                self.log.close()
                self.lock.close()
