"""Summarize private TV streams and attribute between-capture counter deltas."""
import argparse
from pathlib import Path
import json


def read(path):
    lines=path.read_text().splitlines()
    if (not lines or lines[0]!='BEGIN' or lines[-1]!='END'):
        raise ValueError(f'incomplete capture: {path.name}')
    result={'processes':[],'counters':{}}
    counters=None
    for line in lines[1:-1]:
        key,*fields=line.split()
        if key=='BOOT':
            result['boot']=fields[0]
        elif key=='COUNTERS':
            if fields[0] in result['counters']:
                raise ValueError('duplicate counter marker')
            counters=result['counters'][fields[0]]={}
        elif key=='PROCESS':
            pid,start,vmas,rss,pss,dirty=map(int,fields)
            result['processes'].append((pid,start,vmas,rss,pss,dirty))
        elif key=='COVERAGE':
            result['attempted'],result['read']=map(int,fields)
        elif key=='cpu':
            values=[int(x) for x in fields]
            if len(values)<8:
                raise ValueError('incomplete CPU counters')
            # Guest ticks are already included in user and nice.
            counters['cpu_ticks']=dict(zip(('user','nice','system','idle','iowait','irq','softirq','steal'),values))
        elif key=='UPTIME':
            counters['uptime_seconds']=float(fields[0])
        elif key in ('pgfault','pgmajfault'):
            counters[key]=int(fields[0])
        else:
            raise ValueError(f'unrecognized capture record: {key}')
    assert result['read']==len(result['processes'])<=result['attempted']
    assert len({p[0] for p in result['processes']})==result['read']
    assert set(result['counters'])=={'before','after'}
    assert result.get('boot')
    for c in result['counters'].values():
        assert c.keys()=={'cpu_ticks','uptime_seconds','pgfault','pgmajfault'}
    return result


def delta(before,after):
    ticks={k:after['cpu_ticks'][k]-v for k,v in before['cpu_ticks'].items()}
    pages={k:after[k]-before[k] for k in ('pgfault','pgmajfault')}
    seconds=after['uptime_seconds']-before['uptime_seconds']
    if seconds<=0 or min(*ticks.values(),*pages.values())<0:
        raise ValueError('counter reset or nonpositive observation interval')
    total=sum(ticks.values())
    if total<=0:
        raise ValueError('no CPU ticks during the observation')
    return dict(seconds=seconds,cpu_ticks=ticks,**pages,
                non_idle_fraction=(total-ticks['idle']-ticks['iowait'])/total,
                faults_per_second=pages['pgfault']/seconds,major_faults_per_second=pages['pgmajfault']/seconds)


def analyze(paths):
    aliases={}
    rows=[]
    previous=None
    boot=None
    for path in paths:
        data=read(path)
        if boot is not None and boot!=data['boot']:
            raise ValueError('capture series crosses a reboot')
        boot=data['boot']
        counters=data['counters']
        processes=[]
        totals=dict(rss_kib=0,pss_kib=0,private_dirty_kib=0)
        for pid,start,vmas,rss,pss,dirty in sorted(data['processes']):
            if not vmas:
                continue
            alias=aliases.setdefault((pid,start),f'P{len(aliases)+1:04d}')
            row=dict(rss_kib=rss,pss_kib=pss,private_dirty_kib=dirty)
            for key,value in row.items():
                totals[key]+=value
            processes.append(dict(alias=alias,**row))
        rows.append(dict(sample=len(rows)+1,attempted=data['attempted'],read=data['read'],
                         nonempty=len(processes),totals=totals,processes=processes,
                         sweep=delta(counters['before'],counters['after']),
                         between_sweeps=delta(previous,counters['before']) if previous else None))
        previous=counters['after']
    return rows


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('captures',nargs=3,type=Path,help='Three captures in order from one boot and scenario')
    args=parser.parse_args()
    args.output.write_text(json.dumps(analyze(args.captures),indent=2)+'\n')
