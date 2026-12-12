"""Reduce stable private snapshots to per-image and anonymous root-group ceilings."""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "task22/evidence"))
from domain_analysis import ceiling, load, start

PRIOR = Path("temp/private/weekend/board")
CURRENT = Path("temp/private/task23/board")
SCENES = ("idle", "playback", "long-idle", "multi-app", "post-playback")


def metadata(path):
    records = {}
    with path.open(errors="replace") as stream:
        for line in stream:
            if line.startswith("%P "):
                pid = line.split()[1]
                record = {"start": start(next(stream, ""))}
            elif line.startswith(("Name:", "Uid:", "CapEff:", "PPid:")):
                key, value = line.split(":", 1)
                record[key] = value.strip()
            elif line.startswith("%L"):
                record["label"] = next(stream, "").replace("\0", "").strip()
            elif line.startswith("%E "):
                end = start(next(stream, ""))
                if end and end == record["start"]:
                    records[pid] = record
    return records


def credentials(record):
    label = record.get("label", "")
    uid = record.get("Uid", "").split()
    cap = record.get("CapEff", "")
    if (
        label
        and not label.startswith(("cat:", "%"))
        and len(uid) == 4
        and re.fullmatch(r"[0-9a-fA-F]+", cap)
    ):
        return int(uid[1]), label, int(cap, 16)


def service_roles(directory):
    known = load(directory / "role-aliases.json")
    source = directory / "service-descriptions.json"
    if not source.exists():
        return known
    groups = defaultdict(set)
    # Classify only descriptions with an unambiguous subsystem. Multiple
    # different descriptions for a short comm can leave its role unresolved.
    vocabulary = {
        "MEDIA": r"audio|sound|video|media|playback|speaker|display|graphics|compositor",
        "NET": r"network|connectivity|wi-fi|wireless|ethernet|bluetooth|dhcp|proxy",
        "DEV": r"device|hardware|peripheral|sensor|input|udev|storage|mount",
        "LOG": r"logg|journal|diagnostic|monitor|crash|trace|report",
        "APP": r"application|launcher|session|package|window|desktop",
        "IPC": r"message bus|d-bus|dbus|interprocess",
        "TIME": r"clock|time sync|timedate",
    }
    for comm, description in load(source):
        matches = [
            k for k, pat in vocabulary.items() if re.search(pat, description, re.I)
        ]
        groups[comm].add(matches[0] if len(matches) == 1 else "unresolved")
    for comm, matches in groups.items():
        if len(matches) == 1 and "unresolved" not in matches:
            known.setdefault(comm, matches.pop())
    return known


def category(pid, record, known):
    if record.get("Name") in known:
        return known[record["Name"]]
    if pid == "2" or record.get("PPid") == "2":
        return "K"
    if pid == "1":
        return "I"
    if record.get("PPid") == "1":
        return "P"
    return "U"


def reduce(phase, directory, pages, group_ids, known):
    meta = metadata(directory / phase)
    creds = {pid: credentials(r) for pid, r in meta.items()}
    dirty = load(directory / (phase + "-attribution.json"))
    categories = defaultdict(Counter)
    root_mappers = Counter()
    for pid, cred in creds.items():
        if cred and cred[0] == 0:
            group = group_ids[cred[1:]]
            categories[group][category(pid, meta[pid], known)] += 1
            if dirty.get(pid):
                root_mappers[group] += 1
    pools = defaultdict(list)
    for pid, images in dirty.items():
        for key, (ro, rw) in images.items():
            pools[key].append((creds.get(pid), ro, rw))
    root_bounds = Counter()
    libraries = {}
    for alias, members in sorted(pools.items()):
        groups = [defaultdict(list) for _ in range(4)]
        for cred, ro, _ in members:
            if cred:
                if cred[0] and cred[2] == 0:
                    groups[0][cred[:2]].append(ro)
                groups[1][cred[:2]].append(ro)
                groups[2][cred].append(ro)
            groups[3][None].append(ro)
        size = 4 * pages[alias]
        bounds = [sum(ceiling(size, v) for v in g.values()) for g in groups]
        assert bounds[0] <= bounds[2] <= bounds[1] <= bounds[3]
        for cred, values in groups[2].items():
            if cred[0] == 0:
                root_bounds[group_ids[cred[1:]]] += ceiling(size, values)
        libraries[alias] = dict(
            mappers=len(members),
            self_pages=pages[alias],
            relro_dirty=sum(x[1] for x in members),
            rw_dirty=sum(x[2] for x in members),
            bounds=bounds,
        )
    root = [
        dict(
            group=g,
            processes=c.total(),
            mappers=root_mappers[g],
            ceiling=root_bounds[g],
            categories=dict(sorted(c.items())),
        )
        for g, c in categories.items()
    ]
    return dict(
        stable=len(meta),
        credentials=sum(c is not None for c in creds.values()),
        totals=[sum(v["bounds"][i] for v in libraries.values()) for i in range(4)],
        root_groups=sorted(root, key=lambda v: (-v["ceiling"], v["group"])),
        images=libraries,
    )


def main():
    baseline = load(HERE.parents[1] / "task22/evidence/domains.json")
    known = service_roles(CURRENT)
    scenes = [
        (s, PRIOR if i < 2 else CURRENT)
        for i, s in enumerate(SCENES)
        if i < 2 or (CURRENT / (s + "-attribution.json")).exists()
    ]
    keys = set()
    for state, directory in scenes:
        for record in metadata(directory / state).values():
            c = credentials(record)
            if c and c[0] == 0:
                keys.add(c[1:])
    ids = {key: f"G{i:02d}" for i, key in enumerate(sorted(keys), 1)}
    results = {}
    for state, directory in scenes:
        pages = (
            {k: v["self_pages"] for k, v in baseline[state]["rows"].items()}
            if state in baseline
            else load(CURRENT / "pages.json")
        )
        results[state] = reduce(state, directory, pages, ids, known)
        if state in baseline:
            v = results[state]["totals"]
            assert [v[0], v[1], v[3]] == baseline[state]["total_kib"][:3]
    (HERE / "domains.json").write_text(
        json.dumps(results, separators=(",", ":")) + "\n"
    )


if __name__ == "__main__":
    main()
