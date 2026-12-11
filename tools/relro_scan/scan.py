#!/usr/bin/env python3
"""Inspect ARM ELF layout and optionally join a private, single-pass smaps capture."""
import argparse
from bisect import bisect_left
from collections import Counter, defaultdict
from dataclasses import dataclass
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys

PAGE = 4096
SECTION = re.compile(
    r"^\s*\[\s*(\d+)\]\s+(\S+)\s+(\S+)\s+([\da-fA-F]+)\s+"
    r"([\da-fA-F]+)\s+([\da-fA-F]+)\s+[\da-fA-F]+\s+(\S+)"
)
SYMBOL = re.compile(r"^\s*\d+:\s+([\da-fA-F]+)\s+(\d+|0[xX][\da-fA-F]+)\s+(\S+)\s+(\S+)\s+\S+\s+(\S+)\s+(\S+)")
MAPPING = re.compile(
    r"^([\da-f]+)-([\da-f]+) (\S+) ([\da-f]+) (\S+) (\d+)\s*(.*)$"
)
FIELD = re.compile(r"^(Size|Rss|Pss|Shared_Clean|Shared_Dirty|Private_Dirty|Anonymous|Swap|SwapPss):\s+(\d+) kB$")


def floor(address):
    return address // PAGE * PAGE


def ceil(address):
    return floor(address + PAGE - 1)


def page_shape(start, size):
    end = start + size
    pages = (ceil(end) - floor(start)) // PAGE if size else 0
    return {
        "start": start,
        "size_B": size,
        "pages": pages,
        "bytes_over_boundary": end % PAGE if size else 0,
        "bytes_to_drop_page": end - max(start, ceil(end) - PAGE) if size else None,
    }


@dataclass(frozen=True)
class Segment:
    kind: str
    offset: int
    start: int
    filesz: int
    memsz: int
    flags: str

    @property
    def end(self):
        return self.start + self.memsz


def program_headers(output):
    for line in output.splitlines():
        cells = line.split()
        if cells and cells[0] in {"LOAD", "GNU_RELRO"} and len(cells) >= 8:
            off, start, _, filesz, memsz = (int(x, 16) for x in cells[1:6])
            yield Segment(cells[0], off, start, filesz, memsz, "".join(cells[6:-1]))


def relocation_types(output, allocated_sections):
    counts = Counter()
    kind = None
    for line in output.splitlines():
        if line.startswith("Relocation section "):
            name = line.split("'")[1]
            kind = None
            if name in allocated_sections:
                kind = "relr" if name.startswith(".relr") else "rel"
            continue
        cells = line.split()
        if not kind or not cells or not re.fullmatch(r"[\da-fA-F]{8,16}", cells[0]):
            continue
        if kind == "relr":
            counts[int(cells[0], 16), "R_ARM_RELATIVE"] += 1
        elif len(cells) >= 3 and cells[2].startswith("R_ARM_"):
            counts[int(cells[0], 16), cells[2]] += 1
    return counts


def relocation_counts(output, allocated_sections):
    counts = Counter()
    for (address, _), count in relocation_types(output, allocated_sections).items():
        counts[address] += count
    return counts


def clipped_sections(sections, start, end):
    for index, name, kind, address, offset, size, flags in sections:
        left, right = max(start, address), min(end, address + size)
        if "A" in flags and left < right:
            yield index, name, kind, left, offset + left - address, right - left, flags


def relro_payload(sections, segment):
    clipped = list(clipped_sections(sections, segment.start, segment.end))
    sizes = {index: size for index, _, _, _, _, size, _ in sections}
    payload = Counter()
    for _, name, _, _, _, size, _ in clipped:
        payload[name] += size
    last = floor(segment.end)
    straddled = any(size != sizes[index] for index, _, _, _, _, size, _ in clipped)
    end = max((start + size for _, _, _, start, _, size, _ in clipped), default=None)
    effort = None
    if not straddled and end is not None and last > floor(segment.start):
        effort = max(0, end - (last - PAGE))
    return dict(payload), end, effort


