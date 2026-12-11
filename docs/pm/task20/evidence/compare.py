"""Render the TV memory and CPU tables from the public series evidence."""
from argparse import ArgumentParser
from pathlib import Path
from statistics import median
import json


def measures(samples):
    intervals = [sample['between'] for sample in samples if sample['between']]
    seconds = sum(d['seconds'] for d in intervals)
    ticks = sum(sum(d['cpu_ticks'].values()) - d['cpu_ticks']['idle'] - d['cpu_ticks']['iowait']
                for d in intervals)
    result = [[s['system_pss_kib'] for s in samples]]
    for key in ('pss_kib', 'private_dirty_kib'):
        result.append([sum(v[key] for v in s['selected'].values()) for s in samples])
    return result, [ticks, ticks / seconds, sum(d['pgfault'] for d in intervals) / seconds,
                    sum(d['pgmajfault'] for d in intervals) / seconds]


def tables(data):
    rows = {}
    print('| State | Scene | Captures | System Pss, KiB | Selected Pss, KiB | Selected Private_Dirty, KiB | Busy ticks | Busy ticks/s | Faults/s | Major faults/s |')
    print('| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |')
    for state in ('stock', 'off', 'restored'):
        for scene in ('idle', 'ott'):
            samples = data.get(state + '-' + scene, [])
            fields = ['—'] * 7
            if len(samples) == 3:
                memory, rates = measures(samples)
                fields = [f'{median(v):,.0f} ({min(v):,}–{max(v):,})' for v in memory]
                fields += [f'{v:,.2f}' for v in rates]
                rows[state, scene] = [median(v) for v in memory] + rates[1:]
            print('| ' + ' | '.join([state, scene.upper() if scene == 'ott' else scene, str(len(samples)), *fields]) + ' |')
    if any((s, c) in rows and ('stock', c) in rows for s in ('off','restored') for c in ('idle','ott')):
        print('\n| Difference from stock | Scene | System Pss, KiB | Selected Pss, KiB | Selected Private_Dirty, KiB | Busy ticks/s | Faults/s | Major faults/s |')
        print('| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |')
        for state in ('off', 'restored'):
            for scene in ('idle', 'ott'):
                if (state, scene) in rows and ('stock', scene) in rows:
                    diff = [x-y for x,y in zip(rows[state, scene], rows['stock', scene])]
                    print('| ' + ' | '.join([state, scene, *(f'{v:+,.2f}' for v in diff)]) + ' |')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('receipt', type=Path)
    tables(json.loads(parser.parse_args().receipt.read_text())['samples'])
