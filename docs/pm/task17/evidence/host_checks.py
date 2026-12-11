"""Build and run the synthetic ARM integrity checks under the shared host lock."""
import argparse
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
import tempfile

p=argparse.ArgumentParser(description=__doc__)
for key in ('sysroot','private','receipt'):
    p.add_argument(key,type=Path)
p.add_argument('digest_soname',help='SONAME of the sysroot library exporting SHA256')
a=p.parse_args()
if not re.fullmatch(r'[A-Za-z0-9._+-]+',a.digest_soname):
    p.error('invalid digest library filename')
root=a.sysroot.resolve()
os.umask(0o077)
src=Path(__file__).with_name('check_fixture.c').resolve()
with tempfile.TemporaryDirectory(dir=a.private) as tmp:
    work=Path(tmp).resolve()
    cmd=['bwrap','--tmpfs','/','--bind',str(work),'/work','--ro-bind',str(src),'/src.c',
         '--tmpfs','/tmp','--dev','/dev','--proc','/proc']
    for name in ('usr','emul','lib'):
        cmd+=['--ro-bind',str(root/name),'/'+name]
    compiler='/emul/usr/bin/armv7l-tizen-linux-gnueabi-gcc'
    subprocess.run(cmd+[compiler,'-B/usr/lib/gcc/armv7l-tizen-linux-gnueabi/14.2.0/','-O2',
                        '-Wall','-Wextra','-Werror','/src.c','-l:'+a.digest_soname,'-o','/work/check'],check=True)
    process=['qemu-arm-static','-L',str(root),str(work/'check')]
    manifest=work/'manifest'
    image=work/'image'
    page=bytes((i*17+5)%256 for i in range(4096))
    expected=0
    for byte in page:
        expected=(33*expected+byte)&0xffffffff
    boot=b'control-boot-id\0'
    record=boot+hashlib.sha256(page).digest()
    rows=[]
    def run(name,reason,path=manifest):
        value=subprocess.check_output(process+[str(path),str(image)],text=True).strip().split()
        assert value==[reason,str(expected)],(name,value)
        rows.append(dict(case=name,decision=reason,computed_value=int(value[1])))
    manifest.write_bytes(record)
    image.write_bytes(page)
    run('valid','accepted')
    image.unlink()
    run('absent image','image-missing')
    image.write_bytes(bytes([page[0]^1])+page[1:])
    run('one changed byte','image-digest')
    image.write_bytes(page)
    foreign=root/'usr/bin/true'
    assert foreign.is_file() and foreign.stat().st_uid!=os.getuid()
    run('foreign manifest owner','manifest-owner-or-mode',foreign)
    manifest.write_bytes(b'x'+record[1:])
    run('stale boot ID','boot-id')
    a.receipt.write_text(json.dumps(dict(scope='synthetic ARM read-only consumer',page_bytes=len(page),
                         emulation=subprocess.check_output(['qemu-arm-static','--version'],text=True).splitlines()[0],
                         fixture_elf_sha256=hashlib.sha256((work/'check').read_bytes()).hexdigest(),
                         runs=rows),indent=2)+'\n')
