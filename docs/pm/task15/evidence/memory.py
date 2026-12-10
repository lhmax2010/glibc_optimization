"""Account complete trial snapshots, including the RELRO image-backed VMAs."""
from collections import Counter,defaultdict
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/'docs/pm/task13/evidence'))
from baseline import read_headers,split_raw,scan

def collect(raw,aliases,selection,seq):
    data=read_headers(raw/f'{seq}.headers')
    cache={}
    for alias,soname in selection.items():
        if soname is None: continue
        cache.setdefault(soname+'.image',[]).append(alias)
    mdir=raw/(seq+'-maps')
    attempted,read=split_raw(raw/(seq+'.smaps'),mdir)
    all_pss=0
    libs=defaultdict(Counter)
    coverage=Counter()
    for f in sorted(mdir.glob('*.smaps')):
        paths={}
        in_process=set()
        for v in scan.read_smaps(f):
            all_pss+=v.fields.get('Pss',0)
            if v.path.startswith('/run/shared-relro/'):
                if v.perms!='r--p' or not v.path.endswith('.image'):
                    continue
                candidates=cache.get(Path(v.path).name,[])
                if len(candidates)!=1:
                    raise ValueError('ambiguous image-to-SONAME join')
                alias=candidates[0]
                row=libs[alias]
                row['image_mapped_pages']+=(v.end-v.start)//4096
                row['image_shared_resident_kib']+=sum(v.fields.get(k,0) for k in ('Shared_Clean','Shared_Dirty'))
                row['RELRO_Pss']+=v.fields.get('Pss',0)
                row['RELRO_Private_Dirty']+=v.fields.get('Private_Dirty',0)
                in_process.add(alias)
                continue
            if not v.path.startswith('/') or not v.inode:continue
            ma,mi=[int(x,16) for x in v.device.split(':')]
            k=ma,mi,v.inode,v.path
            if k in data:paths[v.path]=k
        stats,cov=scan.account(data,paths,[f])
        coverage.update(cov)
        for k,r in stats.items():
            alias=aliases[k[3]]
            if k[3].startswith('/run/shared-relro/'):continue
            in_process.add(alias)
            for field in ('Private_Dirty','Pss'):
                libs[alias]['RELRO_'+field]+=r['RELRO'][field]
        for alias in in_process:libs[alias]['processes']+=1
    totals=Counter()
    for r in libs.values():totals.update(r)
    return dict(sequence=seq,attempted=attempted,read=read,system_pss_kib=all_pss,
                totals=totals,coverage=coverage,libraries=libs)

if __name__=='__main__':
    raw,aliases,selection,output=map(Path,sys.argv[1:])
    paths=sorted(raw.glob('*.smaps'))
    names=json.loads(aliases.read_text())
    additional=set()
    for f in paths:
        additional.update(key[3] for key in read_headers(raw/(f.stem+'.headers')))
    names.update({n:f'X{i:04d}' for i,n in enumerate(sorted(additional-names.keys()),1)})
    selected=json.loads(selection.read_text())
    rows=[collect(raw,names,selected,f.stem) for f in paths]
    output.write_text(json.dumps(rows,indent=1)+'\n')