def section_composition(sections, symbols, relocations, *, data_rel_ro_only=True, other_objects=False):
    totals = Counter({"vtable": 0, "typeinfo": 0, "other_pointer_tables": 0, "unattributed": 0})
    if other_objects:
        totals["other_symbol_data"] = 0
    aligned_relocations = sorted(address for address in relocations if address % 4 == 0)
    for index, name, _, start, _, size, _ in sections:
        if not size or (data_rel_ro_only and not (name == ".data.rel.ro" or name.startswith(".data.rel.ro."))):
            continue
        end = start + size
        ranges = []
        for address, extent, kind, _, section, symbol in symbols:
            if section != index or not extent or address >= end or address + extent <= start:
                continue
            symbol_end = min(address + extent, end)
            if symbol.startswith("_ZTV"):
                category = "vtable"
            elif symbol.startswith("_ZTI"):
                category = "typeinfo"
            else:
                if kind != "OBJECT":
                    continue
                after = bisect_left(aligned_relocations, max(address, start))
                if after < len(aligned_relocations) and aligned_relocations[after] < symbol_end:
                    category = "other_pointer_tables"
                elif other_objects:
                    category = "other_symbol_data"
                else:
                    continue
            ranges.append((max(start, address), symbol_end, category))
        # Partition alias/overlap intervals once, preferring explicit ABI names.
        edges = sorted({start, end} | {point for left, right, _ in ranges for point in (left, right)})
        events = defaultdict(Counter)
        for left, right, category in ranges:
            events[left][category] += 1
            events[right][category] -= 1
        active = Counter()
        for left, right in zip(edges, edges[1:]):
            active.update(events[left])
            category = next((k for k in ("vtable", "typeinfo", "other_pointer_tables", "other_symbol_data")
                             if active[k] > 0),
                            "unattributed")
            totals[category] += right - left
    return dict(totals)


