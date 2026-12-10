"""Render the two measurement tables directly from the sanitized trial summary."""
import json
import sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text())
print('| Workload | Processes | Total Pss off / on (KiB) | Total saved (KiB) | Target RELRO Pss off / on (KiB) | Target saved (KiB) | RELRO Private_Dirty off / on (KiB) | RELRO Shared_Clean / Shared_Dirty on (KiB) | Hint hits / attempts | Median startup off / on (ms) | Change (ms) |')
print('| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |')
for r in d['rows']:
    if 'on' not in r or 'off' not in r:continue
    a,b=r['off'],r['on']
    def pair(key):return f"{a[key]} / {b[key]}"
    print('| '+' | '.join(map(str,[r['workload'],r['count'],pair('process_pss_kib'),r['saved_process_pss_kib'],
          pair('target_pss_kib'),r['saved_target_pss_kib'],pair('private_dirty_kib'),
          f"{b['shared_clean_kib']:g} / {b['shared_dirty_kib']:g}",f"{b['hits']} / {b['hints']}",
          pair('startup_ms'),r['startup_delta_ms']]))+' |')
print('\n| Fault | Expected reason | Observed reason | Shared pages | Retained pages | Function correct | Expected fallback exercised |')
print('| --- | --- | --- | ---: | ---: | --- | --- |')
for r in d['faults']:
    if not r['kind'].startswith('seed-'):
        print('| '+' | '.join(map(str,[r['kind'],r['expected'],r['reason'],r['shared'],r['private'],r['correct'],r['exercised']]))+' |')
