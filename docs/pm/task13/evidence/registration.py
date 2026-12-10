"""Reduce the private device inventory to fields suitable for the public report."""
import hashlib
import json
import re

def registration(raw):
    text=(raw/'registration').read_text(errors='replace')
    blocks={}
    label=None
    for line in text.splitlines():
        if line.startswith('%'):
            label=line[1:]
            blocks[label]=[]
        elif label is not None:blocks[label].append(line)
    def block(name):return '\n'.join(blocks.get(name,[])).strip()
    def stamp(value):return hashlib.sha256(value.encode()).hexdigest()[:16] if value else None
    image=dict(re.findall(r'^([A-Z_]+)=(.*)$',block('IMAGE'),re.M))
    version=re.search(r'^glibc (\d+(?:\.\d+)*(?:-\d+(?:\.\d+)*)?)',block('RPM'),re.M)
    revision=re.search(r'\b[0-9a-f]{40}\b',block('RPM'))
    kernel=re.match(r'\d+(?:\.\d+)+',block('KERNEL'))
    fs=block('ROOT').splitlines()
    mount=fs[0].split() if fs else []
    df=next((s.split() for s in fs[1:] if s.split()[-1:]==['/']),[])
    processes=block('PROCESSES').splitlines()
    running=block('SERVICES')+'\n'+'\n'.join(processes)
    settings=json.loads((raw.parent/'reference-settings.json').read_text())
    roles=settings['roles']
    def cpu(name):
        lines=(raw/name).read_text().splitlines()
        v=next(line.split()[1:9] for line in lines if line.startswith('cpu '))
        return list(map(int,v))
    compilers=[]
    if (raw/'headers').exists():
        with (raw/'headers').open(errors='replace') as f:
            for line in f:
                if line.rstrip()=='%SYSTEM_LIBC_COMMENT':
                    for item in f:
                        if item.rstrip()=='%END_COMMENT':break
                        compilers.extend(re.findall(r'(?:clang version|GCC:).*?\d+(?:\.\d+)+',item,re.I))
                    break
    a,b=cpu('idle-before'),cpu('idle-after')
    ticks=[y-x for x,y in zip(a,b)]
    return dict(model_verified='Raspberry Pi 4 Model B' in block('MODEL'),architecture=block('ARCH'),
                serial_recorded=bool(block('SERIAL')),image_alias=stamp(image.get('BUILD_ID')),
                snapshot_alias=stamp(next((v for k,v in image.items() if 'SNAPSHOT' in k),'')),
                kernel=kernel[0] if kernel else None,glibc_rpm=version[1] if version else None,
                rpm_available=bool(re.search(r'^/\S*/rpm$',block('RPM'),re.M)),
                vcs_revision=revision[0] if revision else None,
                vcs_matches_base=(revision[0].startswith('d560c22') if revision else None),
                llvm_marker_observed=('llvm' in block('IMAGE').lower()),
                libc_compiler_families=sorted({'Clang' if 'clang' in t.lower() else 'GCC' for t in compilers}),root_mount_rw=('rw' in mount[-1].split(',') if mount else None),
                root_free_kib=int(df[3]) if df and df[3].isdigit() else None,
                user_processes=len([s for s in processes if re.match(r'^\d+ ',s)]),
                observed_roles={k:bool(re.search(pattern,running,re.I)) for k,pattern in roles.items()},
                idle_fraction=(ticks[3]/sum(ticks) if sum(ticks)>0 else None),
                crypto_versions=sorted({m[1] for m in re.finditer(re.escape(settings['reference_stem'])+r'\.(\d+(?:\.\d+)*)\b',block('CRYPTO'))}))