def read_elf(path, tool):
    with path.open("rb") as stream:
        header = stream.read(20)
    if len(header) < 20 or header[:5] != b"\x7fELF\x01" or header[5] not in (1, 2):
        return None
    byteorder = "little" if header[5] == 1 else "big"
    if int.from_bytes(header[18:20], byteorder) != 40 or int.from_bytes(header[16:18], byteorder) != 3:
        return None
    result = subprocess.run([tool, "-W", "-l", "-S", "-s", "-r", "-d", "-p", ".comment", str(path)],
                            text=True, encoding="utf-8", errors="replace", capture_output=True,
                            env={**os.environ, "LC_ALL": "C"}, check=True)
    output = result.stdout
    headers = list(program_headers(output))
    loads = [segment for segment in headers if segment.kind == "LOAD"]
    if not loads:
        raise ValueError("ET_DYN has no parseable PT_LOAD")
    relro = next((segment for segment in headers if segment.kind == "GNU_RELRO"), None)
    rw = [segment for segment in loads if "W" in segment.flags]
    sections = []
    symbols = set()
    imports = set()
    unique = set()
    comment_tags = []
    in_comment = False
    for line in output.splitlines():
        if line.strip() == "String dump of section '.comment':":
            in_comment = True
            continue
        if in_comment:
            comment = re.match(r"^\s*\[\s*[\da-fA-F]+\]\s+(.+)$", line)
            if comment:
                comment_tags.append(comment[1])
                continue
            if line.strip() or comment_tags:
                in_comment = False
        section = SECTION.match(line)
        if section and section[1] != "0":
            index, name, kind, addr, offset, size, flags = section.groups()
            sections.append((index, name, kind, int(addr, 16), int(offset, 16), int(size, 16), flags))
        entry = SYMBOL.match(line)
        if not entry:
            continue
        addr, size, kind, bind, index, name = entry.groups()
        address = int(addr, 16)
        bare = name.split("@", 1)[0]
        if bind in {"UNIQUE", "GNU_UNIQUE"} and index != "UND":
            unique.add((address, bare))
        if index == "UND" and bare in {"malloc_trim", "mallopt", "malloc_info"}:
            imports.add(bare)
        symbols.add((address, int(size, 16 if size.lower().startswith("0x") else 10),
                     kind, bind, index, bare))
    by_type = relocation_types(output, {name for _, name, _, _, _, _, flags in sections if "A" in flags})
    relocations = Counter()
    for (address, _), count in by_type.items():
        relocations[address] += count
    per_page = Counter()
    for address, count in relocations.items():
        per_page[hex(floor(address))] += count

    relro_shape = None
    protected = None
    composition = {}
    relro_types = Counter()
    if relro:
        end = floor(relro.end)
        start = floor(relro.start)
        protected = (start, end)
        payload, content_end, effort = relro_payload(sections, relro)
        clipped = list(clipped_sections(sections, relro.start, relro.end))
        data_sections = [s for s in clipped if s[1] == ".data.rel.ro" or s[1].startswith(".data.rel.ro.")]
        other_sections = [s for s in clipped if s not in data_sections]
        for name, group in (("data_rel_ro", data_sections), ("other", other_sections)):
            composition[name] = section_composition(
                group, symbols, relocations, data_rel_ro_only=False, other_objects=True)
        for (address, kind), count in by_type.items():
            if relro.start <= address < relro.end:
                relro_types[kind] += count
        relro_shape = page_shape(relro.start, relro.memsz)
        relro_shape.update(
            file_size_B=relro.filesz,
            runtime_pages=(end - start) // PAGE,
            section_end=content_end,
            section_payload_B=sum(payload.values()),
            section_sizes_B=payload,
            section_bytes_to_drop_protected_page=effort,
        )
    prelink = {name for _, name, *_ in sections if name in {".gnu.prelink_undo", ".gnu.conflict"}}
    prelink.update(re.findall(r"\((GNU_PRELINKED|GNU_CONFLICT|GNU_LIBLIST)\)", output))
    detail = {
        "relro": relro_shape,
        "rw": [page_shape(segment.start, segment.memsz) | {"file_size_B": segment.filesz}
               for segment in rw],
        "relocations_per_page": dict(per_page),
        "relro_relocation_types": dict(relro_types),
        "relro_composition_B": composition,
        "preferred_load_address": min(floor(segment.start) for segment in loads if segment.memsz),
        "prelink_markers": sorted(prelink),
        "needed": re.findall(r"\(NEEDED\).*\[([^]]+)\]", output),
        "soname": next(iter(re.findall(r"\(SONAME\).*\[([^]]+)\]", output)), None),
        "comment_tags": comment_tags,
        "data_rel_ro_B": sum(size for _, name, _, _, _, size, _ in sections
                             if name == ".data.rel.ro" or name.startswith(".data.rel.ro.")),
        "dynamic_B": sum(size for _, name, _, _, _, size, _ in sections if name == ".dynamic"),
        "data_rel_ro_composition_B": section_composition(sections, symbols, relocations),
        "gnu_unique_symbols": len(unique),
        "df_1_nodelete": any(re.search(r"\bFLAGS_1\b.*\bNODELETE\b", line)
                             for line in output.splitlines()),
        "malloc_imports": sorted(imports),
    }
    return detail, loads, protected


@dataclass
class Mapping:
    start: int
    end: int
    perms: str
    offset: int
    device: str
    inode: int
    path: str
    fields: dict


def read_smaps(path):
    current = None
    with path.open(encoding="utf-8", errors="surrogateescape") as stream:
        for line in stream:
            line = line.rstrip("\n")
            if match := MAPPING.fullmatch(line):
                if current:
                    yield current
                start, end, perms, offset, device, inode, name = match.groups()
                current = Mapping(int(start, 16), int(end, 16), perms, int(offset, 16),
                                  device, int(inode), name, {})
            elif current and (match := FIELD.fullmatch(line)):
                current.fields[match[1]] = int(match[2])
    if current:
        yield current


