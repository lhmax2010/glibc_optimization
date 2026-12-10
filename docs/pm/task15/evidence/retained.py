"""Keep the verified pre-install shell alive through pre-reboot smoke checks."""
import os
import re
import select
import subprocess
import time
from uuid import uuid4
from transport import server_listening

class Retained:
    def __init__(self,board):
        self.b=board
    def __enter__(self):
        if not server_listening(): raise RuntimeError('transport server unavailable')
        argv=self.b.sdb+['shell']
        self.b.record(retained_argv=argv)
        self.p=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,bufsize=0)
        try:
            self.run('test "$(id -u)" = 0')
        except BaseException:
            self.close()
            raise
        return self
    def run(self,script,timeout=35):
        token='TRIAL'+uuid4().hex
        cmd='( '+script+' ); printf "\\n'+token+' %d\\n" "$?"\n'
        self.b.record(retained_command=cmd)
        self.p.stdin.write(cmd.encode())
        self.p.stdin.flush()
        data=bytearray()
        end=time.monotonic()+timeout
        while time.monotonic()<end:
            if not select.select([self.p.stdout],[],[],max(0,end-time.monotonic()))[0]:break
            chunk=os.read(self.p.stdout.fileno(),4096)
            if not chunk:break
            data.extend(chunk)
            m=re.search(rb'(?:^|\n)'+token.encode()+rb' (\d+)\r*\n',data)
            if m:
                self.b.record(retained_output=data.decode(errors='replace'))
                if int(m[1]):raise RuntimeError('retained shell command failed')
                return
        self.b.record(retained_output=data.decode(errors='replace'))
        raise RuntimeError('retained shell unverified')
    def close(self):
        if self.p.poll() is None:
            try:
                self.p.stdin.write(b'exit\n')
                self.p.stdin.flush()
                self.p.wait(timeout=5)
            except (BrokenPipeError,subprocess.TimeoutExpired):
                self.p.terminate()
                self.p.wait(timeout=5)
    def __exit__(self,*args):
        self.close()
