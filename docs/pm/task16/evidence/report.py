"""Print the Markdown tables for historical domain coverage."""
import json
from pathlib import Path
from statistics import median

captures = json.loads(Path(__file__).with_name('historical_bounds.json').read_text())
scopes = ['Same non-root UID, labels pooled', 'Same UID including root, labels pooled',
          'One read-only image across all consumers']
print('| Design | All libraries, KiB (captures 1 / 2 / 3) | Selected 30, KiB | All / 7.0 MiB | All / Task 14 exact ceiling |')
print('| --- | ---: | ---: | ---: | ---: |')
for i, name in enumerate(scopes):
    all_kib = [c['all_kib'][i] for c in captures]
    selected = [c['selected_kib'][i] for c in captures]
    def triple(items):
        return ' / '.join(map(str, items))
    ratios = [100 * k / c['all_kib'][2] for k, c in zip(all_kib, captures)]
    print(f'| {name} | {triple(all_kib)} | {triple(selected)} | {100*median(all_kib)/7168:.1f}% | {median(ratios):.1f}% |')
print()
order = []
for i in range(3):
    keys = set.union(*(set(c['libraries_kib']) for c in captures))
    rows = [(k, median(c['libraries_kib'].get(k, [0]*3)[i] for c in captures)) for k in keys]
    order.append(sorted(rows, key=lambda r: (-r[1],r[0]))[:10])
print('| Rank | Design 1, alias | KiB | Design 2, alias | KiB | Design 3, alias | KiB |')
print('| ---: | --- | ---: | --- | ---: | --- | ---: |')
for rank, entries in enumerate(zip(*order), 1):
    cells = ' | '.join(f'{alias} | {kib}' for alias, kib in entries)
    print(f'| {rank} | {cells} |')