def segment_biases(vma, loads):
    for segment in loads:
        if not segment.filesz:
            continue
        offset = floor(segment.offset)
        if offset <= vma.offset < ceil(segment.offset + segment.filesz):
            yield vma.start - (floor(segment.start) + vma.offset - offset)


def fit(vma, interval, bias):
    return interval[0] + bias <= vma.start < vma.end <= interval[1] + bias


def intersects(vma, interval, bias):
    return vma.start < interval[1] + bias and interval[0] + bias < vma.end


def footprint_totals(stats):
    totals = Counter()
    for label in ("RELRO", "RW"):
        for field in ("Private_Dirty", "Swap", "Pss"):
            totals[f"{label}_{field}_KiB"] = sum(row[label][field] for row in stats)
    for field in ("Private_Dirty", "Swap", "Pss"):
        totals[f"RELRO_plus_RW_{field}_KiB"] = sum(totals[f"{s}_{field}_KiB"] for s in ("RELRO", "RW"))
    return totals


def account(objects, paths, files):
    stats = defaultdict(lambda: {
        "pids": set(),
        "RELRO": Counter(),
        "RW": Counter(),
        "unattributed_kib": Counter(),
        "unattributed_vmas": 0,
        "rw_tail": defaultdict(Counter),
        "partial_vmas": 0,
        "bss_coverage": Counter(),
        "load_bias_by_pid": defaultdict(set),
    })
    coverage = Counter()
    for file in files:
        pid = file.stem
        maps = list(read_smaps(file))
        if not maps:
            coverage["empty_smaps"] += 1
            continue
        coverage["readable_nonempty_smaps"] += 1
        possible = defaultdict(Counter)
        known = {}
        for i, vma in enumerate(maps):
            name = vma.path.removesuffix(" (deleted)")
            key = paths.get(name)
            if key is None or vma.inode == 0 or vma.path.endswith(" (deleted)"):
                continue
            identity = (key, vma.device, vma.inode)
            known[i] = identity
            coverage["matched_path_vmas"] += 1
            stats[key]["pids"].add(pid)
            for bias in set(segment_biases(vma, objects[key][1])):
                possible[identity][bias] += 1

        # A file mapping contributes once. Keep ambiguous offset aliases out of totals.
        confirmed = defaultdict(set)
        for i, identity in known.items():
            vma = maps[i]
            key = identity[0]
            _, loads, relro = objects[key]
            candidates = set(segment_biases(vma, loads))
            support = possible[identity]
            choices = candidates or support.keys()
            best = max((support[bias] for bias in choices), default=0)
            winners = {bias for bias in choices if support[bias] == best}
            if candidates and len(winners) == 1 and best == max(support.values()):
                stats[key]["load_bias_by_pid"][pid].update(winners)
            writable = [segment for segment in loads if "W" in segment.flags]
            labels = defaultdict(set)
            for bias in candidates:
                if relro and vma.perms == "r--p" and fit(vma, relro, bias):
                    labels["RELRO"].add(bias)
                if vma.perms == "rw-p" and any(
                    fit(vma, (floor(segment.start), ceil(segment.end)), bias)
                    for segment in writable
                ):
                    labels["RW"].add(bias)
            if len(labels) == 1:
                label, biases = next(iter(labels.items()))
                if len(winners) == 1 and winners <= biases:
                    bias = next(iter(winners))
                    confirmed[identity].add((bias, i))
                    add_vma(stats[key], label, vma, coverage,
                            relro[1] + bias if label == "RELRO" else None)
                    if label == "RW":
                        for segment in writable:
                            if fit(vma, (floor(segment.start), ceil(segment.end)), bias):
                                count_tail(stats[key]["rw_tail"][segment.start], vma,
                                           ceil(segment.end) + bias)
                    continue
            ranges = [(floor(s.start), ceil(s.end)) for s in writable if s.memsz]
            if relro and relro[0] < relro[1]:
                ranges.append(relro)
            if vma.perms in ("r--p", "rw-p") and any(
                intersects(vma, region, bias) for bias in winners for region in ranges
            ):
                stats[key]["unattributed_kib"].update(vma.fields)
                stats[key]["unattributed_vmas"] += 1
                coverage["unattributed_file_vmas"] += 1

        # A BSS continuation must start at the file-backed segment edge and have
        # an adjacent attributed file mapping from the writable load. RELRO can
        # cover that file mapping. Never split smaps fields.
        owners = defaultdict(set)
        bss_edges = set()
        for identity, instances in confirmed.items():
            key = identity[0]
            for bias, i in instances:
                for segment in objects[key][1]:
                    start = ceil(segment.start + segment.filesz) + bias
                    end = ceil(segment.end) + bias
                    if ("W" in segment.flags and maps[i].end == start and start < end
                            and fit(maps[i], (floor(segment.start), ceil(segment.end)), bias)):
                        bss_edges.add((i, key, segment.start, start, end))
        for i, key, segment_start, start, end in sorted(bss_edges):
            cursor = start
            for j in range(i + 1, len(maps)):
                anon = maps[j]
                if anon.start != cursor or anon.inode or anon.path or anon.perms != "rw-p":
                    break
                if anon.end > end:
                    coverage["merged_bss_continuations"] += 1
                    stats[key]["bss_coverage"]["merged"] += 1
                    cursor = end
                    break
                owners[j].add((key, segment_start, end))
                cursor = anon.end
                if cursor == end:
                    break
            if cursor < end:
                coverage["omitted_bss_continuations"] += 1
                stats[key]["bss_coverage"]["omitted"] += 1
        for i, candidates in owners.items():
            if len(candidates) == 1:
                [(key, segment_start, end)] = candidates
                add_vma(stats[key], "RW", maps[i], coverage)
                count_tail(stats[key]["rw_tail"][segment_start], maps[i], end)
            else:
                coverage["ambiguous_anon_vmas"] += 1
                for key in {owner[0] for owner in candidates}:
                    stats[key]["bss_coverage"]["ambiguous"] += 1
    return stats, coverage


