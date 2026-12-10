"""Pack only the named files into private board inputs and refresh ELF receipts."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def archive(path, inputs):
    with tarfile.open(path,'w') as out:
        for name, source in inputs.items():
            if not source.is_file():raise ValueError(name)
            out.add(source,arcname=name,recursive=False)
    path.chmod(0o600)

def main(a):
    root=Path('.')
    evidence=root/'docs/pm/task12/evidence'
    stage=a.stage
    payload={n:stage/n for n in ['measure','fixture-client','limited-dlopen','lib/libc.so.6',
                                'lib/ld-linux.so.3','lib/libsr_fixture.so']}
    payload['campaign.sh']=root/'docs/pm/task11/evidence/campaign.sh'
    payload['limit.sh']=evidence/'limit.sh'
    archive(a.private/'experiment.tar',payload)
    archive(a.private/'allocator.tar',{'alloc_bench':a.bench,'product/ld-linux.so.3':a.loader,
            'product/libc.so.6':a.libc,'private-control':a.control,
            'allocator.sh':root/'docs/pm/task13/evidence/allocator.sh'})
    build=json.loads((evidence/'build.json').read_text())
    build['patches']={f.name:digest(f) for f in sorted((root/'patches/shared_relro').glob('*.patch'))}
    for name,path in {'loader':stage/'lib/ld-linux.so.3','libc':stage/'lib/libc.so.6',
                      'fixture':stage/'lib/libsr_fixture.so','fixture_client':stage/'fixture-client',
                      'reference_client':stage/'measure','limited_dlopen':stage/'limited-dlopen',
                      'reference_copy':a.reference,'product_loader':a.loader,'product_libc':a.libc,
                      'allocator_bench':a.bench,'address_limit_control_arm':stage/'as-limit',
                      'address_limit_control_native':stage/'as-limit-native'}.items():
        notes=subprocess.check_output(['readelf','-nW',path],text=True)
        match=re.search(r'Build ID: ([a-f0-9]+)',notes)
        build['elf'][name]=dict(sha256=digest(path),build_id=match[1] if match else None)
    archived=json.loads((root/'temp/task4/core_check.private.json').read_text())
    identities=[build['elf'][k]['sha256'] for k in ('product_loader','product_libc')]
    if not archived['match'] or identities!=archived['captured']:
        raise ValueError('product runtime differs from the Task 4 identity check')
    build['task4_product_runtime_verified']=True
    (evidence/'build.json').write_text(json.dumps(build,indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('stage','private','loader','libc','bench','control','reference'):
        p.add_argument(name,type=Path)
    main(p.parse_args())
