"""Incrementally relink isolated experimental loaders using their original GBS commands.

Run under the shared host build lock. Arguments are the completed Task 12
GBS root directory, its build transcript and a private output directory.
"""
import argparse
from pathlib import Path
import re
import shlex
import subprocess

p = argparse.ArgumentParser(description=__doc__)
for arg in ('root', 'transcript', 'out'):
    p.add_argument(arg, type=Path)
a = p.parse_args()
root, out = a.root.resolve(), a.out.resolve()
tree = Path('/home/abuild/rpmbuild/BUILD/glibc-2.40')
elf = tree / 'build/elf'
cc = 'armv7l-tizen-linux-gnueabi-gcc'
lines = re.sub(r'^\[\s*\d+s\] ', '', a.transcript.read_text(), flags=re.M)
lines = lines.replace('\\\n', ' ').splitlines()
sandbox = ['bwrap', '--tmpfs', '/']
for name in ('usr', 'lib', 'emul', 'home/abuild'):
    sandbox += ['--ro-bind', str(root/name), '/' + name]
sandbox += ['--bind', str(out), '/work', '--tmpfs', '/tmp', '--dev', '/dev',
            '--proc', '/proc', '--chdir', str(tree/'elf')]
compiler = ['/emul/usr/bin/'+cc, '-B/usr/lib/gcc/armv7l-tizen-linux-gnueabi/14.2.0/']
patchdir = Path(__file__).resolve().parents[4]/'patches/shared_relro'
for variant, last in [('profile', 4), ('optimized', 5)]:
    d = out / variant
    d.mkdir(exist_ok=True, parents=True)
    source = d / 'dl-shared-relro.c'
    source.write_bytes((root / str(tree/'elf/dl-shared-relro.c')[1:]).read_bytes())
    for number in range(4, last+1):
        patch = next(patchdir.glob(f'{number:04d}-*.patch'))
        subprocess.run(['patch', '--batch', '--fuzz=0', str(source), str(patch)], check=True)
    for name in ('dl-shared-relro.os','dl-allobjs.os','librtld.os','ld.so.new'):
        dest = str(elf/name)
        output_pattern = re.compile(r'\s-o\s+' + re.escape(dest) + r'(?:\s|$)')
        candidates = [l[l.index(cc):] for l in lines if cc in l and output_pattern.search(l)]
        assert len(candidates) == 1, name
        args = shlex.split(candidates[0])[1:]
        if name == 'dl-shared-relro.os':
            args = ['-iquote', '.', *args[:args.index('-MD')]]
            args[args.index('dl-shared-relro.c')] = f'/work/{variant}/dl-shared-relro.c'
        args = [re.sub(re.escape(str(elf)) + r'/(?=(?:dl-shared-relro\.os|dl-allobjs\.os|librtld\.os|ld\.so\.new)(?:$|\.map$))',
                       f'/work/{variant}/', x) for x in args]
        subprocess.run(sandbox+compiler+args,check=True)
