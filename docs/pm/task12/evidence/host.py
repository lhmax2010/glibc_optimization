"""Run isolated, disposable ARM linux-user controls; redact all private paths."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import statistics
import subprocess
import tempfile
import time

def main(args):
    sysroot = args.sysroot.resolve()
    ref = args.reference.resolve()
    root = args.scratch.resolve()
    root.mkdir(exist_ok=True, parents=True)
    rows = []
    def run(version, stage, cache, workload, case, enabled, trace=False):
        soname = 'libsr_fixture.so' if workload == 'fixture' else args.soname
        client = 'fixture-client' if workload == 'fixture' else 'measure'
        tuning = (f'glibc.rtld.shared_relro={int(enabled)}:glibc.rtld.shared_relro_dir={cache}:'
                  f'glibc.rtld.shared_relro_list={soname}')
        argv = ['qemu-arm-static', '-L', str(sysroot), '-E', 'LD_DEBUG=statistics',
                '-E', 'GLIBC_TUNABLES=' + tuning]
        if trace:
            argv += ['-strace']
        argv += ['./lib/ld-linux.so.3', '--library-path', './lib:'+str(root),
                 './'+client, 'worker', workload, soname, '1', str(time.monotonic_ns()), '0']
        proc = subprocess.run(argv, cwd=stage, capture_output=True, timeout=30)
        stderr = proc.stderr.decode(errors='replace')
        m = re.search(r'SR(?:11|12) shared=(\d+) private=(\d+) hints=(\d+) hits=(\d+) reason=([\w-]+)', stderr)
        if trace or proc.returncode or m is None:
            (root/f'{version}-{workload}-{case}.log').write_bytes(proc.stderr)
        if proc.returncode or len(proc.stdout) < 24 or m is None:
            raise RuntimeError(f'{version} {workload} {case}: functional check exit {proc.returncode}')
        ready_ns = int.from_bytes(proc.stdout[16:24], 'little')
        row = dict(sequence=len(rows)+1, version=version, workload=workload, case=case,
                   enabled=enabled, correct=True, startup_ns=ready_ns, trace=trace,
                   shared=int(m[1]), private=int(m[2]), hints=int(m[3]), hits=int(m[4]), reason=m[5])
        fields = re.search(r'records=(\d+) hashes=(\d+) equal=(\d+) collision=([\w-]+)',stderr)
        if fields:
            row.update(record_reads=int(fields[1]), elf_hashes=int(fields[2]),
                       equal_pages=int(fields[3]), collision=fields[4])
        if trace:
            # Track successful record opens and actual guest pread64 operations via that fd.
            opened=set()
            n=0
            for line in stderr.splitlines():
                op=re.search(r'openat\([^,]+,"[^"]*\.record",[^)]*\) = (\d+)',line)
                if op: opened.add(int(op[1]))
                rd=re.search(r'pread64\((\d+),.* = (\d+)$',line)
                if rd and int(rd[1]) in opened and int(rd[2]):n+=1
                cl=re.search(r'close\((\d+)\)',line)
                if cl:opened.discard(int(cl[1]))
            row['traced_record_reads']=n
        if version == 'v2':
            expected = {'off':'off', 'producer':'producer', 'traced-reader':'consumer',
                        'missing-directory':'directory','corrupt-image':'image-checksum',
                        'corrupt-record':'boot','changed-file-identity':'identity'}
            if case in expected and row['reason'] != expected[case]:
                raise RuntimeError(f"{workload} {case}: {row['reason']}")
            if case in ('producer','traced-reader'):
                assert row['shared'] > 0 and row['shared'] == row['equal_pages']
                assert row['elf_hashes'] == int(case == 'producer')
            if case in ('missing-directory','corrupt-image','corrupt-record','changed-file-identity'):
                assert row['shared'] == 0 and row['private'] > 0
        rows.append(row)
        return row
    stages = dict(v1=args.v1.resolve(), v2=args.v2.resolve())
    link = root/args.soname
    if link.is_symlink(): raise ValueError("expected a private working copy")
    shutil.copy2(ref,link)
    summary=[]
    with tempfile.TemporaryDirectory(dir=root) as work:
        for workload in ['fixture','reference']:
            for version,stage in stages.items():
                cache=Path(work)/(workload+'-'+version)
                cache.mkdir(mode=0o700)
                run(version,stage,cache,workload,'off',False)
                producer=run(version,stage,cache,workload,'producer',True)
                if version=='v2' and producer['reason']=='producer':
                    target=stage/'lib/libsr_fixture.so' if workload=='fixture' else link
                    key='libsr_fixture.so' if workload=='fixture' else args.soname
                    digest=hashlib.sha256(target.read_bytes()).digest()
                    producer['record_sha256_verified']=digest in (cache/(key+'.record')).read_bytes()
                    if not producer['record_sha256_verified']: raise ValueError('producer identity')
                run(version,stage,cache,workload,'traced-reader',True,trace=True)
            for rep in range(7):
                for version in (('v1','v2') if rep%2==0 else ('v2','v1')):
                    cache=Path(work)/(workload+'-'+version)
                    for enabled in ((False,True) if rep%2==0 else (True,False)):
                        run(version,stages[version],cache,workload,'timing',enabled)
            cache=Path(work)/(workload+'-v2')
            stage=stages['v2']
            run('v2',stage,cache/'absent',workload,'missing-directory',True)
            soname='libsr_fixture.so' if workload=='fixture' else args.soname
            for suffix,offset in [('image',0),('record',0)]:
                f=cache/(soname+'.'+suffix)
                original=f.read_bytes()
                f.chmod(0o600)
                data=bytearray(original);data[offset]^=1
                f.write_bytes(data);f.chmod(0o400)
                run('v2',stage,cache,workload,'corrupt-'+suffix,True)
                f.chmod(0o600);f.write_bytes(original);f.chmod(0o400)
            elf=stage/'lib/libsr_fixture.so' if workload=='fixture' else link
            initial=elf.stat()
            try:
                os.utime(elf,ns=(initial.st_atime_ns,initial.st_mtime_ns+1_000_000_000))
                run('v2',stage,cache,workload,'changed-file-identity',True)
            finally:
                os.utime(elf,ns=(initial.st_atime_ns,initial.st_mtime_ns))
            for version in stages:
                def median(enabled):
                    return round(statistics.median(r['startup_ns'] for r in rows if r['case']=='timing'
                            and r['workload']==workload and r['version']==version and r['enabled']==enabled)/1e6,3)
                summary.append(dict(workload=workload,version=version,off_ms=median(False),on_ms=median(True)))
    limits=[]
    v2=args.v2.resolve()
    for name,argv in [('arm-libc',['qemu-arm-static','-L',str(sysroot),str(v2/'as-limit')]),
                      ('arm-syscall',['qemu-arm-static','-L',str(sysroot),str(v2/'as-limit'),'legacy']),
                      ('host-libc',[str(v2/'as-limit-native')])]:
        result=subprocess.run(argv,capture_output=True,text=True,timeout=15)
        limits.append(dict(environment=name,exit=result.returncode,**json.loads(result.stdout)))
    args.output.write_text(json.dumps(dict(qemu=subprocess.check_output(['qemu-arm-static','--version'],
                 text=True).splitlines()[0],limits=limits,
                 summary=summary,trials=rows),indent=2)+'\n')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('sysroot','reference','scratch','v1','v2','output'):
        parser.add_argument('--'+k,required=True,type=Path)
    parser.add_argument('--soname',required=True)
    main(parser.parse_args())