def complete_fields(vma):
    required = {"Size", "Rss", "Pss", "Private_Dirty", "Anonymous", "Swap", "SwapPss"}
    return required <= vma.fields.keys() and vma.fields["Size"] * 1024 == vma.end - vma.start


def count_tail(stats, vma, end):
    if end != vma.end or not complete_fields(vma):
        return
    dirty = vma.fields["Private_Dirty"]
    stats["tail_dirty_pages_min"] += int(dirty == vma.fields["Size"])
    stats["tail_dirty_pages_max"] += int(dirty > 0)


def add_vma(stats, label, vma, coverage, relro_end=None):
    if not complete_fields(vma):
        coverage["incomplete_attributable_vmas"] += 1
        stats["partial_vmas"] += 1
        return
    stats[label].update(vma.fields)
    coverage[f"attributed_{label}_vmas"] += 1
    if label == "RELRO":
        count_tail(stats[label], vma, relro_end)


def inventory(root, tool):
    objects = {}
    paths = {}
    errors = []
    for directory, _, filenames in os.walk(root):
        for filename in sorted(filenames):
            if not re.search(r"\.so(?:\.|$)", filename):
                continue
            path = Path(directory) / filename
            try:
                real = path.resolve(strict=True)
                real.relative_to(root)
                if not real.is_file():
                    continue
                key = "/" + real.relative_to(root).as_posix()
                if key not in objects:
                    elf = read_elf(real, tool)
                    if elf is None:
                        continue
                    objects[key] = elf
                paths["/" + path.relative_to(root).as_posix()] = key
                paths[key] = key
            except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as error:
                errors.append({"file": "/" + path.relative_to(root).as_posix(), "error": type(error).__name__})
    return objects, paths, errors


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("root", type=Path, help="local mirror of board file paths")
    cli.add_argument("--smaps", type=Path, help="private directory of PID.smaps files")
    cli.add_argument("--aliases", type=Path, help="JSON object mapping board paths to mirror paths")
    cli.add_argument("--readelf", default=shutil.which("llvm-readelf") or shutil.which("readelf"))
    cli.add_argument("--output", type=Path, required=True, help="new private JSON output")
    args = cli.parse_args()
    if not args.readelf or not args.root.is_dir() or (args.smaps and not args.smaps.is_dir()):
        cli.error("a readelf executable and input directories are required")
    objects, paths, errors = inventory(args.root.resolve(), args.readelf)
    if args.aliases:
        aliases = json.loads(args.aliases.read_text())
        for alias, path in aliases.items():
            if not PurePosixPath(alias).is_absolute() or path not in paths:
                cli.error("an alias is invalid or refers to an unscanned target")
            paths[alias] = paths[path]
    smaps = sorted(args.smaps.glob("*.smaps")) if args.smaps else []
    stats, coverage = account(objects, paths, smaps)
    rows = []
    ranked = []
    ranked_rw = []
    for key, (layout, _, _) in sorted(objects.items()):
        sample = stats[key]
        tail = sample["RELRO"]["tail_dirty_pages_max"]
        confirmed_tail = sample["RELRO"]["tail_dirty_pages_min"]
        effort = layout["relro"]["section_bytes_to_drop_protected_page"] if layout["relro"] else None
        if effort is not None and tail:
            ranked.append({"path": key, "boundary_bytes": effort, "resident_pages_min": confirmed_tail,
                           "resident_pages_max": tail, "bytes_per_candidate_page": effort / tail})
        for segment in layout["rw"]:
            tail = sample["rw_tail"][segment["start"]]
            possible = tail["tail_dirty_pages_max"]
            effort = segment["bytes_to_drop_page"]
            if effort is not None and possible:
                ranked_rw.append({"path": key, "segment_start": segment["start"],
                                  "boundary_bytes": effort, "resident_pages_min": tail["tail_dirty_pages_min"],
                                  "resident_pages_max": possible, "bytes_per_candidate_page": effort / possible})
        rows.append({"path": key, **layout, "snapshot": {
            "processes": len(sample["pids"]),
            "process_ids": sorted(sample["pids"]),
            "RELRO_KiB": dict(sample["RELRO"]),
            "RW_KiB": dict(sample["RW"]),
            "unattributed_file_KiB": dict(sample["unattributed_kib"]),
            "incomplete_vmas": sample["partial_vmas"],
            "bss_coverage": dict(sample["bss_coverage"]),
            "partial_coverage": bool(sample["partial_vmas"] or sample["bss_coverage"] or sample["unattributed_vmas"]),
            "load_bias_by_pid": {pid: sorted(values) for pid, values in sample["load_bias_by_pid"].items()},
        } if coverage["readable_nonempty_smaps"] else None})
    for ranking in (ranked, ranked_rw):
        ranking.sort(key=lambda row: (row["bytes_per_candidate_page"], -row["resident_pages_min"],
                                      -row["resident_pages_max"], row["path"]))
    totals = footprint_totals(list(stats.values())) if (
        coverage["attributed_RELRO_vmas"] or coverage["attributed_RW_vmas"]
    ) else None
    partial = any(coverage[field] for field in ("merged_bss_continuations", "omitted_bss_continuations",
                  "ambiguous_anon_vmas", "incomplete_attributable_vmas", "unattributed_file_vmas"))
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump({"page_B": PAGE, "libraries": rows, "relro_ranking": ranked, "rw_ranking": ranked_rw,
                   "snapshot_coverage": dict(coverage), "smaps_input_files": len(smaps),
                   "attributed_totals_KiB": dict(totals) if totals else None,
                   "partial_coverage": partial, "errors": errors},
                  stream, indent=2, sort_keys=True)
        stream.write("\n")
    return 2 if errors or not rows or (args.smaps and not coverage["readable_nonempty_smaps"]) else 0


if __name__ == "__main__":
    sys.exit(main())
