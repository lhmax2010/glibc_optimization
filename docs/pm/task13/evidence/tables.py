"""Render the native comparison, baseline and allocator tables from public JSON."""
import argparse
import json
from pathlib import Path
from statistics import median

PM=Path(__file__).resolve().parents[2]

def read(path):return json.loads((PM/path).read_text())
def table(header,rows):
    print('| '+' | '.join(header)+' |')
    print('| '+' | '.join(['---']*len(header))+' |')
    for row in rows:print('| '+' | '.join(str(cell) for cell in row)+' |')

def native():
    current=read('task12/evidence/board-summary.json')['rows']
    prior=read('task11/evidence/summary.json')['rows']
    out=[]
    for c in current:
        v=next(x for x in prior if (x['workload'],x['count'])==(c['workload'],c['count']))
        row=[c['workload'],c['count']]
        for obj in (v,c):
            off,on=obj['off'],obj['on']
            hits,attempts=on['hits'],on['hints']
            rate=f'{hits}/{attempts} ({hits/attempts:.1%})' if attempts else '0/0 (n/a)'
            row += [f"{off['target_pss_kib']:g} / {on['target_pss_kib']:g}",
                    rate,f"{obj['startup_delta_ms']:+.3f}"]
        row.append(f"{c['off']['process_pss_kib']:g} / {c['on']['process_pss_kib']:g}")
        out.append(row)
    table(['Workload','Processes','v1 target Pss off/on (KiB)','v1 hits/attempts','v1 delta (ms)',
           'v2 target Pss off/on (KiB)','v2 hits/attempts','v2 delta (ms)','v2 process Pss off/on (KiB)'],out)

def baseline():
    data=read('task13/evidence/baseline.json')
    table(['Capture','Processes read / attempted','Nonempty','System Pss (KiB)','RELRO Private_Dirty (KiB)',
           'RW Private_Dirty (KiB)','RELRO Pss (KiB)','RW Pss (KiB)'],
          [[r['sequence'],f"{r['read']} / {r['attempted']}",r['coverage']['readable_nonempty_smaps'],r['system_pss_kib'],
            *(r['totals'].get(f,0) for f in ('RELRO_Private_Dirty','RW_Private_Dirty','RELRO_Pss','RW_Pss'))] for r in data])
    print()
    libs={lib for r in data for lib in r['libraries']}
    def values(lib,field):
        return [r['libraries'].get(lib,{}).get(field,0) for r in data]
    ranking=sorted(libs,key=lambda lib:(-median(values(lib,'RELRO_Private_Dirty')),lib))
    table(['Dedicated alias','Median mapping processes','RELRO Private_Dirty in three captures (KiB)','Median RW Private_Dirty (KiB)'],
          [[lib,median(values(lib,'processes')),' / '.join(map(str,values(lib,'RELRO_Private_Dirty'))),
            median(values(lib,'RW_Private_Dirty'))] for lib in ranking[:10]])

def allocator():
    current=read('task13/evidence/allocator-summary.json')
    prior=read('task9/evidence/reference-summary.json')
    rows=[]
    for load in ('idle','w2','sparse'):
        for label,data,groups in [('product',current,('disabled','default')),('reference',prior,('0','1'))]:
            pair=[data.get(load+'/'+g,{}) for g in groups]
            if any(r.get('status') not in ('ok','incomplete') or not r.get('completed') for r in pair):continue
            def rss(r):return r['valley_kib'][-1] if load=='idle' else r['rss_mean_kib']
            def free(r):return '/'.join(f'{x/1000:.2f}' for x in r['free_ns'])
            us=pair[1].get('work_us_per_extra_minor')
            rows.append([load,label,' / '.join(str(r['completed']) for r in pair),' / '.join(f'{rss(r):,.1f}' for r in pair),free(pair[0]),free(pair[1]),
                         f'{us:.2f}' if us is not None else 'Unavailable'])
    table(['Load','Runtime','Runs off/on','RSS off/on (KiB)','Off free p50/p95/p99 (µs)','On free p50/p95/p99 (µs)',
           'Equal-work µs per extra minor fault'],rows)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('section',choices=('native','baseline','allocator'))
    {'native':native,'baseline':baseline,'allocator':allocator}[p.parse_args().section]()
