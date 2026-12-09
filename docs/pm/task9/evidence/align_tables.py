"""Match source objects using relocation positions and image-local target identities.

Input is a private manifest of runtime ELF pairs, debug object extents and aliases.
Only per-image relative page numbers, aliases and counts leave the analysis.
"""
import argparse
import bisect
import json
import struct
from collections import Counter, defaultdict
from pathlib import Path

from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection


class Layout:
    def __init__(self, path):
        with open(path, "rb") as stream:
            elf = ELFFile(stream)
            assert elf.little_endian and elf["e_machine"] == "EM_ARM"
            assert elf.get_section_by_name(".relr.dyn") is None
            self.names = {}
            self.exports = {}
            for sym in elf.get_section_by_name(".dynsym").iter_symbols():
                if sym["st_shndx"] != "SHN_UNDEF" and sym["st_size"]:
                    self.names[sym["st_value"]] = sym.name
                    self.exports[sym.name] = (sym["st_value"], sym["st_size"])
            data = elf.get_section_by_name(".data.rel.ro")
            lo = data["sh_addr"]
            hi = lo + data["sh_size"]
            raw = data.data()
            ro = elf.get_section_by_name(".rodata")
            strings = ro.data()
            seg = next(s for s in elf.iter_segments() if s["p_type"] == "PT_GNU_RELRO")
            self.base = min(s["p_vaddr"] for s in elf.iter_segments() if s["p_type"] == "PT_LOAD") & ~4095
            begin = seg["p_vaddr"] & ~4095
            end = (seg["p_vaddr"] + seg["p_memsz"]) & ~4095
            self.protected = []
            self.tokens = {}
            self.anchors = defaultdict(list)
            for sec in elf.iter_sections():
                if not isinstance(sec, RelocationSection) or not sec["sh_flags"] & 2:
                    continue
                syms = elf.get_section(sec["sh_link"])
                for rel in sec.iter_relocations():
                    a, typ = rel["r_offset"], rel["r_info_type"]
                    if begin <= a < end:
                        self.protected.append(a)
                    if not lo <= a <= hi - 4:
                        continue
                    v = struct.unpack_from("<I", raw, a-lo)[0]
                    anchor = None
                    if rel["r_info_sym"]:
                        anchor = ("symbol", syms.get_symbol(rel["r_info_sym"]).name)
                    elif v in self.names:
                        anchor = ("defined", self.names[v])
                    elif ro["sh_addr"] <= v < ro["sh_addr"] + len(strings):
                        i = v - ro["sh_addr"]
                        j = strings.find(b"\0", i, i+256)
                        if j >= i+3 and all(32 <= c < 127 for c in strings[i:j]):
                            anchor = ("text", strings[i:j])
                    self.tokens[a] = (typ, anchor)
                    if anchor:
                        self.anchors[anchor].append(a)
            self.positions = sorted(self.tokens)
            self.bounds = (lo, hi)

    def locations(self, lo, size):
        return self.positions[bisect.bisect_left(self.positions, lo):
                              bisect.bisect_left(self.positions, lo + size)]


def locate(o, ref, tv):
    start, size = o["addr"], o["size"]
    places = ref.locations(start, size)
    if not places:
        return None
    named = tv.exports.get(o["name"])
    anchors = [(a, ref.tokens[a][1]) for a in places if ref.tokens[a][1]]
    if ref.exports.get(o["name"]) == (start, size) and named and named[1] == size:
        candidates = [named[0]]
    elif anchors:
        a, token = min(anchors, key=lambda row: len(tv.anchors[row[1]]))
        candidates = [b-(a-start) for b in tv.anchors[token]]
    else:
        return None
    matches = []
    for b in candidates:
        if b < tv.bounds[0] or b+size > tv.bounds[1]:
            continue
        target = tv.locations(b, size)
        if len(target) == len(places) and all(
            y-b == x-start and tv.tokens[y] == ref.tokens[x] for x, y in zip(places, target)
        ):
            matches.append(b)
    # A single common string/registration entry cannot establish object identity.
    if len(matches) == 1 and (named == (matches[0], size) or len({t for _, t in anchors}) >= 2):
        return matches[0]
    return None


def summarize(pages, allowed):
    return sum(bool(p["writes"]) and not p["unassigned"] and
               set(p["writes"]).issubset(allowed) for p in pages)


def run(pair):
    ref, tv = Layout(pair["public"]), Layout(pair["tv"])
    owners = defaultdict(set)
    evidence = {}
    ranges = {}
    for i, o in enumerate(pair["objects"], 1):
        key = f"O{i:02d}"
        b = locate(o, ref, tv)
        if b is None:
            continue
        evidence[key] = o["kind"]
        ranges[key] = [b-tv.base, o["size"]]
        for a in tv.locations(b, o["size"]):
            owners[a].add(key)
    pages = {}
    for a in sorted(tv.protected):
        page = pages.setdefault((a-tv.base)//4096, {"writes": Counter(), "unassigned": 0})
        if len(owners[a]) != 1:
            page["unassigned"] += 1
        else:
            page["writes"][next(iter(owners[a]))] += 1
    allowed = {k for k, v in evidence.items() if v in pair["eligible"]}
    top = {f"O{i:02d}" for i in range(1,16)}
    return {"categories": evidence, "relative_ranges": ranges, "pages": pages,
            "all_clear": summarize(pages.values(), allowed),
            "top_clear": summarize(pages.values(), allowed & top),
            "objects_examined": len(pair["objects"]),
            "unlocated": [f"O{i:02d}" for i in range(1, len(pair["objects"])+1)
                          if f"O{i:02d}" not in ranges]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps({k: run(v) for k, v in
                                       json.loads(args.manifest.read_text()).items()}, indent=2)+"\n")
