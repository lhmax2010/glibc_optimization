"""Render the system memory table and alias-level shared mapping counts."""
from pathlib import Path
import json
import re
import sys

def parsed_boot(text):
    match=re.search(r' = ([^\n]+)',text)
    if not match:return None
    units={'min':60,'s':1,'ms':.001,'us':.000001}
    tokens=re.findall(r'(\d+(?:\.\d+)?)\s*(min|ms|us|s)\b',match[1])
    return round(sum(float(v)*units[k] for v,k in tokens),3) if tokens else None

def render(memory,receipt,selections):
    meta={s['label']:s for s in receipt['states']}
    table=['| State | Processes with executable | System Pss (KiB) | RELRO Private_Dirty (KiB) | RELRO Pss (KiB) | Image-backed page mappings | Cache (KiB) | Failed units | Boot (s) |',
           '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
    for r in memory:
        if r['sequence']=='restored' and not any(k.startswith('enabled-') for k in meta):
            fail=receipt.get('failed_count_observed','unavailable')
            table.append(f'| Enabled boot, stopped at service check | — | — | — | — | — | — | {fail} | — |')
        s=meta[r['sequence']]
        totals=r['totals']
        boot=s.get('boot_seconds')
        table.append('| '+' | '.join(map(str,[r['sequence'],s['processes'],r['system_pss_kib'],totals['RELRO_Private_Dirty'],
                    totals['RELRO_Pss'],totals.get('image_mapped_pages',0),s['cache_kib'],s['failed'],boot if boot is not None else 'unavailable']))+' |')
    group=[r for r in memory if r['sequence'].startswith('enabled-')]
    if not group:
        table+=['','The enabled boot stopped before smaps and image-directory sampling. Per-library mapped and resident shared-page counts are unavailable for all 30 selected aliases.']
        return '\n'.join(table)+'\n'
    table+=['','| Selected alias | Image-backed page mappings (three enabled captures) | Shared resident image KiB (three captures) |',
            '| --- | --- | --- |']
    for alias in selections:
        values=lambda key:' / '.join(str(r['libraries'].get(alias,{}).get(key,0)) for r in group)
        table.append(f'| {alias} | {values("image_mapped_pages")} | {values("image_shared_resident_kib")} |')
    return '\n'.join(table)+'\n'

if __name__=='__main__':
    raw,selection,memory,out=map(Path,sys.argv[1:])
    receipt=json.loads(raw.read_text())
    rollback=raw.parent.parent/'restored-enabled.json'
    if rollback.exists():
        verified=json.loads(rollback.read_text())
        receipt['stock_verified']=all(verified[k] for k in ('stock_package','all_sha256','absent_set_verified'))
        receipt['cleanup']=verified['guard_removed']
        receipt['stock_verification']=verified
    extra=raw.with_name('restored-observation.json')
    if extra.exists() and not any(s['label']=='restored' for s in receipt['states']):
        receipt['states'].append(json.loads(extra.read_text()))
    for row in receipt['states']:
        row['boot_seconds']=parsed_boot(row.pop('boot_time'))
    out.joinpath('trial.json').write_text(json.dumps(receipt,indent=2)+'\n')
    out.joinpath('system-tables.md').write_text(render(json.loads(memory.read_text()),receipt,json.loads(selection.read_text())))
