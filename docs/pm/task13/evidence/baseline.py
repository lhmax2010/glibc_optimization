"""Join private program-header prefixes to complete smaps reads by file identity."""
import argparse
import base64
from collections import Counter, defaultdict
import json
import os
from pathlib import Path
import re
import struct
import sys

ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/'tools/relro_scan'))
import scan

def read_headers(path):
    objects={}
    with path.open() as stream:
        for line in stream:
            if not line.startswith('%ELF '): continue
            _,dev,ino,name=line.strip().split(' ',3)
            data=base64.b64decode(''.join(iter_until(stream,'%END_ELF')))
            if data[:6]!=b'\x7fELF\x01\x01' or len(data)<52:continue
            if struct.unpack_from('<H',data,18)[0]!=40:continue
            phoff=struct.unpack_from('<I',data,28)[0]
            size,num=struct.unpack_from('<HH',data,42)
            if size!=32 or phoff+size*num>len(data): continue
            loads=[]
            relro=None
            for i in range(num):
                kind,off,va,_,filesz,memsz,flags,_=struct.unpack_from('<8I',data,phoff+i*size)
                if kind==1:
                    loads.append(scan.Segment('LOAD',off,va,filesz,memsz,'W' if flags&2 else ''))
                elif kind==0x6474e552:relro=scan.floor(va),scan.floor(va+memsz)
            if loads:
                n=int(dev,16)
                key=(os.major(n),os.minor(n),int(ino),name)
                objects[key]=({},loads,relro)
    return objects

def iter_until(stream, marker):
    for line in stream:
        if line.rstrip()==marker:return
        yield line
    raise ValueError('truncated record')

def split_raw(path,folder):
    folder.mkdir(exist_ok=True)
    attempted=read=0
    with path.open(errors='surrogateescape') as stream:
        for line in stream:
            if line.rstrip()=='%END_SNAPSHOT':return attempted,read
            match=re.fullmatch(r'%BEGIN (\d+) smaps\n',line)
            if not match: continue
            attempted+=1
            pid=match[1]
            out=folder/(pid+'.smaps')
            with out.open('w',errors='surrogateescape') as dst:
                for line in stream:
                    if line.startswith('%END '):break
                    dst.write(line)
            tag,p,k,rc=line.split()
            assert (tag,p,k)==('%END',pid,'smaps')
            if rc=='0':read+=1
            else:out.unlink()
    raise ValueError('missing snapshot trailer')

def account(raw):
    stem=json.loads((raw.parent/'reference-settings.json').read_text())['reference_stem']
    objects=read_headers(raw/'headers')
    names=sorted({key[3] for key in objects})
    aliases={name:f'B{i:04d}' for i,name in enumerate(names,1)}
    (raw/'aliases.json').write_text(json.dumps(aliases,indent=2)+'\n')
    snapshots=[]
    for seq in (1,2,3):
        folder=raw/f'maps-{seq}'
        attempted,read=split_raw(raw/f'snapshot-{seq}',folder)
        totals=Counter()
        libs=defaultdict(Counter)
        crypto=Counter()
        missing=set()
        all_pss=0
        for file in sorted(folder.glob('*.smaps')):
            paths={}
            for v in scan.read_smaps(file):
                all_pss+=v.fields.get('Pss',0)
                if not v.path.startswith('/') or not v.inode: continue
                ma,mi=(int(x,16) for x in v.device.split(':'))
                key=ma,mi,v.inode,v.path
                if key in objects:paths[v.path]=key
                elif re.search(r'\.so(\.|$)',v.path):missing.add(v.path)
            stats,cov=scan.account(objects,paths,[file])
            totals.update(cov)
            for key,stat in stats.items():
                name=key[3]
                row=libs[aliases[name]]
                row['processes']+=1
                for label in ('RELRO','RW'):
                    for field in ('Private_Dirty','Pss'):
                        row[label+'_'+field]+=stat[label][field]
                version=Path(name).name.removeprefix(stem+'.')
                if re.fullmatch(r'\d+(?:\.\d+)*',version):
                    crypto['reference-abi-'+version]+=1
        combined=Counter()
        for row in libs.values():combined.update(row)
        snapshots.append(dict(sequence=seq,attempted=attempted,read=read,
            system_pss_kib=all_pss, totals=dict(combined),coverage=dict(totals),
            unmatched_library_paths=len(missing),libraries=libs,crypto_mappers=crypto))
    return snapshots

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('raw',type=Path)
    p.add_argument('output',type=Path)
    args=p.parse_args()
    args.output.write_text(json.dumps(account(args.raw),indent=1)+'\n')
