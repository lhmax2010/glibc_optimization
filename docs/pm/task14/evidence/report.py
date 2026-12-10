"""Validate native cohorts and produce the alias-only tables used in the reports."""
import argparse
import json
import math
from pathlib import Path
import re
from statistics import median
import tarfile


def percentile(values, p):
    return sorted(values)[math.ceil(len(values)*p)-1]


def native(archive):
    fields=('record_us','identity_us','view_us','compare_us','replace_us','hash_us','write_us','maps','writes')
    rows=[]
    with tarfile.open(archive) as t:
        for f in t:
            m=re.fullmatch(r'results/(profile|optimized)-(\d+)-(\d+)-([01])-(\w+)\.json',f.name)
            if not m: continue
            variant,n,rep,on,case=m.groups()
            n,rep,on=map(int,(n,rep,on))
            workers=json.load(t.extractfile(f))['workers']
            logs=t.extractfile(f.name[:-5]+'.times').read().decode().splitlines()
            assert len(workers)==len(logs)==n
            times={}
            for line in logs:
                idx=int(re.match(r'debug\.(\d+) SR14 ',line)[1])
                vals={k:int(v) for k,v in re.findall(r'(\w+)=(\d+)',line)}
                assert set(vals)==set(fields) and idx not in times
                times[idx]=vals
            assert set(times)==set(range(n))
            for i,w in enumerate(workers):
                assert w['correct'] and i==w['index']
                reason={'boot':'boot','missing':'directory','corrupt':'image-checksum'}.get(case)
                if not reason:
                    reason=('producer' if i==0 else 'consumer') if on else 'off'
                if reason=='consumer' and w['reason']=='hint-miss':
                    reason='hint-miss'
                assert w['reason']==reason,(variant,n,rep,case,i,w['reason'])
                assert times[i]['writes']==int(reason=='producer')
                if reason in ('producer','consumer'):
                    assert w['shared'] and times[i]['maps']>0
                else:
                    assert w['shared']==times[i]['maps']==0
                w.update(times[i])
            rows.append(dict(variant=variant,n=n,rep=rep,on=on,case=case,workers=workers))
    expected={(v,n,r,o,'normal') for v in ('profile','optimized') for n in (1,10,30)
              for r in (1,2,3) for o in (0,1)}
    expected.update(('optimized',n,r,o,'unprofiled') for n in (1,10,30) for r in (1,2,3) for o in (0,1))
    expected.update(('optimized',30,r,0,'simultaneous') for r in (1,2,3))
    expected.update(('optimized',1,0,1,c) for c in ('missing','boot','corrupt'))
    assert len(rows)==len(expected) and {(r['variant'],r['n'],r['rep'],r['on'],r['case']) for r in rows}==expected
    with tarfile.open(archive) as t:
        order=re.findall(r'^\+ name=((?:profile|optimized)-\d+-\d+-[01]-\w+)$',
                         t.extractfile('run.log').read().decode().replace('\r',''),re.M)
    assert len(order)==len(set(order))==len(rows)
    sequence={key:i for i,key in enumerate(order,1)}
    for r in rows:
        key='{variant}-{n}-{rep}-{on}-{case}'.format(**r)
        r['sequence']=sequence[key]
    return sorted(rows,key=lambda r:r['sequence'])


def write(rows, directory):
    (directory/'cohorts.json').write_text(json.dumps(rows,indent=1)+'\n')
    def workers(v,n,on,case='normal'):
        return [w for r in rows if (r['variant'],r['n'],r['on'],r['case'])==(v,n,on,case) for w in r['workers']]
    table=['| Variant | Processes | Sharing | Workers | Record | Identity | View | Compare | Replace | Hash | Write |',
           '| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
    startup=[]
    for v in ('profile','optimized'):
        for n in (1,10,30):
            for on in (0,1):
                group=workers(v,n,on)
                for role in sorted({w['reason'] for w in group}):
                    g=[w for w in group if w['reason']==role]
                    pairs=[]
                    for field in ('record','identity','view','compare','replace','hash','write'):
                        vals=[w[field+'_us'] for w in g]
                        pairs.append(f'{median(vals):g} / {percentile(vals,.9)}')
                    table.append('| '+' | '.join(map(str,[v,n,role,len(g),*pairs]))+' |')
            off,on=[[w['startup_ns']/1e6 for w in workers(v,n,e)] for e in (0,1)]
            maps=[w['maps'] for w in workers(v,n,1)]
            startup.append(f'| {v} | {n} | {median(off):.3f} | {median(on):.3f} | {median(on)-median(off):+.3f} | {median(maps):g} |')
    for n in (1,10,30):
        groups=[workers('optimized',n,on,'unprofiled') for on in (0,1)]
        off,on=[median(w['startup_ns'] for w in group)/1e6 for group in groups]
        maps=median(w['maps'] for w in groups[1])
        startup.append(f'| optimized, phase clock off | {n} | {off:.3f} | {on:.3f} | {on-off:+.3f} | {maps:g} |')
    sim=[w['startup_ns']/1e6 for w in workers('optimized',30,0,'simultaneous')]
    off=[w['startup_ns']/1e6 for w in workers('optimized',1,0,'unprofiled')]
    stagger=[w['startup_ns']/1e6 for w in workers('optimized',30,0,'unprofiled')]
    table+=['','| Variant | Processes | Off median (ms) | On median (ms) | Difference (ms) | Mapping calls, on median |',
            '| --- | ---: | ---: | ---: | ---: | ---: |',*startup,'',
            f'Across 90 sharing-disabled barrier workers, startup was {median(sim):.3f} ms at the median and {percentile(sim,.9):.3f} ms at p90. The staggered 30-worker control median was {median(stagger):.3f} ms and the single-worker control median was {median(off):.3f} ms.']
    (directory/'startup_tables.md').write_text('\n'.join(table)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('archive',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    write(native(a.archive),a.output)
