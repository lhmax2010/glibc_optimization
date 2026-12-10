"""Build a fixed-inventory static recovery binary and exercise its ARM code in QEMU."""
import argparse
import json
import os
from pathlib import Path
import stat
import subprocess

p=argparse.ArgumentParser()
for name in ('sysroot','original_rpm','private','receipt'):
    p.add_argument(name,type=Path)
p.add_argument('--absent',type=Path,help='Verified absent paths on the stock installation')
a=p.parse_args()
absent=set(a.absent.read_text().splitlines()) if a.absent else set()
root=a.sysroot.resolve()
work=a.private.resolve()
work.mkdir(parents=True,exist_ok=False)
source=Path(__file__).with_name('restore.c').resolve()
def header(names):
    assert all(n.startswith('/') and '..' not in Path(n).parts and '\n' not in n for n in names)
    (work/'restore-paths.h').write_text('static const char *const paths[] = {\n'+
        ''.join('  '+json.dumps(n)+',\n' for n in names)+'};\n')
box=['bwrap','--tmpfs','/','--bind',str(work),'/work','--ro-bind',str(source),'/src/restore.c',
     '--ro-bind',str(source.with_name('prepare_restore.c')),'/src/prepare_restore.c',
     '--tmpfs','/tmp','--dev','/dev','--proc','/proc']
for d in ('usr','lib','emul'):
    box+=['--ro-bind',str(root/d),'/'+d]
cc=box+['/emul/usr/bin/armv7l-tizen-linux-gnueabi-gcc','-B/usr/lib/gcc/armv7l-tizen-linux-gnueabi/14.2.0/',
        '-static','-O2','-Wall','-Wextra','-Werror','-I/work','/src/restore.c']
def build(name,flags):
    subprocess.run(cc+flags+['-o','/work/'+name],check=True)
    segments=subprocess.check_output(['readelf','-lW',work/name],text=True)
    assert 'INTERP' not in segments and 'DYNAMIC' not in segments
def test(code):
    assert subprocess.run(['qemu-arm-static',str(work/'fixture')],capture_output=True).returncode==code
header(['/lib/a','/lib/b'])
dest=work/'test-system'
trial=work/'trial'
for d in (dest,trial/'stock',trial/'ready'):
    (d/'lib').mkdir(parents=True)
for name in ('a','b'):
    dst=dest/'lib'/name
    dst.write_text('changed')
    original=trial/'stock/lib'/name
    if name=='a': original.write_text('original')
    else: original.symlink_to('a')
    os.link(original,trial/'ready/lib'/name,follow_symlinks=False)
build('fixture',['-DSYSTEM_ROOT='+json.dumps(str(dest)),'-DTRIAL='+json.dumps(str(trial))])
test(0)
assert (dest/'lib/a').read_text()=='original' and os.readlink(dest/'lib/b')=='a'
test(0)
# Simulate a power interruption after entry a was restored and its ready
# link consumed, with entry b still awaiting its rename.
(dest/'lib/b').unlink()
(dest/'lib/b').write_text('pending')
os.link(trial/'stock/lib/b',trial/'ready/lib/b',follow_symlinks=False)
test(0)
assert os.readlink(dest/'lib/b')=='a'
(dest/'lib/a').unlink()
(dest/'lib/a').write_text('incorrect inode')
test(1)
entries=subprocess.check_output(['rpm','-qp','--qf','[%{FILENAMES}\t%{FILEMODES}\t%{FILEFLAGS}\n]',a.original_rpm],text=True)
names=[]
for entry in entries.splitlines():
    path,mode,flags=entry.split('\t')
    if path not in absent and (stat.S_ISLNK(int(mode)) or stat.S_ISREG(int(mode))):
        names.append(path)
header(names)
build('restore',[])
cc[-1]='/src/prepare_restore.c'
build('prepare-restore',[])
assert subprocess.run(['qemu-arm-static',str(work/'prepare-restore'),'invalid']).returncode==2
(work/'paths').write_text('\n'.join(names)+'\n')
a.receipt.write_text(json.dumps(dict(architecture='armv7l',static=True,inventory_files=len(names),
    regular_file_restored=True,symlink_restored=True,interrupted_retry=True,
    unexpected_inode_rejected=True,static_mount_preparation=True),indent=2)+'\n')
