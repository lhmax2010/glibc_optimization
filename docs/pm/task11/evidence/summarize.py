"""Summarize complete independent process cohorts from per-trial JSON, in recorded order."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean, median

def summarize(trials):
    groups=defaultdict(list)
    faults=[]
    for i,t in enumerate(trials,1):
        w=t["workers"];n=t["count"]
        assert t['sequence']==i and n==len(w) and all(x['correct'] for x in w)
        assert [x['index'] for x in w]==list(range(n))
        for x in w:
            assert 0<=x['hits']<=x['hints']<=1 and x['target_pss_kib']<=x['process_pss_kib']
            if t['enabled']:assert x['shared']+x['private']==x['target_pages']
            else: assert x['shared']==x['hits']==x['hints']==0
        if t['kind']!='main':
            expected={'missing-dir':'directory','changed-image':'image-checksum','changed-image-retry':'image-checksum','changed-record':'boot'}.get(t['kind'],'producer')
            faults.append(dict(kind=t['kind'],expected=expected,exercised=(w[0]['reason']==expected),
                               reason=w[0]['reason'],correct=w[0]['correct'],
                               shared=w[0]['shared'],private=w[0]['private']))
            continue
        groups[t['workload'],n,t['enabled']].append(t)
    rows=[]
    for lib,n in sorted({(k[0],k[1]) for k in groups}):
        row=dict(workload=lib,count=n)
        for mode,tag in [(0,'off'),(1,'on')]:
            reps=groups[lib,n,mode]
            if len(reps)!=3:continue
            assert {r['replicate'] for r in reps}=={1,2,3}
            ws=[w for r in reps for w in r['workers']]
            stats={}
            for field in ('process_pss_kib','target_pss_kib','private_dirty_kib','shared_clean_kib','shared_dirty_kib',
                          'shared','private','target_pages'):
                stats[field]=round(mean(sum(w[field] for w in r['workers']) for r in reps),2)
            stats['startup_ms']=round(median(w['startup_ns'] for w in ws)/1e6,3)
            stats['leader_ms']=round(median(r['workers'][0]['startup_ns'] for r in reps)/1e6,3)
            stats['reason_counts']={v:sum(w['reason']==v for w in ws) for v in sorted({w['reason'] for w in ws})}
            stats['pages_per_worker_range']=[min(w['shared'] for w in ws),max(w['shared'] for w in ws)]
            stats['hints']=sum(w['hints'] for w in ws);stats['hits']=sum(w['hits'] for w in ws)
            row[tag]=stats
        if 'off' in row and 'on' in row:
            for field in ('process_pss_kib','target_pss_kib'):
                row['saved_'+field]=round(row['off'][field]-row['on'][field],2)
            totals={}
            for mode in (0,1):
                totals[mode]={r['replicate']:sum(w['target_pss_kib'] for w in r['workers']) for r in groups[lib,n,mode]}
            row['target_pss_saved_kib_by_replicate']=[totals[0][i]-totals[1][i] for i in (1,2,3)]
            row['startup_delta_ms']=round(row['on']['startup_ms']-row['off']['startup_ms'],3)
        rows.append(row)
    return dict(rows=rows,faults=faults,completed_trials=len(trials))
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('trials',type=Path);ap.add_argument('output',type=Path)
    args=ap.parse_args()
    args.output.write_text(json.dumps(summarize(json.loads(args.trials.read_text())),indent=2)+'\n')
