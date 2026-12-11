"""Reproduce historical UID-only bounds from Task 13 and check against Task 14."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
PM = HERE.parents[1]
sys.path.insert(0, str(PM / 'task13/evidence'))
from baseline import read_headers, scan


def credentials(snapshot):
    owners = {}
    with snapshot.open() as stream:
        for line in stream:
            match = re.fullmatch(r'%BEGIN (\d+) status\n', line)
            if match:
                uid = None
                for field in stream:
                    if field.startswith('Uid:'):
                        uid = tuple(map(int, field.split()[1:]))
                    if field.startswith('%END '):
                        if field.strip() == f'%END {match[1]} status 0' and uid:
                            assert len(uid) == 4
                            owners[match[1]] = uid
                        break
    return owners


def cap(page_kib, dirty):
    return min(page_kib * (len(dirty) - 1), sum(min(page_kib, d) for d in dirty)) if dirty else 0


def compute(raw, selected, out):
    historic = json.loads((PM / 'task14/evidence/ceiling.json').read_text())
    names = json.loads((raw / 'aliases.json').read_text())
    objects = read_headers(raw / 'headers')
    selected = set(json.loads(selected.read_text()))
    assert len(selected) == 30
    results = []
    for previous in historic:
        seq = previous['sequence']
        uids = credentials(raw / f'snapshot-{seq}')
        budgets = defaultdict(lambda: defaultdict(list))
        for file in (raw / f'maps-{seq}').glob('*.smaps'):
            paths = {}
            for vma in scan.read_smaps(file):
                if vma.path not in names:
                    continue
                major, minor = (int(v, 16) for v in vma.device.split(':'))
                key = major, minor, vma.inode, vma.path
                if key in objects:
                    paths[vma.path] = key
            rows, _ = scan.account(objects, paths, [file])
            for key, stats in rows.items():
                budgets[names[key[3]]][uids[file.stem][:3]].append(stats['RELRO']['Private_Dirty'])
        assert budgets.keys() == previous['libraries'].keys()
        libraries = {}
        for name, groups in sorted(budgets.items()):
            reference = previous['libraries'][name]
            kib = 4 * reference['self_pages']
            dirty = [d for group in groups.values() for d in group]
            assert len(dirty) == reference['processes']
            assert Counter(dirty) == {int(k): v for k,v in reference['dirty_kib_histogram'].items()}
            # The historical capture includes UIDs but omits GIDs, labels and capability sets.
            # Pooling groups with the same UID can only increase these ceilings.
            users = root = 0
            for ids, members in groups.items():
                if len(set(ids)) != 1:
                    continue
                if ids[0] == 0:
                    root += cap(kib, members)
                else:
                    users += cap(kib, members)
            global_kib = cap(kib, dirty)
            assert global_kib == reference['capped_ceiling_kib']
            assert 0 <= users <= users + root <= global_kib
            libraries[name] = [users, users + root, global_kib]
        def total(keys):
            return [sum(libraries[name][i] for name in keys) for i in range(3)]
        results.append(dict(capture=seq,uid_status_records=len(uids),libraries_kib=libraries,
                            all_kib=total(libraries),selected_kib=total(selected & libraries.keys())))
    out.write_text(json.dumps(results, indent=1) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('raw', 'selection', 'output'):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    compute(args.raw, args.selection, args.output)
