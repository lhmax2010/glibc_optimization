"""Exercise the ARM loader with injected Smack and credential metadata.

The QEMU linux-user host cannot assign Tizen Smack labels. The production
loader is smoke-tested with sharing off. An isolated relink adds test seams
only to configuration and kernel identity inputs and uses real files and VMAs.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import time

p=argparse.ArgumentParser(description=__doc__)
for key in ('sysroot','transcript','candidate','fixtures','private','output'):
    p.add_argument(key,type=Path)
p.add_argument('--policy',action='store_true',help='Test a loader with dedicated Smack object labels')
a=p.parse_args()
os.umask(0o077)
root=a.sysroot.resolve()
work=a.private.resolve()
work.mkdir(parents=True,exist_ok=False)
cache=work/'cache'
cache.mkdir()
cache.chmod(0o711 if a.policy else 0o1777)
source=a.candidate.read_text()
tree=Path('/home/abuild/rpmbuild/BUILD/glibc-2.40')
elf=tree/'build/elf'
cfg=work/'config'
label=work/'label'
owner=work/'owner'
soname='libsr_fixture.so'
cfg.write_text(soname+'\n')
owner.write_text('R')
label.write_text('alpha')
def change(old,new):
    global source
    assert source.count(old)==1,old
    source=source.replace(old,new)
change('"/etc/glibc-shared-relro.conf"',json.dumps(str(cfg)))
change('st.st_uid == 0 && !(st.st_mode & 022)',f'st.st_uid == {os.getuid()} && !(st.st_mode & 022)')
change('"/proc/self/attr/current"',json.dumps(str(label)))
change('"/run/shared-relro"',json.dumps(str(cache)))
change('if (__fstat64_time64 (root, &st) == 0 && st.st_uid == 0',
       f'if (__fstat64_time64 (root, &st) == 0 && st.st_uid == {os.getuid()}')
change('  char label[96];',f'''  /* Fixture-only simulation of a capability-free synthetic UID. */
  int who = __open_nocancel ({json.dumps(str(owner))}, O_RDONLY | O_CLOEXEC);
  char test_user;
  if (who < 0 || __read_nocancel (who, &test_user, 1) != 1)
    return -1;
  __close_nocancel (who);
  uid[0] = test_user == 'R' ? 0 : 1001;
  char label[96];''')
def inject_owner(text):
    change(text, text.replace('st.st_uid != uid[0]', f'''st.st_uid != {os.getuid()}
      || INTERNAL_SYSCALL_CALL (fgetxattr, fd, "user.bad-owner", actual, 0) >= 0
     '''))
if a.policy:
    source=source.replace('"security.SMACK64"','"user.test-label"')
    change('"security.SMACK64TRANSMUTE"','"user.test-transmute"')
    inject_owner('st.st_uid != uid[0] || st.st_gid != gid[0]')
    change('return n > 0 && got == n && memcmp (expected, actual, n) == 0;',
           '''/* The host cannot transmute files. Untagged test files inherit
               their label from the fixture's synthetic parent. */
            return n > 0 && (got == -ENODATA
                             || (got == n && memcmp (expected, actual, n) == 0));''')
else:
    change('fd, "security.SMACK64", actual,','fd, "user.test-label", actual,')
    inject_owner('st.st_uid != uid[0]\n      ||')
(work/'dl-shared-relro.c').write_text(source)
lines=re.sub(r'^\[\s*\d+s\] ','',a.transcript.read_text(),flags=re.M).replace('\\\n',' ').splitlines()
box=['bwrap','--tmpfs','/']
for name in ('usr','lib','emul','home/abuild'):
    box+=['--ro-bind',str(root/name),'/'+name]
box+=['--bind',str(work),'/work','--tmpfs','/tmp','--dev','/dev','--proc','/proc',
      '--chdir',str(tree/'elf')]
cc='armv7l-tizen-linux-gnueabi-gcc'
compiler=['/emul/usr/bin/'+cc,'-B/usr/lib/gcc/armv7l-tizen-linux-gnueabi/14.2.0/']
for name in ('dl-shared-relro.os','dl-allobjs.os','librtld.os','ld.so.new'):
    pattern=re.compile(r'\s-o\s+'+re.escape(str(elf/name))+r'(?:\s|$)')
    candidates=list(dict.fromkeys(l[l.index(cc):] for l in lines if cc in l and pattern.search(l)))
    assert len(candidates)==1,(name,len(candidates))
    flags=shlex.split(candidates[0])[1:]
    if name=='dl-shared-relro.os':
        flags=['-iquote','.',*flags[:flags.index('-MD')]]
        flags[flags.index('dl-shared-relro.c')]='/work/dl-shared-relro.c'
    flags=[re.sub(re.escape(str(elf))+r'/(?=(?:dl-shared-relro\.os|dl-allobjs\.os|librtld\.os|ld\.so\.new)(?:$|\.map$))',
                  '/work/',v) for v in flags]
    subprocess.run(box+compiler+flags,check=True)

stage=work/'lib'
stage.mkdir()
for name in ('libc.so.6',soname):
    shutil.copyfile(a.fixtures/'lib'/name,stage/name)
client=a.fixtures.resolve()/'fixture-client'
loader=work/'ld.so.new'
rows=[]
def execute(case,expected,shared=False,executable=loader):
    argv=['qemu-arm-static','-L',str(root),'-E','LD_DEBUG=statistics',str(executable),
          '--library-path',str(stage),str(client),'worker','fixture',soname,'1',str(time.monotonic_ns()),'0']
    proc=subprocess.run(argv,capture_output=True,timeout=35)
    detail=proc.stderr.decode(errors='replace')
    result=re.search(r'SR12 shared=(\d+) private=(\d+) hints=(\d+) hits=(\d+) reason=([\w-]+)',detail)
    if proc.returncode or not result or len(proc.stdout)<24 or result[5]!=expected or bool(int(result[1]))!=shared:
        (work/'failed.log').write_text(detail)
        raise AssertionError((case,proc.returncode,result.groups() if result else None))
    rows.append(dict(case=case,correct=True,reason=result[5],shared_pages=int(result[1]),private_pages=int(result[2]),
                     record_hints=int(result[3]),hits=int(result[4])))
def directory(uid,label_name):
    gid=os.getgid()
    dest=cache/(f'{uid:08x}{gid:08x}-'+label_name.encode().hex())
    dest.mkdir(mode=0o700)
    os.setxattr(dest,'user.test-label',('SR18.'+dest.name).encode() if a.policy else label_name.encode())
    if a.policy:
        os.setxattr(dest,'user.test-transmute',b'TRUE')
    return dest
execute('shipped loader without selection','off',executable=a.fixtures.resolve()/'lib/ld-linux.so.3')
first=directory(0,'alpha')
execute('capability-free root domain A creates image','producer',shared=True)
execute('same root domain consumes image','consumer',shared=True)
record=first/(soname+'.record')
image=first/(soname+'.image')
old_record=record.read_bytes()
old_image=image.read_bytes()
def replace(dest,data):
    if dest.exists():
        dest.chmod(0o600)
    dest.write_bytes(data)
    dest.chmod(0o400)
image.unlink()
execute('image missing','io')
replace(image,bytes([old_image[0]^1])+old_image[1:])
execute('one byte changed','image-checksum')
replace(image,old_image)
replace(record,b'x'+old_record[1:])
execute('stale boot identifier','boot')
replace(record,old_record)
if a.policy:
    image.chmod(0o600)
    os.setxattr(image,'user.test-label',b'foreign')
    image.chmod(0o400)
    execute('image has a foreign object label','length')
    image.chmod(0o600)
    os.removexattr(image,'user.test-label')
    image.chmod(0o400)
    os.removexattr(first,'user.test-transmute')
    execute('cache directory lacks transmutation','directory')
    os.setxattr(first,'user.test-transmute',b'TRUE')
first.chmod(0o750)
execute('cache directory mode invalid','directory')
first.chmod(0o700)
os.setxattr(first,'user.bad-owner',b'')
execute('cache directory owner invalid (injected)','directory')
os.removexattr(first,'user.bad-owner')
label.write_text('beta')
second=directory(0,'beta')
execute('same UID but different label gets its own image','producer',shared=True)
assert record.read_bytes()==old_record and image.read_bytes()==old_image
execute('second label reads its own image','consumer',shared=True)
# Even a pathname matching the new domain rejects a directory bearing a
# different Smack label. The base record is never opened.
os.setxattr(second,'user.test-label',b'alpha')
execute('mislabeled directory contains another domain record','directory')
label.write_text('alpha')
owner.write_text('U')
directory(1001,'alpha')
execute('different UID but same label gets its own image','producer',shared=True)
assert record.read_bytes()==old_record and image.read_bytes()==old_image
execute('different UID reads its own image','consumer',shared=True)
a.output.write_text(json.dumps(dict(kernel_inputs='test UID, label and owner metadata, real capget and file modes',
    qemu=subprocess.check_output(['qemu-arm-static','--version'],text=True).splitlines()[0],
    production_loader_sha256=hashlib.sha256((a.fixtures/'lib/ld-linux.so.3').read_bytes()).hexdigest(),
    instrumented_loader_sha256=hashlib.sha256(loader.read_bytes()).hexdigest(),runs=rows),indent=2)+'\n')
