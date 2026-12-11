"""Render the sanitized ceiling and system tables."""
import json
from pathlib import Path
from statistics import median
import sys

here=Path(__file__).resolve().parent
prefix='policy_' if sys.argv[1:]==['--policy'] else ''
bound=json.loads((here/(prefix+'ceiling.json')).read_text())
states=json.loads((here/(prefix+'memory.json')).read_text())
m={row['sequence']:row for row in states}
trial=json.loads((here/(prefix+'trial.json')).read_text())

print('| Design | Label-based ceiling, all libraries (KiB) | Selected 30 (KiB) | Eligible-credential subtotal (KiB) | Eligible-credential subtotal, selected 30 (KiB) |')
print('| --- | ---: | ---: | ---: | ---: |')
for design in (1,2):
    label=f'label_design_{design}_kib'
    eligible=f'qualified_design_{design}_kib'
    print(f'| {design} | {bound["totals"].get(label,0):,} | {bound["selected"][label]:,} | '
          f'{bound["totals"].get(eligible,0):,} | {bound["selected"][eligible]:,} |')
print()
print('| Rank | Design 1 | KiB | Design 2 | KiB |')
print('| ---: | --- | ---: | --- | ---: |')
keys=('label_design_1_kib','label_design_2_kib')
for rank,pair in enumerate(zip(*(bound['top_30'][k] for k in keys)),1):
    print(f'| {rank} | '+' | '.join(f'{alias} | {bound["libraries"][alias][k]:,}' for alias,k in zip(pair,keys))+' |')
print()
print('| State | Reads / attempts | System Pss (KiB) | RELRO Private_Dirty (KiB) | RELRO Pss (KiB) | Cache (KiB) | Failed units |')
print('| --- | ---: | ---: | ---: | ---: | ---: | ---: |')
def value(x):return f'{x:,}' if x is not None else '—'
for phase in ('stock','disabled','enabled-1','enabled-2','enabled-3','restored'):
    r=m.get(phase,{})
    fields=r.get('totals',{})
    coverage=f'{r["read"]} / {r["attempted"]}' if r else '—'
    verified=phase=='restored' and trial.get('stock_verified')
    row_label='restored, package and services verified' if verified else phase
    failures=trial.get('final_failed') if verified else r.get('failed')
    print(f'| {row_label} | {coverage} | {value(r.get("system_pss_kib"))} | {value(fields.get("RELRO_Private_Dirty"))} | '
          f'{value(fields.get("RELRO_Pss"))} | {value(r.get("cache_total_kib"))} | {value(failures)} |')
enabled=[r for r in states if r['sequence'].startswith('enabled-')]
if enabled:
    print('\n| Selected library | Image-backed page mappings | Image-mapping processes | Resident shared image KiB |')
    print('| --- | ---: | ---: | ---: |')
    for alias in enabled[0]['selected']:
        values=[' / '.join(str(r['selected'][alias].get(k,0)) for r in enabled)
                for k in ('page_mappings','image_processes','resident_shared_kib')]
        print(f'| {alias} | '+' | '.join(values)+' |')
    print('\n| Sample | Domain | User | Root | Image-backed page mappings | Image-mapping processes | Cache KiB |')
    print('| --- | --- | --- | --- | ---: | ---: | ---: |')
    for r in enabled:
        for key,d in r['domains'].items():
            print(f'| {r["sequence"]} | {key} | {d["uid"]} | {d["root"]} | '
                  f'{d.get("page_mappings",0)} | {d.get("image_processes",0)} | {value(d.get("cache_disk_kib"))} |')
if len(enabled)==3 and 'disabled' in m:
    base=m['disabled']
    print()
    for field in ('RELRO_Private_Dirty','RELRO_Pss','system_pss_kib'):
        def extract(row):
            return (row if field=='system_pss_kib' else row['totals'])[field]
        delta=extract(base)-median(extract(r) for r in enabled)
        total=bound['selected']['label_design_2_kib']
        ratio=f' ({100*delta/total:.1f}% of the selected-set label subtotal)' if total and field=='RELRO_Private_Dirty' else ''
        print(f'- {field} decrease from disabled to median enabled was {delta:,} KiB{ratio}.')
