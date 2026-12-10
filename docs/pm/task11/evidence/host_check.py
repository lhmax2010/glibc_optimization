"""Check page handling on ARM linux-user before the device window; these are functional tests."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

def main(args):
    stage=args.stage.resolve();root=args.sysroot.resolve()
    env=dict(os.environ)
    env.pop('LD_DEBUG',None);env.pop('GLIBC_TUNABLES',None)
    results=[]
    with tempfile.TemporaryDirectory(dir=stage) as tmp:
        cache=Path(tmp)
        def run(label,enabled,dirname):
            tunables=(f'glibc.rtld.shared_relro={enabled}:glibc.rtld.shared_relro_dir={dirname}'
                      ':glibc.rtld.shared_relro_list=libsr_fixture.so')
            cmd=['qemu-arm-static','-L',str(root),'-E','LD_DEBUG=statistics','-E','GLIBC_TUNABLES='+tunables,
                 './lib/ld-linux.so.3','--library-path','./lib','./fixture-client','worker','fixture',
                 'libsr_fixture.so','1','0','0']
            p=subprocess.run(cmd,cwd=stage,env=env,capture_output=True,timeout=15)
            text=p.stderr.decode(errors='replace')
            (stage.parent/('qemu-'+label+'.log')).write_text(text)
            fields=re.search(r'SR11 shared=(\d+) private=(\d+) hints=(\d+) hits=(\d+) reason=([\w-]+)',text)
            if p.returncode or not fields or not p.stdout:
                raise RuntimeError(f'{label}: ARM smoke unsuccessful, exit {p.returncode}')
            shared,private,hints,hits=map(int,fields.groups()[:4])
            row=dict(case=label,shared=shared,private=private,hints=hints,hits=hits,reason=fields[5],correct=True)
            results.append(row);return row
        assert run('off',0,cache)['reason']=='off'
        leader=run('leader',1,cache);assert leader['reason']=='producer' and leader['shared']>0,leader
        follower=run('follower',1,cache)
        assert follower['reason'] in ('consumer','hint-miss'),follower
        assert run('absent',1,cache/'missing')['reason']=='directory'
        for suff,reason in [('image','image-checksum'),('record','boot')]:
            p=cache/('libsr_fixture.so.'+suff)
            p.chmod(0o600);data=p.read_bytes()
            p.write_bytes(bytes([data[0]^1])+data[1:]);p.chmod(0o400)
            row=run('changed-'+suff,1,cache)
            assert row['shared']==0 and row['reason'] in (reason,'hint-miss'),row
            p.chmod(0o600);p.write_bytes(data);p.chmod(0o400)
    fixtures={}
    for key,path in [('loader',stage/'lib/ld-linux.so.3'),('libc',stage/'lib/libc.so.6'),
                     ('fixture',stage/'lib/libsr_fixture.so'),('measure',stage/'measure'),('fixture_client',stage/'fixture-client'),('patch',args.patch)]:
        value={'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
        if key!='patch':
            text=subprocess.check_output(['readelf','-n',path],text=True)
            value['build_id']=re.search(r'Build ID: (\w+)',text)[1]
        fixtures[key]=value
    obj=stage/'lib/libsr_fixture.so'
    ph=subprocess.check_output(['readelf','-Wl',obj],text=True)
    relro=next(l.split() for l in ph.splitlines() if 'GNU_RELRO' in l)
    lo=int(relro[2],16);end=(lo+int(relro[5],16))//4096
    records=re.findall(r'^([0-9a-f]+)\s+[0-9a-f]+\s+(R_ARM_\w+)',subprocess.check_output(['readelf','-Wr',obj],text=True),re.M)
    pages={}
    for a,t in records:
        page=int(a,16)//4096
        if lo//4096<=page<end:pages.setdefault(page,set()).add(t)
    fixtures['fixture'].update(protected_pages=end-lo//4096,written=len(pages),
                                self_pages=sum(t=={'R_ARM_RELATIVE'} for t in pages.values()),
                                relative=sum(t=='R_ARM_RELATIVE' for a,t in records))
    reference={}
    if args.reference:
        if not args.reference_soname:raise ValueError('reference SONAME is required')
        ref=args.reference.resolve()
        digest=hashlib.sha256(ref.read_bytes()).hexdigest()
        notes=subprocess.check_output(['readelf','-Wn',ref],text=True)
        assert 'Build ID:' not in notes
        with tempfile.TemporaryDirectory(dir=stage) as tmp:
            cache=Path(tmp)
            soname=args.reference_soname
            (cache/soname).symlink_to(ref)
            tuning=f'glibc.rtld.shared_relro=1:glibc.rtld.shared_relro_dir={cache}:glibc.rtld.shared_relro_list={soname}'
            cmd=['qemu-arm-static','-L',str(root),'-E','LD_DEBUG=statistics','-E','GLIBC_TUNABLES='+tuning,
                 './lib/ld-linux.so.3','--library-path','./lib:'+str(cache),'./measure','worker','reference',
                 soname,'1','0','0']
            r=subprocess.run(cmd,cwd=stage,env=env,capture_output=True,timeout=30)
            (stage.parent/'qemu-reference.log').write_bytes(r.stderr)
            assert r.returncode==0 and b'reason=producer' in r.stderr,r.returncode
            rec=(cache/(soname+'.record')).read_bytes()
            assert rec[60:62]==bytes([33,2]) and rec[62:94].hex()==digest
            reference=dict(gnu_build_id=None,sha256=digest,size_bytes=ref.stat().st_size,
                           qemu_digest_and_function_verified=True)
    args.output.write_text(json.dumps(dict(base_revision='d560c22199256bfa7e581e28534aaafa9ec5cddf',
        target='armv7l',gbs='2.1.1',fixtures=fixtures,reference=reference,qemu=results),indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('stage','sysroot','patch','output'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--reference',type=Path)
    p.add_argument('--reference-soname')
    main(p.parse_args())
