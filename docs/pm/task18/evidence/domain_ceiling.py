"""Compute per-library bounds from a stock ARM snapshot with observed labels."""
import argparse
import base64
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tarfile

PM = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PM/'task14/evidence'))
from ceiling import self_pages, baseline, scan

PAGE_KIB = 4


def identity_key(dev, ino, path):
    major, minor = (int(part,16) for part in dev.split(':'))
    return major, minor, ino, path


def verified_pages(headers, archive, expected, manifest, stock_tree):
    prefixes = {}
    with headers.open() as stream:
        for line in stream:
            if line.startswith('%ELF '):
                _, dev, ino, path = line.strip().split(' ',3)
                device = int(dev,16)
                key = os.major(device),os.minor(device),int(ino),path
                prefixes[key] = base64.b64decode(''.join(baseline.iter_until(stream,'%END_ELF')))
    identity = {}
    for line in (archive/'identities').read_text().splitlines():
        dev,ino,size,path = line.split(' ',3)
        dev = int(dev,16)
        identity[path] = (os.major(dev),os.minor(dev),int(ino),path),int(size)
    stock_hashes = {}
    if manifest.exists():
        for line in manifest.read_text().splitlines():
            if line.startswith('F '):
                digest, path = line[2:].split(maxsplit=1)
                stock_hashes['/'+path] = digest
    current = defaultdict(list)
    for key in expected:
        current[key[3]].append(key)
    result = {}
    rpm_matches = 0
    with tarfile.open(archive/'objects.tar','r|') as tar:
        for entry in tar:
            path = '/'+entry.name.lstrip('/')
            if path not in identity:
                continue
            key, size = identity[path]
            if path not in current:
                continue
            if entry.islnk():
                target = '/'+entry.linkname.lstrip('/')
                if target in identity:
                    other, other_size = identity[target]
                    if key in expected and other in result and other[:3]==key[:3] and other_size==size and prefixes[other]==prefixes[key]:
                        result[key] = result[other]
            elif entry.isfile():
                data = tar.extractfile(entry).read()
                if len(data)!=size:
                    continue
                for live in current[path]:
                    if (live==key or stock_hashes.get(path)==hashlib.sha256(data).hexdigest()) and data.startswith(prefixes[live]):
                        result[live] = self_pages(data)
    if stock_tree is not None:
        # This stock image links /lib to /usr/lib (verified in the Task 15
        # inventory). RPM manifests use /lib, while smaps shows /usr/lib.
        for live in expected.keys()-result.keys():
            path = live[3]
            candidate = path.removeprefix('/usr') if path.startswith('/usr/lib/') else path
            digest = stock_hashes.get(candidate)
            obj = stock_tree/candidate.lstrip('/')
            if digest is None or not obj.is_file() or obj.is_symlink():
                continue
            data = obj.read_bytes()
            if hashlib.sha256(data).hexdigest()==digest and data.startswith(prefixes[live]):
                result[live] = self_pages(data)
                rpm_matches += 1
    return result, rpm_matches


def process_domains(snapshot):
    owners = {}
    with snapshot.open(errors='surrogateescape') as stream:
        for line in stream:
            match = re.fullmatch(r'%BEGIN (\d+) status\n',line)
            if match:
                fields = {}
                for record in stream:
                    if record.startswith('%END '):
                        break
                    name, sep, value = record.partition(':')
                    if sep:
                        fields[name] = value.strip()
                owners[match[1]] = fields
                continue
            match = re.fullmatch(r'After (\d+) (\d+)\n',line)
            if match and match[1] in owners:
                owners[match[1]]['end'] = match[2]
    return {pid:fields for pid,fields in owners.items()
            if fields.get('Start') and fields['Start']==fields.get('end')
            and fields.get('Uid') and fields.get('Label')}


def cap(page_kib, dirty):
    return min(page_kib*(len(dirty)-1),sum(min(page_kib, d) for d in dirty)) if dirty else 0


