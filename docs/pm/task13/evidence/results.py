"""Produce public numeric trial records from private completed board captures."""
import argparse
import json
from pathlib import Path
import re
import sys
import tarfile

HERE=Path(__file__).resolve().parent
PM=HERE.parents[1]
sys.path.insert(0,str(PM/'task11/evidence'))
from summarize import summarize as summarize_cohorts
sys.path.insert(0,str(PM/'task9/evidence'))
from collect_windows import collect_trial
from summarize_windows import summarize as summarize_windows
from baseline import account
from registration import registration

def write(path,value):
    path.write_text(json.dumps(value,indent=1)+'\n')

def extract(path,folder):
    with tarfile.open(path) as tar:
        tar.extractall(folder,filter='data')

def collect(raw):
    public=PM/'task12/evidence'
    if (raw/'idle-after').exists():
        write(HERE/'registration.json',registration(raw))
    if (raw/'headers').exists() and (raw/'snapshot-3').exists():
        write(HERE/'baseline.json',account(raw))
    folder=raw/'unpacked'
    folder.mkdir(exist_ok=True)
    for name in ('partial','results','allocator-results'):
        if (raw/(name+'.tar')).exists():extract(raw/(name+'.tar'),folder)
    rows=[]
    if (folder/'order').exists():
        for line in (folder/'order').read_text().splitlines():
            seq,work,mode,n,rep,kind=line.split()
            f=folder/('trials/'+seq+'.json')
            if not f.exists():break
            row=json.loads(f.read_text())
            rows.append(dict(sequence=int(seq),workload=work,enabled=int(mode),count=int(n),
                             replicate=int(rep),kind=kind,**row))
        write(public/'board-trials.json',rows)
        summary=summarize_cohorts(rows)
        receipt=folder/'reference.sha256'
        if receipt.exists():
            value=receipt.read_text().strip()
            if not re.fullmatch('[0-9a-f]{64}',value):raise ValueError('invalid reference identity')
            summary['dedicated_reference_sha256']=value
        write(public/'board-summary.json',summary)
    limits=[]
    order=folder/'limits/order'
    for line in (order.read_text().splitlines() if order.exists() else []):
        trial,headroom,rc=line.split()
        f=order.parent/(trial+'.json')
        row=json.loads(f.read_text()) if f.stat().st_size else {'headroom_kib':int(headroom)}
        row['exit']=int(rc)
        text=f.with_suffix('.err').read_text(errors='replace')
        m=re.search(r'SR12 shared=(\d+) private=(\d+) hints=(\d+) hits=(\d+) reason=([\w-]+)',text)
        if m: row.update(reason=m[5],shared=int(m[1]),private=int(m[2]))
        row['seed']=f.stem=='seed'
        limits.append(row)
    if limits:
        write(public/'board-limits.json',sorted(limits,key=lambda r:(not r['seed'],r['headroom_kib'])))
    folder=folder/'result'
    if (folder/'order.tsv').exists():
        rows=[collect_trial(folder,'product',*line.split()) for line in (folder/'order.tsv').read_text().splitlines()]
        write(HERE/'allocator-trials.json',rows)
        write(HERE/'allocator-summary.json',summarize_windows(rows))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('raw',type=Path)
    collect(p.parse_args().raw)
