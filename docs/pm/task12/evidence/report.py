"""Print tables from the host trial record. Times are emulator-relative."""
import json
import sys
from pathlib import Path

data=json.loads(Path(sys.argv[1]).read_text())
rows=data['trials']
print('| Workload | Loader | Median off (ms) | Median enabled (ms) | Delta (ms) | Reader record reads | Reader matched / target pages | Pages shared |')
print('| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |')
for group in data['summary']:
    row=next(r for r in rows if r['workload']==group['workload'] and r['version']==group['version']
             and r['case']=='traced-reader')
    print('| {} | {} | {:.3f} | {:.3f} | {:+.3f} | {} | {} / {} | {} |'.format(
          group['workload'],group['version'],group['off_ms'],group['on_ms'],group['on_ms']-group['off_ms'],
          row.get('record_reads',row.get('traced_record_reads','unknown')),row.get('equal_pages',row['shared']),
          row['shared']+row['private'],row['shared']))
print()
print('| Fault or identity control | Workload | Loader outcome | Function correct | Original pages retained |')
print('| --- | --- | --- | --- | ---: |')
for r in rows:
    if r['case'] in ('missing-directory','corrupt-image','corrupt-record','changed-file-identity'):
        print(f"| {r['case']} | {r['workload']} | {r['reason']} | {r['correct']} | {r['private']} |")
print()
print('| Address limit control | Read back 1 byte | Temporary mmap errno | Preparation failure verified |')
print('| --- | --- | ---: | --- |')
for test in data['limits']:
    print(f"| {test['environment']} | {test['limit_read_back_as_one']} | {test['temporary_map_errno']} | {test['safe_preparation_failure']} |")