def run(args):
    raw = args.private
    objects = baseline.read_headers(raw/'stock.headers')
    pages,rpm_matches = verified_pages(raw/'stock.headers',args.archive,objects,raw/'before.sha256',args.stock_tree)
    names = json.loads(args.aliases.read_text())
    names.update({path:f'X{i:04d}' for i,path in enumerate(sorted({k[3] for k in objects}-names.keys()),1)})
    selected = set(json.loads(args.selection.read_text()))
    domains = process_domains(raw/'stock.smaps')
    attempted, read = baseline.split_raw(raw/'stock.smaps',raw/'fresh-maps')
    library = defaultdict(list)
    pss = 0
    counters = Counter()
    for smaps in (raw/'fresh-maps').glob('*.smaps'):
        paths = {}
        nonempty = False
        for vma in scan.read_smaps(smaps):
            nonempty = True
            pss += vma.fields.get('Pss',0)
            if vma.inode:
                key = identity_key(vma.device,vma.inode,vma.path)
                if key in objects:
                    paths[vma.path] = key
        if not nonempty:
            continue
        info = domains.get(smaps.stem)
        domain = qualified = None
        if info:
            uid = tuple(map(int,info['Uid'].split()))
            gid = tuple(map(int,info['Gid'].split())) if info.get('Gid') else ()
            domain = uid[1],info['Label']
            if (len(uid)==len(gid)==4 and len(set(uid))==len(set(gid))==1 and info.get('Secure')=='0'
                and all(info.get(k) is not None and int(info[k],16)==0 for k in ('CapEff','CapInh','CapPrm'))):
                qualified = (*domain,gid[1])
        counters['root' if domain and domain[0]==0 else 'non_root' if domain else 'unknown'] += 1
        if qualified:
            counters['eligible_root' if domain[0]==0 else 'eligible_non_root'] += 1
        stats,_ = scan.account(objects,paths,[smaps])
        for key, row in stats.items():
            library[key].append((domain,qualified,row['RELRO']['Private_Dirty'],row['RELRO']['Pss']))
    result = {}
    totals = Counter()
    for key, members in library.items():
        size = PAGE_KIB*pages[key] if key in pages else None
        groups = defaultdict(list)
        eligible = defaultdict(list)
        for d,q,pd,_ in members:
            if d is not None:
                groups[d].append(pd)
            if q is not None:
                eligible[q].append(pd)
        row = dict(processes=len(members),self_pages=pages.get(key),unknown_domains=sum(d is None for d,*_ in members),
                   relro_dirty_kib=sum(m[2] for m in members),relro_pss_kib=sum(m[3] for m in members))
        for name,grouping in [('label',groups),('qualified',eligible)]:
            for design in (1,2):
                row[f'{name}_design_{design}_kib'] = None if size is None else sum(
                    cap(size,dirty) for domain,dirty in grouping.items() if design==2 or domain[0])
        result[names[key[3]]] = row
        for field,value in row.items():
            if value is not None:
                if field.endswith('_kib'):
                    totals[field] += value
    fields = ('label_design_1_kib','label_design_2_kib','qualified_design_1_kib','qualified_design_2_kib')
    ranked = {k: sorted((a for a,r in result.items() if r[k] is not None),
              key=lambda a:(-result[a][k],a))[:30] for k in fields[:2]}
    args.output.write_text(json.dumps(dict(coverage=dict(attempted=attempted,read=read,**counters),
        system_pss_kib=pss,stock_rpm_elf_matches=rpm_matches,
        objects_unclassified=sum(r['self_pages'] is None for r in result.values()),
        unclassified_dirty_kib=sum(r['relro_dirty_kib'] for r in result.values() if r['self_pages'] is None),
        totals=dict(totals),selected={k:sum(result[a][k] or 0 for a in selected&result.keys()) for k in fields},
        top_30=ranked,libraries=dict(sorted(result.items()))),indent=1)+'\n')


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--stock-tree',type=Path,help='Extracted original RPM, validated by the fresh on-device manifest')
    for key in ('private','archive','aliases','selection','output'):
        p.add_argument(key,type=Path)
    run(p.parse_args())
