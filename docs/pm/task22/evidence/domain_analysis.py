"""Join two stable process observations to SHA-matched archived ARM ELFs."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "tools/relro_scan"))
import scan

sys.path.insert(0, str(HERE.parents[1] / "task10/evidence"))
from inventory import inspect, write_pages

load = lambda p: json.loads(Path(p).read_text())


def start(stat):
    if not re.match(r"^\d+ \(", stat):
        return None
    fields = stat.rsplit(")", 1)[-1].split()
    return fields[19] if len(fields) > 19 else None


def observations(directory, phase):
    maps = directory / (phase + "-maps")
    maps.mkdir(exist_ok=True)
    with (directory / phase).open(errors="replace") as f:
        first = float(f.readline().split()[0])
        pid = None
        out = None
        records = {}
        attempted = 0
        for line in f:
            if line.startswith("%P "):
                if out:
                    out.close()
                    out = None
                pid = line.split()[1]
                record = {}
                attempted += 1
                record["start"] = start(next(f, ""))
            elif line.startswith("%L"):
                record["Label"] = next(f, "").replace("\0", "").strip()
            elif line.startswith("%M"):
                out = (maps / (pid + ".smaps")).open("w")
            elif line.startswith("%E "):
                out.close()
                out = None
                end = start(next(f, ""))
                if end and end == record["start"]:
                    record["readable"] = line.split()[1] == "0"
                    records[pid] = record
            elif out:
                if not line.startswith(("grep:", "cat:")):
                    out.write(line)
            elif pid and re.match(r"^(Name|PPid|Uid|CapEff):", line):
                key, val = line.split(":", 1)
                record[key] = val.strip()
            elif re.match(r"^\d+\.\d+ \d+\.\d+", line):
                last = float(line.split()[0])
        if out:
            out.close()
    return records, first, last, attempted


def elf_index(directory):
    identities = {}
    for line in [
        line
        for phase in ("idle", "playback")
        for line in (directory / ("hashes-" + phase))
        .read_text(errors="replace")
        .splitlines()
    ]:
        if m := re.match(r"^([0-9a-f]{64})\s+(/.*)$", line):
            if m[2] in identities and identities[m[2]] != m[1]:
                raise ValueError("mapped file changed between sweeps")
            identities[m[2]] = m[1]
    summary = load("temp/private/task10/summary.json")
    links = load("temp/task2/tv/path_aliases_elf.json") | load(
        "temp/task3c/verified_aliases.private.json"
    )
    wanted = set(identities.values())
    by_hash = defaultdict(list)
    objects = {}
    pages = {}
    aliases = {}
    verified_inputs = {}
    inputs = []
    for alias, row in summary.items():
        p = Path(row["path"])
        actual = (
            "/" + str(p.relative_to("temp/task3c/mirror"))
            if "mirror" in p.parts
            else "/usr/lib/" + p.name
        )
        inputs.append((alias, actual, p, None))
    inventory = load("temp/task4/joined.private.json")["alias"]
    observed = load(directory / "supplement-files.json")
    for i, (digest, actual) in enumerate(
        sorted(observed.items(), key=lambda entry: entry[1]), 1
    ):
        p = directory / "elf" / digest
        if p.is_file():
            inputs.append(
                (
                    inventory.get(links.get(actual, actual), f"N{i:04}"),
                    actual,
                    p,
                    digest,
                )
            )
    for alias, actual, p, expected in inputs:
        with p.open("rb") as stream:
            if stream.read(4) != b"\x7fELF":
                continue
            stream.seek(0)
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest not in wanted or expected and digest != expected:
            continue
        if alias in objects:
            # Distinct inodes with identical names can remain mapped across an update.
            # Keep a separate accounting identity whenever the bytes differ.
            if (alias, actual) in by_hash[digest]:
                continue
            alias = "V" + str(len(objects) + 1)
        by_hash[digest].append((alias, actual))
        verified_inputs[alias] = dict(path=str(p), image_path=actual, digest=digest)
        headers = list(
            scan.program_headers(
                subprocess.check_output(["readelf", "-Wl", p], text=True)
            )
        )
        rr = next((s for s in headers if s.kind == "GNU_RELRO"), None)
        region = (scan.floor(rr.start), scan.floor(rr.end)) if rr else None
        objects[alias] = ({}, [s for s in headers if s.kind == "LOAD"], region)
        image = inspect(p)
        pages[alias] = sum(
            image["begin"] // 4096 <= pg < image["end"] // 4096
            and all(t == 23 and i == 0 for a, t, i in writes)
            for pg, writes in write_pages(image).items()
        )
    for path, digest in identities.items():
        choices = by_hash[digest]
        direct = [k for k, p in choices if p == links.get(path, path)]
        if len(direct) == 1:
            aliases[path] = direct[0]
        elif len(choices) == 1:
            aliases[path] = choices[0][0]
    (directory / "verified-inputs.json").write_text(json.dumps(verified_inputs))
    return objects, pages, aliases, len(identities)


def ceiling(page, dirty):
    return min(page * max(0, len(dirty) - 1), sum(min(page, d) for d in dirty))


def class_name(exe, args, roles):
    base = Path(exe).name.lower()
    arg0 = Path(args[0]).name.lower() if args else ""
    for identifier in (base, arg0):
        if identifier in roles:
            return roles[identifier]
    for key in ("hardware", "common"):
        marker = (
            r"(^|[-_])"
            + ("(?:hw|hardware)" if key == "hardware" else "common")
            + r"[-_]loader($|[-_])"
        )
        if any(re.search(marker, v) for v in (base, arg0)):
            return key
        if "--loader-type=" + key in args:
            return key
    return (
        "direct application executable; preload type unobserved"
        if base == arg0
        else "executable and argv differ; type unresolved"
    )


def phase_data(directory, phase, index):
    objects, pages, paths, hashed = index
    meta, first, last, tried = observations(directory, phase)
    ledger = defaultdict(list)
    pd = {}
    domains = {}
    labels = Counter()
    flags = Counter()
    coverage = Counter()
    library_paths = set()
    unverified = defaultdict(Counter)
    for pid, r in meta.items():
        if (
            r.get("Uid")
            and r.get("Label")
            and not r["Label"].startswith(("cat:", "%"))
            and re.fullmatch("[a-fA-F0-9]+", r.get("CapEff", ""))
        ):
            uid = int(r["Uid"].split()[1])
            cap = int(r["CapEff"], 16)
            domains[pid] = (uid, r["Label"], cap)
            labels[r["Label"]] += 1
            flags[bool(cap)] += 1
        if not r["readable"]:
            continue
        file = directory / (phase + "-maps") / (pid + ".smaps")
        for mapping in scan.read_smaps(file):
            if mapping.inode and re.search(r"\.so(?:\.|$)", Path(mapping.path).name):
                library_paths.add(mapping.path)
                if mapping.path not in paths:
                    unverified[mapping.path][pid] += (
                        mapping.fields.get("Private_Dirty", 0)
                        if mapping.perms == "r--p"
                        else 0
                    )
        stats, counts = scan.account(objects, paths, [file])
        coverage.update(counts)
        pd[pid] = {
            k: [v[x]["Private_Dirty"] for x in ("RELRO", "RW")]
            for k, v in stats.items()
        }
        for k, (ro, rw) in pd[pid].items():
            ledger[k].append((pid, ro, rw))
    rows = {}
    covered = [set() for _ in range(4)]
    eligible = [set() for _ in range(4)]
    for k, entries in ledger.items():
        groups = [defaultdict(list) for _ in range(4)]
        for pid, ro, rw in entries:
            d = domains.get(pid)
            if d and d[0] != 0 and not d[2]:
                groups[0][d[:2]].append((pid, ro))
            if d:
                groups[1][d[:2]].append((pid, ro))
            groups[2][0].append((pid, ro))
            if d and d[2] == 0:
                groups[3][d[:2]].append((pid, ro))
        limits = []
        for i, pools in enumerate(groups):
            bound = 0
            for members in pools.values():
                eligible[i].update(pid for pid, _ in members)
                val = ceiling(4 * pages[k], [v for _, v in members])
                bound += val
                if val:
                    covered[i].update(pid for pid, v in members if v)
            limits.append(bound)
        assert limits[:3] == sorted(limits[:3]) and limits[0] <= limits[3] <= limits[1]
        rows[k] = dict(
            mappers=len(entries),
            self_pages=pages[k],
            dirty_kib=[sum(x[i] for x in entries) for i in (1, 2)],
            ceilings_kib=limits,
        )
    # Per-process mappings are kept private. Only anonymized per-library sums leave the workspace.
    (directory / (phase + "-attribution.json")).write_text(json.dumps(pd))
    result = dict(
        attempted=tried,
        stable=len(meta),
        duration_s=round(last - first, 2),
        labels=len(labels),
        credential_records=len(domains),
        singleton_labels=sum(n == 1 for n in labels.values()),
        with_effective_capabilities=flags[True],
        without_effective_capabilities=flags[False],
        distinct_effective_masks=len({d[2] for d in domains.values()}),
        label_population_bands=dict(
            Counter(
                "1" if n == 1 else "2-5" if n <= 5 else "6-20" if n <= 20 else "21+"
                for n in labels.values()
            )
        ),
        capability_count_histogram=dict(
            sorted(Counter(d[2].bit_count() for d in domains.values()).items())
        ),
        readable_nonempty=coverage["readable_nonempty_smaps"],
        library_paths=len(library_paths),
        unverified_library_paths=len(library_paths - paths.keys()),
        hash_verified_paths=len(paths),
        hashed_paths=hashed,
        covered_mappers=list(map(len, covered)),
        eligible_mappers=list(map(len, eligible)),
        scanner_coverage=dict(coverage),
        rows=rows,
    )
    result["total_kib"] = [
        sum(v["ceilings_kib"][i] for v in rows.values()) for i in range(4)
    ]
    extra = [0, 0, 0, 0]
    for members in unverified.values():
        pools = [defaultdict(list) for _ in range(4)]
        for pid, dirty in members.items():
            d = domains.get(pid)
            if d and not d[0] and not d[2]:
                pools[0][d[:2]].append(dirty)
            if d:
                pools[1][d[:2]].append(dirty)
            pools[2][0].append(dirty)
            if d and not d[2]:
                pools[3][d[:2]].append(dirty)
        for i, g in enumerate(pools):
            extra[i] += sum(sum(x) for x in g.values() if len(x) > 1)
    result["unclassified_dirty_allowance_kib"] = extra
    result["ceiling_with_unclassified_allowance_kib"] = [
        a + b for a, b in zip(result["total_kib"], extra)
    ]
    roles = load(directory / "loader-roles.json")
    child = load(directory / (phase + "-children.json"))
    types = Counter()
    coh = defaultdict(list)
    classified = []
    for pid, record in child.items():
        lines = record.splitlines()
        kind = "unstable or unavailable"
        if (
            pid in meta
            and "%ARGS" in lines
            and "%END" in lines
            and len(lines) > 3
            and start(lines[0]) == meta[pid]["start"] == start(lines[-2])
        ):
            exe = lines[1]
            args = (
                bytes.fromhex(
                    " ".join(lines[lines.index("%ARGS") + 1 : lines.index("%END")])
                )
                .decode(errors="replace")
                .split("\0")
            )
            maps = scan.read_smaps(directory / (phase + "-maps") / (pid + ".smaps"))
            if any(m.path == exe and "x" in m.perms for m in maps):
                kind = class_name(exe, args, roles)
        types[kind] += 1
        coh[kind].append(pid)
        classified.append(dict(ordinal=len(classified) + 1, kind=kind))
    closure = load("temp/private/task7/a.json")
    prior = load("temp/task4/joined.private.json")["alias"]

    def model(pids, scope):
        value = [0, 0]
        for k in {prior[p] for p in closure[scope] if p in prior}:
            for i in range(2):
                nums = [sum(pd.get(p, {}).get(k, [0, 0])[: i + 1]) for p in pids]
                value[i] += sum(nums) - max(nums, default=0)
        return value

    bounds = [model(coh[k], sc) for k, sc in [("common", "common"), ("hardware", "hw")]]
    unknown = coh["direct application executable; preload type unobserved"]
    parent_rss = [
        sum(
            m.fields.get("Rss", 0)
            for m in scan.read_smaps(directory / (phase + "-maps") / (p + ".smaps"))
        )
        for p in coh["managed"]
    ]
    hydro = dict(
        managed_parent_rss_kib=parent_rss,
        children=classified,
        types=dict(types),
        confirmed_kib=list(map(sum, zip(*bounds))),
        unknown_common_kib=model(unknown, "common"),
        unknown_hardware_kib=model(unknown, "hw"),
    )
    return result, hydro, first


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("directory", type=Path)
    args = p.parse_args()
    index = elf_index(args.directory)
    data = {}
    hyd = {}
    receipt = load(args.directory / "receipt.json")
    for phase in ("idle", "playback"):
        data[phase], hyd[phase], first = phase_data(args.directory, phase, index)
        if phase == "playback":
            data[phase]["seconds_after_streamon"] = round(
                first - receipt["streamon"], 3
            )
    for name, values in [("domains", data), ("loader_types", hyd)]:
        (HERE / (name + ".json")).write_text(json.dumps(values, indent=1) + "\n")
