"""Check producer attributes from the public debug RPM with the runtime build ID."""

from pathlib import Path
import json
import re
import subprocess
from collections import Counter
from elftools.elf.elffile import ELFFile

from rpm_compare import get_elf, raw, source, tv


def build_id(elf):
    section = elf.get_section_by_name(".note.gnu.build-id")
    return next(section.iter_notes())["n_desc"] if section else None


def producers(p, runtime):
    with runtime.open("rb") as f:
        expected = build_id(ELFFile(f))
    if not expected:
        return {}
    url = (
        p["url"].split("packages/")[0]
        + "debug/"
        + p["url"]
        .rsplit("/", 1)[1]
        .replace(p["name"] + "-", p["name"] + "-debuginfo-", 1)
    )
    dest = raw / "debug" / p["sha"]
    dest.mkdir(exist_ok=True, parents=True)
    if not (dest / "ok").exists():
        package = dest / "debug.rpm"
        if not package.exists():
            rc = subprocess.run(
                [
                    "curl",
                    "-fsSL",
                    "--connect-timeout",
                    "8",
                    "--max-time",
                    "200",
                    "--max-filesize",
                    "1800000000",
                    url,
                    "-o",
                    str(package) + ".part",
                ]
            )
            if rc.returncode:
                return {}
            Path(str(package) + ".part").rename(package)
        with subprocess.Popen(["rpm2cpio", package], stdout=subprocess.PIPE) as cp:
            subprocess.run(
                ["cpio", "-idmu", "--quiet", "--no-absolute-filenames"],
                stdin=cp.stdout,
                cwd=dest,
                check=True,
            )
            assert cp.wait() == 0
        (dest / "ok").touch()
    for debug in dest.rglob("*.debug"):
        if not debug.is_file():
            continue
        with debug.open("rb") as f:
            elf = ELFFile(f)
            if build_id(elf) != expected or not elf.has_dwarf_info(strict=True):
                continue
            stats = Counter()
            for cu in elf.get_dwarf_info().iter_CUs():
                attr = cu.get_top_DIE().attributes.get("DW_AT_producer")
                val = attr.value.decode(errors="replace") if attr else ""
                kind = (
                    "GCC"
                    if re.search(r"GNU (?:C|Fortran)", val)
                    else "Clang"
                    if "clang" in val.lower()
                    else "other"
                )
                stats[kind] += 1
            return dict(stats)
    return {}


def main(out=None, inventory=tv):
    from elf_metrics import measure

    out = out or Path(__file__).with_name("rpm_comparison.json")
    rows = json.loads(out.read_text())
    pkgs = {p["sha"]: p for p in source}
    for row in rows:
        k = row["alias"]
        img = inventory[k]
        name = img["soname"]
        for t in row["trials"]:
            if t["status"] == "ELF unavailable":
                continue
            p = pkgs[t["sha256"]]
            f = get_elf(p, img.get("basename", Path(img["path"]).name), name)
            if not f:
                continue
            try:
                hist = producers(p, f)
            except Exception as exc:
                print(k, type(exc).__name__, flush=True)
                hist = {}
            t["producer_units"] = hist
            metric = measure(f)
            t["metrics"] = {
                key: metric[key]
                for key in (
                    "relro_B",
                    "relro_written",
                    "outside_written",
                    "relocations",
                )
            }
            if (hist.get("GCC") and not hist.get("Clang")) or t[
                "status"
            ] == "GCC marker":
                row.update(
                    proxy=metric,
                    proxy_version=t["upstream"],
                    rpm_sha256=t["sha256"],
                    match="same"
                    if t["upstream"] == row["tv_version"]
                    else "different"
                    if row["tv_version"]
                    else "unverified",
                )
                t["status"] = "GCC producer" if hist.get("GCC") else t["status"]
                break
        out.write_text(json.dumps(rows, indent=1) + "\n")


if __name__ == "__main__":
    main()
