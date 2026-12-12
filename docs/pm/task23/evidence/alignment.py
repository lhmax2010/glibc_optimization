"""Translate original ARM RELRO writes to a 4 KiB aligned payload start."""

import hashlib
import json
import sys
from pathlib import Path

from elftools.elf.elffile import ELFFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "task10/evidence"))
from inventory import inspect

PAGE = 4096
PRIOR = Path("temp/private/weekend/board")


def load(path):
    return json.loads(Path(path).read_text())


def shape(path):
    image = inspect(path)
    with path.open("rb") as stream:
        elf = ELFFile(stream)
        segments = list(elf.iter_segments())
        is_program = any(s["p_type"] == "PT_INTERP" for s in segments)
        if (
            elf["e_type"] != "ET_DYN"
            or is_program
            and not image["soname"].startswith("libc.so")
        ):
            return None
        loads = [s for s in segments if s["p_type"] == "PT_LOAD"]
        first = min(s["p_vaddr"] for s in loads) // PAGE
        last = max(s["p_vaddr"] + s["p_memsz"] for s in loads)
        span = (last + PAGE - 1) // PAGE - first
        stream.seek(0)
        digest = hashlib.file_digest(stream, "sha256").hexdigest()

    old = set()
    aligned = set()
    prefix_write = False
    start = image["lo"]
    for address, kind, symbol in image["locations"]:
        if kind == 20:  # R_ARM_COPY uses the size of the destination symbol.
            width = image["syms"][symbol][2]
        elif kind in (2, 3, 17, 18, 19, 21, 22, 23, 38, 42, 160):
            width = 4
        elif kind in (5, 8, 13):
            width = {5: 2, 8: 1, 13: 8}[kind]
        else:
            raise ValueError(f"Unclassified allocated ARM relocation type {kind}")
        lo = max(address, image["begin"])
        hi = min(address + width, image["end"])
        if hi <= lo:
            continue
        old.update(range(lo // PAGE, (hi - 1) // PAGE + 1))
        if lo < start:
            prefix_write = True
        aligned.update(range((lo - start) // PAGE, (hi - start - 1) // PAGE + 1))
    return digest, dict(
        offset=start % PAGE if image["size"] else None,
        relro_bytes=image["size"],
        old=len(old),
        aligned=None if prefix_write else len(aligned),
        front_padding=(-start) % PAGE if image["size"] else 0,
        file_bytes=path.stat().st_size,
        span_pages=span,
    )


def main():
    source = {
        k: Path(v["path"]) for k, v in load("temp/private/task10/summary.json").items()
    }
    current = {
        k: Path(v["path"]) for k, v in load(PRIOR / "verified-inputs.json").items()
    }
    rows = {}
    digests = set()
    for alias, path in (source | current).items():
        observed = shape(path)
        if observed:
            digest, rows[alias] = observed
            digests.add(digest)
        if alias in source and alias in current and source[alias] != current[alias]:
            historical = shape(source[alias])
            if historical and (not observed or historical[0] != observed[0]):
                digest, rows["H" + alias] = historical
                digests.add(digest)

    # Check retained TV inputs outside the two alias ledgers, including older
    # copies. Identical bytes in multiple archive locations count once here.
    recorded = {p.resolve() for p in (*source.values(), *current.values())}
    extra = 0
    roots = (Path("temp/task2/tv/core"), Path("temp/task3c/mirror"), PRIOR / "elf")
    for directory in roots:
        for path in sorted(directory.rglob("*")):
            if path.is_symlink() or not path.is_file() or path.resolve() in recorded:
                continue
            with path.open("rb") as stream:
                header = stream.read(20)
                if (
                    len(header) < 20
                    or header[:6] != b"\x7fELF\x01\x01"
                    or header[16:20] != b"\x03\x00\x28\x00"
                ):
                    continue
                stream.seek(0)
                digest = hashlib.file_digest(stream, "sha256").hexdigest()
            if digest in digests:
                continue
            metric = shape(path)
            if metric:
                extra += 1
                rows[f"A23L{extra:03d}"] = metric[1]
                digests.add(digest)

    states = {}
    for phase in ("idle", "playback"):
        dirty = load(PRIOR / (phase + "-attribution.json"))
        ranking = []
        for alias, metric in rows.items():
            values = [v[alias][0] for v in dirty.values() if alias in v]
            delta = (
                metric["old"] - metric["aligned"]
                if metric["aligned"] is not None
                else 0
            )
            ranking.append(
                dict(
                    alias=alias,
                    n=len(values),
                    change_pages=delta,
                    upper_kib=sum(min(max(0, delta) * 4, v) for v in values),
                    adverse_write_pages=len(values) * max(0, -delta),
                )
            )
        states[phase] = sorted(ranking, key=lambda r: (-r["upper_kib"], r["alias"]))
    control = {
        n: shape(Path("temp/private/weekend/layout") / (n + ".so"))[1]
        for n in ("c0", "separate load segments", "4K separate load segments")
    }
    assert control["c0"]["aligned"] == control["separate load segments"]["old"]
    evidence = dict(
        images=rows,
        distinct_digests=len(digests),
        additional_archive_images=extra,
        states=states,
        control=control,
    )
    (HERE / "alignment.json").write_text(
        json.dumps(evidence, separators=(",", ":")) + "\n"
    )


if __name__ == "__main__":
    main()
