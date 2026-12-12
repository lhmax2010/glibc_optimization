"""Compare the Task 4 ranked images to ARMv7l public RPMs, in provenance order."""

import hashlib
import json
import re
import subprocess
from pathlib import Path
from elf_metrics import measure

raw = Path("temp/private/weekend").resolve()
load = lambda path: json.loads(Path(path).read_text())
top = load("docs/pm/task10/evidence/cohorts.json")["top"]
tv = load("temp/private/task10/summary.json")
# Only version evidence encoded in the image, or independently recorded by RPM.
versions = {
    "L01": "2.40",
    "L02": "2.40",
    "L1711": "2.40",
    "L1633": "76.1",
    "L1629": "76.1",
    "L2504": "2.13.5",
    "L1530": "2.80.5",
    "L1539": "2.80.5",
    "L1408": "1.25.1",
    "L1477": "1.25.1",
    "L1928": "0.38.4",
    "L1054": "0.4.82",
    "L1271": "0.26.0",
}
source = load(raw / "fresh.json") + load("temp/private/task10/older-packages.json")
cache = {}


def get_elf(pkg, basename, soname):
    identity = pkg["sha"]
    rpm = raw / "rpm" / identity
    dest = raw / "expanded" / identity
    if not rpm.exists():
        res = subprocess.run(
            [
                "curl",
                "-fsSL",
                "--connect-timeout",
                "8",
                "--max-time",
                "180",
                pkg["url"],
                "-o",
                str(rpm) + ".part",
            ]
        )
        if res.returncode:
            return
        Path(str(rpm) + ".part").replace(rpm)
    if not dest.exists():
        with rpm.open("rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != identity:
                return
        dest.mkdir(parents=True)
        with subprocess.Popen(["rpm2cpio", rpm], stdout=subprocess.PIPE) as p:
            subprocess.run(
                ["cpio", "-idmu", "--quiet", "--no-absolute-filenames"],
                cwd=dest,
                stdin=p.stdout,
                check=True,
            )
            assert p.wait() == 0
    candidates = [
        f
        for f in dest.rglob(soname.split(".so")[0] + "*.so*")
        if f.is_file() and not f.is_symlink()
    ]
    for path in sorted(
        candidates, key=lambda f: (f.name != basename, f.name != soname, len(f.name))
    ):
        info = subprocess.check_output(
            ["readelf", "-dW", path], text=True, stderr=subprocess.DEVNULL
        )
        if f"[{soname}]" in info or path.name == basename:
            return path


def main(ranking=top, inventory=tv, output=None):
    output = output or Path(__file__).with_name("rpm_comparison.json")
    rows = []
    for k in ranking:
        e = inventory[k]
        path = Path(e["path"])
        name = e["soname"]
        version = versions.get(k) if e.get("archive_version_valid", True) else None
        if k in ("L1253", "L1252", "L2118", "L2951", "L2107", "L1487"):
            # Read version banners only; do not assume a compiler from a runtime SONAME.
            patterns = {
                "L1253": rb"OpenSSL (3\.\d+\.\d+) ",
                "L1252": rb"OpenSSL (1\.1\.1[a-z]*) ",
                "L2118": rb"GCC: \([^)]*\) (14\.\d+\.\d+)",
                "L2107": rb"\x00(3\.50\.\d+)\x00",
                "L2951": rb"Chrome/(\d+\.\d+\.\d+\.\d+)",
                "L1487": rb"expat_(\d+\.\d+\.\d+)",
            }
            import mmap

            with (
                path.open("rb") as file,
                mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as data,
            ):
                m = re.search(patterns[k], data)
                if m and k != "L2118":
                    version = m[1].decode()
        if k in ("L2113", "L2112"):
            version = next(
                (
                    x["tv_version"]
                    for x in rows
                    if x["alias"] == ("L1253" if k == "L2113" else "L1252")
                ),
                None,
            )
        row = dict(alias=k, tv=measure(path), tv_version=version, trials=[])
        choices = {}
        for p in source:
            if name in p["provides"]:
                choices.setdefault(p["sha"], p)
        for p in sorted(
            choices.values(),
            key=lambda p: not (version and "-" + version + "-" in p["src"]),
        ):
            pub = get_elf(p, e.get("basename", path.name), name)
            v = p["src"].removesuffix(".src.rpm").rsplit("-", 2)[-2]
            t = dict(sha256=p["sha"], upstream=v)
            row["trials"].append(t)
            if not pub:
                t["status"] = "ELF unavailable"
                continue
            public = measure(pub)
            if not public["gcc"] or public["clang"]:
                t["status"] = "compiler ambiguous or non-GCC"
                continue
            t["status"] = "GCC marker"
            if not row.get("proxy") or version == v:
                row.update(
                    proxy=public,
                    proxy_version=v,
                    rpm_sha256=p["sha"],
                    match="same"
                    if version == v
                    else "different"
                    if version
                    else "unverified",
                )
            if version == v:
                break
        rows.append(row)
        output.write_text(json.dumps(rows, indent=1) + "\n")


if __name__ == "__main__":
    main()
