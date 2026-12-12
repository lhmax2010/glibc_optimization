"""Match captured paths to local ELF bytes and account private dirty VMAs."""

import hashlib
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "task22/evidence"))
from domain_analysis import inspect, load, observations, scan, write_pages

PRIVATE = Path("temp/private/task23/board")
PRIOR = Path("temp/private/weekend/board")


def observed_paths(phase):
    pairs = {}
    for line in (
        (PRIVATE / ("hashes-" + phase)).read_text(errors="replace").splitlines()
    ):
        match = re.match(r"^([0-9a-f]{64})\s+(/.*)$", line)
        if match:
            path, digest = match[2], match[1]
            if path in pairs and pairs[path] != digest:
                raise ValueError("unstable file identity")
            pairs[path] = digest
    return pairs


def archive(wanted):
    sources = load(PRIOR / "verified-inputs.json")
    aliases = load("temp/task4/joined.private.json")["alias"]
    inputs = load("temp/private/task10/summary.json")
    for receipt in Path("temp/task3c").glob("*transfer_summary.private.json"):
        for path, digest in load(receipt)["verified"].items():
            alias = aliases.get(path)
            if alias not in inputs:
                continue
            if alias in sources and sources[alias]["digest"] == digest:
                continue
            key = "H" + alias if alias in sources else alias
            sources[key] = dict(
                path=inputs[alias]["path"], image_path=path, digest=digest
            )
    aliases_by_digest = defaultdict(list)
    objects = {}
    pages = {}
    supplemental = PRIVATE / "supplement-files.json"
    for i, (digest, path) in enumerate(
        sorted(load(supplemental).items()) if supplemental.exists() else [], 1
    ):
        sources[f"T23L{i:03d}"] = dict(
            path=str(PRIVATE / "elf" / digest), image_path=path, digest=digest
        )
    for alias, r in sources.items():
        path = Path(r["path"])
        if r["digest"] not in wanted:
            continue
        with path.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != r["digest"]:
                raise ValueError("archived bytes differ from the TV file")
        image = inspect(path)
        headers = scan.program_headers(
            subprocess.check_output(["readelf", "-Wl", path], text=True)
        )
        headers = list(headers)
        segment = next((v for v in headers if v.kind == "GNU_RELRO"), None)
        region = (
            (scan.floor(segment.start), scan.floor(segment.end)) if segment else None
        )
        objects[alias] = ({}, [v for v in headers if v.kind == "LOAD"], region)
        pages[alias] = sum(
            image["begin"] // 4096 <= page < image["end"] // 4096
            and all(kind == 23 and symbol == 0 for _, kind, symbol in writes)
            for page, writes in write_pages(image).items()
        )
        aliases_by_digest[r["digest"]].append((alias, r["image_path"]))
    return objects, pages, aliases_by_digest


def account(phase, identities, index):
    objects, _, aliases_by_digest = index
    links = load("temp/task2/tv/path_aliases_elf.json") | load(
        "temp/task3c/verified_aliases.private.json"
    )
    paths = {}
    for path, digest in identities.items():
        candidates = aliases_by_digest[digest]
        exact = [k for k, p in candidates if p == links.get(path, path)]
        if len(exact) == 1:
            paths[path] = exact[0]
        elif len(candidates) == 1:
            paths[path] = candidates[0][0]
    meta, first, last, attempted = observations(PRIVATE, phase)
    # A mount-visible alias can name the same kernel file object as a
    # hash-matched path. Require one consistent identity for the source
    # pathname and one accounting alias across all identities of the peer.
    identities_by_path = defaultdict(set)
    for pid, record in meta.items():
        if not record["readable"]:
            continue
        for vma in scan.read_smaps(PRIVATE / (phase + "-maps") / (pid + ".smaps")):
            if vma.inode and vma.path.startswith("/"):
                identities_by_path[vma.path].add((vma.device, vma.inode))
    object_alias = defaultdict(set)
    for path in list(paths):
        seen = identities_by_path.get(path, set())
        if len(seen) > 1:
            del paths[path]
        elif seen:
            object_alias[next(iter(seen))].add(paths[path])
    resolved_peers = 0
    for path, keys in identities_by_path.items():
        if path in paths or not all(len(object_alias[key]) == 1 for key in keys):
            continue
        candidates = set.union(*(object_alias[key] for key in keys))
        if len(candidates) == 1:
            paths[path] = candidates.pop()
            resolved_peers += 1
    totals = {}
    coverage = Counter()
    file_mappers = defaultdict(set)
    unmatched_dirty = Counter()
    verified_objects = set()
    observed = set()
    for pid, r in meta.items():
        if not r["readable"]:
            continue
        file = PRIVATE / (phase + "-maps") / (pid + ".smaps")
        stats, counts = scan.account(objects, paths, [file])
        coverage.update(counts)
        totals[pid] = {
            k: [v[b]["Private_Dirty"] for b in ("RELRO", "RW")]
            for k, v in stats.items()
        }
        for m in scan.read_smaps(file):
            key = (m.device, m.inode)
            if m.inode:
                file_mappers[key].add(pid)
                if m.path in paths:
                    verified_objects.add(key)
            if m.inode and re.search(r"\.so(?:\.|$)", Path(m.path).name):
                observed.add(m.path)
                if m.path not in paths and m.perms == "r--p":
                    unmatched_dirty[key] += m.fields.get("Private_Dirty", 0)
    (PRIVATE / (phase + "-attribution.json")).write_text(json.dumps(totals))
    return dict(
        attempted=attempted,
        stable=len(meta),
        sweep_seconds=round(last - first, 2),
        uptime_seconds=first,
        observed_library_paths=len(observed),
        matched_library_paths=len(observed & paths.keys()),
        paths_identified_by_device_inode=resolved_peers,
        unmatched_readonly_dirty_kib=sum(unmatched_dirty.values()),
        unmatched_dirty_in_multimapper_objects_kib=sum(
            v for k, v in unmatched_dirty.items() if len(file_mappers[k]) > 1
        ),
        unmatched_objects_also_verified=len(verified_objects & unmatched_dirty.keys()),
        scanner=dict(coverage),
    )


def main():
    phases = [
        s
        for s in ("long-idle", "multi-app", "post-playback")
        if (PRIVATE / s).exists() and (PRIVATE / ("hashes-" + s)).exists()
    ]
    identities = {s: observed_paths(s) for s in phases}
    index = archive({d for paths in identities.values() for d in paths.values()})
    (PRIVATE / "pages.json").write_text(json.dumps(index[1]))
    coverage = {s: account(s, paths, index) for s, paths in identities.items()}
    (HERE / "coverage.json").write_text(json.dumps(coverage, indent=2) + "\n")


if __name__ == "__main__":
    main()
