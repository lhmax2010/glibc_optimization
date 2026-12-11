"""Join a stock sample to Task 13 aliases and summarize observed credentials."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

PM=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(PM/'task15/evidence'))
from memory import collect, read_headers

p=argparse.ArgumentParser(description=__doc__)
for key in ('private','aliases','selection','output'):
    p.add_argument(key,type=Path)
a=p.parse_args()
names=json.loads(a.aliases.read_text())
selection=json.loads(a.selection.read_text())
new=sorted({key[3] for key in read_headers(a.private/'stock.headers')}-names.keys())
names.update({path:f'X{i:04d}' for i,path in enumerate(new,1)})
row=collect(a.private,names,selection,'stock')
owners={}
with (a.private/'stock.smaps').open(errors='replace') as stream:
    for line in stream:
        m=re.fullmatch(r'%BEGIN (\d+) status\n',line)
        if m:
            fields={}
            for line in stream:
                if line.startswith('%END '):
                    break
                key,sep,value=line.rstrip().partition(':')
                if sep:
                    fields[key]=value.strip()
            if fields.get('Uid') and fields.get('Label'):
                owners[m[1]]=fields
        else:
            m=re.fullmatch(r'After (\d+) (\d+)\n',line)
            if m and m[1] in owners:
                owners[m[1]]['after']=m[2]
summaries=Counter()
domains=set()
for f in (a.private/'stock-maps').glob('*.smaps'):
    if f.stat().st_size==0:
        continue
    info=owners.get(f.stem,{})
    if not info.get('Start') or info['Start']!=info.get('after'):
        summaries['unverified_domain']+=1
        continue
    uid=info['Uid'].split()[1]
    domains.add((uid,info['Label']))
    summaries['root' if uid=='0' else 'non_root']+=1
row['credential_coverage_nonempty']=dict(summaries)
row['distinct_effective_uid_label_pairs']=len(domains)
row['selected_mappers']={name:row['libraries'].get(name,{}).get('processes',0) for name in sorted(selection)}
del row['libraries']
a.output.write_text(json.dumps(row,indent=2)+'\n')
