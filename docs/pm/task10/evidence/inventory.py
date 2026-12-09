"""Read allocated ELF32/ARM relocation records and snapshot measurements on the host."""

import json
import pickle
import struct
from collections import Counter, defaultdict
from pathlib import Path

from elftools.elf.elffile import ELFFile

work = Path("temp/private/task10")
out = Path("docs/pm/task10/evidence")
cache = work / "inventory"
PAGE = 4096


def load(p):
    return json.loads(Path(p).read_text())


def save(p, obj):
    Path(p).write_text(json.dumps(obj, indent=1, sort_keys=True) + "\n")


def cached(k):
    return pickle.loads((cache / k).read_bytes())


def elf_path(p):
    path = Path("temp/task3c/mirror") / p.lstrip("/")
    return path if path.exists() else Path("temp/task2/tv/core") / Path(p).name


def inspect(path):
    with open(path, "rb") as f:
        elf = ELFFile(f)
        assert elf.elfclass == 32 and elf.little_endian and elf["e_machine"] == "EM_ARM"
        sections = list(elf.iter_sections())
        sec = {s.name: s for s in sections}
        segs = list(elf.iter_segments())
        rel = next((s for s in segs if s["p_type"] == "PT_GNU_RELRO"), None)
        lo, size = (rel["p_vaddr"], rel["p_memsz"]) if rel else (0, 0)
        begin, end = lo // PAGE * PAGE, (lo + size) // PAGE * PAGE
        rw = [
            (s["p_vaddr"], s["p_vaddr"] + s["p_memsz"])
            for s in segs
            if s["p_type"] == "PT_LOAD" and s["p_flags"] & 2
        ]
        image = min(s["p_vaddr"] for s in segs if s["p_type"] == "PT_LOAD") // PAGE
        sizes = {n: sec[n]["sh_size"] if n in sec else 0 for n in (".got", ".data.rel.ro", ".text")}
        syms = []
        if ".dynsym" in sec:
            st = sec[".dynsym"]
            strings = sections[st["sh_link"]].data()
            for idx, addr, n, info, vis, sh in struct.iter_unpack("<IIIBBH", st.data()):
                name = strings[idx : strings.index(b"\0", idx)].decode(errors="replace")
                syms.append((name, addr, n, info, vis & 3, sh))
        locations = []
        for s in sections:
            if not s["sh_flags"] & 2:
                continue
            if s["sh_type"] == "SHT_RELR":
                cursor = None
                for (word,) in struct.iter_unpack("<I", s.data()):
                    if word & 1:
                        assert cursor is not None
                        locations.extend((cursor + 4 * i, 23, 0) for i in range(31) if word & (2 << i))
                        cursor += 124
                    else:
                        locations.append((word, 23, 0))
                        cursor = word + 4
                continue
            assert s["sh_type"] not in ("SHT_ANDROID_REL", "SHT_ANDROID_RELA"), path
            if s["sh_type"] not in ("SHT_REL", "SHT_RELA"):
                continue
            for a, info, *_ in struct.iter_unpack(
                "<II" if s["sh_type"] == "SHT_REL" else "<IIi", s.data()
            ):
                if info & 255:
                    locations.append((a, info & 255, info >> 8))
        # Allocated writable section bytes by final runtime protection, including BSS,
        # excluding TLS NOBITS (thread storage) and linker alignment gaps.
        used = [0, 0]
        for s in sections:
            if s["sh_flags"] & 3 != 3 or s["sh_type"] == "SHT_NOBITS" and s["sh_flags"] & 0x400:
                continue
            a = s["sh_addr"]
            b = a + s["sh_size"]
            prot = max(0, min(end, b) - max(begin, a))
            used[0] += prot
            used[1] += b - a - prot
        got = [
            (s["sh_addr"], s["sh_addr"] + s["sh_size"])
            for s in sections
            if s.name in (".got", ".got.plt")
        ]
        tags = sec[".dynamic"] if ".dynamic" in sec else ()
        needed = []
        soname = path.name
        for t in tags.iter_tags() if tags else ():
            if t.entry.d_tag == "DT_NEEDED":
                needed.append(t.needed)
            if t.entry.d_tag == "DT_SONAME":
                soname = t.soname
            assert t.entry.d_tag not in ("DT_ANDROID_REL", "DT_ANDROID_RELA")
        return dict(
            size=size,
            lo=lo,
            begin=begin,
            end=end,
            image=image,
            rw=rw,
            used=used,
            got=got,
            sizes=sizes,
            syms=syms,
            locations=locations,
            soname=soname,
            needed=needed,
        )


def write_pages(e):
    pages = defaultdict(list)
    for a, t, i in e["locations"]:
        length = e["syms"][i][2] if t == 20 else 8 if t == 13 else 4
        if length:
            for p in range(a // PAGE, (a + length - 1) // PAGE + 1):
                pages[p].append((a, t, i))
    return pages


def main():
    cache.mkdir(exist_ok=True)
    aliases = load("temp/task4/joined.private.json")["alias"]
    dirty = load("temp/private/task7/dirty.json")
    measures = defaultdict(dict)
    for pid, libs in dirty.items():
        for path, v in libs.items():
            if path in aliases:
                measures[aliases[path]][pid] = v
    summary = {}
    for path, k in aliases.items():
        f = elf_path(path)
        if not f.is_file():
            continue
        e = inspect(f)
        (cache / k).write_bytes(pickle.dumps(e, protocol=4))
        summary[k] = dict(
            cpp=any(s[0].startswith("_Z") for s in e["syms"]),
            dirty=sum(v[0] for v in measures[k].values()),
            mapped=len(measures[k]),
            soname=e["soname"],
            path=str(f),
            needed=e["needed"],
        )
    save(work / "summary.json", summary)
    save(work / "measures.json", measures)
    a = {}
    for variant in ("c0", "c1", "c2", "c3", "g0"):
        f = next((work / variant / "build/src").glob("libthorvg.so.*.*.*"))
        e = inspect(f)
        pages = write_pages(e)
        a[variant] = dict(
            e["sizes"],
            relro=e["size"],
            protected=(e["end"] - e["begin"]) // PAGE,
            span=(e["lo"] + e["size"] - 1) // PAGE - e["lo"] // PAGE + 1,
            ro=sum(e["begin"] <= p * PAGE < e["end"] for p in pages),
            rw=sum(
                not e["begin"] <= p * PAGE < e["end"]
                and any(x // PAGE <= p <= (y - 1) // PAGE for x, y in e["rw"])
                for p in pages
            ),
            types=dict(Counter(t for a, t, i in e["locations"])),
            exports=sorted(
                {
                    s[0]
                    for s in e["syms"]
                    if s[5]
                    and s[4] in (0, 3)
                    and s[3] >> 4 in (1, 2, 10)
                    and s[0].startswith(("_ZTI", "_ZTV"))
                }
            ),
        )
    save(out / "builds.json", a)


if __name__ == "__main__":
    main()
