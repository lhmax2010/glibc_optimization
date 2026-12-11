"""Account stock, trial and restored snapshots without exposing identities."""
import argparse
from collections import Counter,defaultdict
import json
from pathlib import Path
import sys

from domain_ceiling import baseline,process_domains,scan

PM=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(PM/'task15/evidence'))
from memory import collect

p=argparse.ArgumentParser(description=__doc__)
for key in ('private','aliases','selection','output'):
    p.add_argument(key,type=Path)
args=p.parse_args()
raw=args.private
names=json.loads(args.aliases.read_text())
selection=json.loads(args.selection.read_text())
phases=[s.stem for s in sorted(raw.glob('*.smaps')) if (s.with_suffix('.headers')).exists()]
all_names=set()
for name in phases:
    all_names.update(k[3] for k in baseline.read_headers(raw/(name+'.headers')) if not k[3].startswith('/run/shared-relro/'))
names.update({name:f'X{i:04d}' for i,name in enumerate(sorted(all_names-names.keys()),1)})
by_image={soname+'.image':alias for alias,soname in selection.items() if soname}
domains={}
uids={}
def add_key(d,key,prefix):
    return d.setdefault(key,f'{prefix}{len(d)+1:03d}')
def decode(name):
    user_group,label=name.split('-',1)
    if len(user_group)!=16:
        raise ValueError('invalid cache directory key')
    return int(user_group[:8],16),int(user_group[8:],16),bytes.fromhex(label).decode(errors='surrogateescape')

rows=[]
for phase in phases:
    row=collect(raw,names,selection,phase)
    assigned=process_domains(raw/(phase+'.smaps'))
    grouped=defaultdict(Counter)
    per_library=defaultdict(Counter)
    first_mapper={}
    multi_mapper=set()
    for file in sorted((raw/(phase+'-maps')).glob('*.smaps')):
        seen=set()
        shared_resident_libraries=set()
        from_domains=set()
        for v in scan.read_smaps(file):
            path=Path(v.path)
            if not v.path.startswith('/run/shared-relro/') or path.name not in by_image or v.perms!='r--p':
                continue
            group_key=decode(path.parent.name)
            domain=add_key(domains,group_key,'A')
            info=assigned.get(file.stem,{})
            if info:
                uid,gid,label=group_key
                observed=(int(info['Uid'].split()[1]),int(info['Gid'].split()[1]),info['Label'])
                if (uid,gid,label)!=observed:
                    raise ValueError('cache key and sampled credentials differ')
            library=by_image[path.name]
            mapped_pages=(v.end-v.start)//4096
            grouped[domain]['page_mappings']+=mapped_pages
            grouped[domain]['pss_kib']+=v.fields.get('Pss',0)
            shared_kib=v.fields['Shared_Clean']+v.fields['Shared_Dirty']
            if shared_kib:
                shared_resident_libraries.add(library)
            grouped[domain]['resident_shared_kib']+=shared_kib
            per_library[library]['page_mappings']+=mapped_pages
            per_library[library]['resident_shared_kib']+=shared_kib
            if not v.inode or v.offset%4096:
                raise ValueError('invalid image-backed VMA identity')
            for offset in range(v.offset,v.offset+mapped_pages*4096,4096):
                page=(domain,library,v.device,v.inode,offset)
                if first_mapper.setdefault(page,file.stem)!=file.stem:
                    multi_mapper.add(page)
            seen.add(library)
            from_domains.add(domain)
        for library in seen:
            per_library[library]['image_processes']+=1
        for library in shared_resident_libraries:
            per_library[library]['resident_shared_processes']+=1
        for domain in from_domains:
            grouped[domain]['image_processes']+=1
    cache=raw/(phase+'.cache')
    for domain,library,*_ in multi_mapper:
        grouped[domain]['multi_process_offsets']+=1
        per_library[library]['multi_process_offsets']+=1
    if cache.exists():
        for line in cache.read_text().splitlines():
            info=line.split(maxsplit=1)
            if len(info)==2 and info[0].isdigit() and info[1]!='/run/shared-relro':
                d=add_key(domains,decode(Path(info[1]).name),'A')
                grouped[d]['cache_disk_kib']=int(info[0])
    row['domains']={a:dict(grouped[a],uid=add_key(uids,d[0],'U'),root=(d[0]==0)) for d,a in domains.items() if a in grouped}
    row['selected']={a:dict(per_library[a]) for a in sorted(selection)}
    trial_data=json.loads((raw/'receipt.json').read_text()) if (raw/'receipt.json').exists() else {}
    receipt=next((s for s in trial_data.get('states',[]) if s['label']==phase),{})
    row['cache_total_kib']=receipt.get('cache_kib')
    row['failed']=receipt.get('failed')
    del row['libraries']
    rows.append(row)
args.output.write_text(json.dumps(rows,indent=1)+'\n')
