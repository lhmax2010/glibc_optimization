"""Test public runtime matches first, then resolve private vtables with Task 9 B0."""

import hashlib
import subprocess
import sys
from inventory import *

sys.path.insert(0, "docs/pm/task9/evidence")
from align_tables import Layout, locate


def extract(url, dest, digest=None):
    dest.mkdir(parents=True, exist_ok=True)
    rpm = dest / "package.rpm"
    if not rpm.exists():
        subprocess.run(
            ["curl", "-fsSL", "--retry", "2", "--max-time", "420", url, "-o", str(rpm) + ".part"],
            check=True,
        )
        Path(str(rpm) + ".part").rename(rpm)
    if digest:
        with rpm.open("rb") as stream:
            assert hashlib.file_digest(stream, "sha256").hexdigest() == digest
    if not (dest / "done").exists():
        with subprocess.Popen(["rpm2cpio", rpm], stdout=subprocess.PIPE) as src:
            subprocess.run(
                ["cpio", "-idmu", "--quiet", "--no-absolute-filenames"],
                stdin=src.stdout,
                cwd=dest,
                check=True,
            )
            assert src.wait() == 0
        (dest / "done").touch()


def metrics(e):
    return [e["size"], e["sizes"][".data.rel.ro"], len(e["locations"])]


def identity(path):
    with path.open("rb") as f:
        note = ELFFile(f).get_section_by_name(".note.gnu.build-id")
        return next(note.iter_notes())["n_desc"] if note else None


def main():
    s = load(work / "summary.json")
    pkgs = load(work / "packages.json") + load(work / "older-packages.json")
    byname = defaultdict(list)
    for pkg in pkgs:
        for n in pkg["provides"]:
            byname[n].append(pkg)
    rank = sorted((k for k in s if s[k]["cpp"]), key=lambda k: (-s[k]["dirty"], k))[:30]
    rows = {}
    extents = {}
    for k in rank:
        e = cached(k)
        name = e["soname"]
        tv = metrics(e)
        row = rows[k] = dict(
            tv=tv, status="No reference SONAME", public=None, objects=0, mapped=0, trials=[]
        )
        # Search other SONAME majors only as a secondary candidate.
        matches = byname[name] or [
            p
            for n, ps in byname.items()
            if ".so" in name and n.split(".so")[0] == name.split(".so")[0] and "(" not in n
            for p in ps
        ]
        for p in matches:
            if p["sha"] in {r["sha"] for r in row["trials"]}:
                continue
            trial = dict(sha=p["sha"])
            row["trials"].append(trial)
            url = p["url"]
            dest = work / "rpm" / p["sha"]
            extract(url, dest, p["sha"])
            files = [
                f
                for f in dest.rglob(name.split(".so")[0] + ".so*")
                if f.is_file() and not f.is_symlink()
            ]
            if not files:
                trial["status"] = row["status"] = "No matching runtime ELF"
                continue
            f = min(files, key=lambda f: (f.name != Path(s[k]["path"]).name, len(f.name)))
            pub = metrics(inspect(f))
            row.update(public=pub, status="Outside 10%")
            trial.update(metrics=pub, status="Outside 10%")
            if any(abs(a - b) > a * 0.10 for a, b in zip(tv, pub)):
                continue
            ver = url.rsplit("/", 1)[1][len(p["name"]) :]
            base = url.split("packages/")[0]
            dbg = work / "debug" / p["sha"]
            try:
                extract(base + "debug/" + p["name"] + "-debuginfo" + ver, dbg)
            except subprocess.CalledProcessError:
                row["status"] = "Debug package unavailable"
                continue
            buildid = identity(f)
            debug = next(
                (x for x in dbg.rglob("*.debug") if x.is_file() and identity(x) == buildid), None
            )
            if debug is None:
                row["status"] = "Debug identity unavailable"
                continue
            with debug.open("rb") as stream:
                sym = ELFFile(stream).get_section_by_name(".symtab")
                objs = [
                    dict(name=x.name, addr=x["st_value"], size=x["st_size"])
                    for x in sym.iter_symbols()
                    if x.name.startswith("_ZTV") and x["st_shndx"] != "SHN_UNDEF" and x["st_size"]
                ]
            row.update(status="Matched reference", objects=len(objs), build_id=buildid)
            trial.update(status="Matched reference")
            mapped = set()
            if objs:
                try:
                    ref, target = Layout(f), Layout(s[k]["path"])
                except (TypeError, AttributeError):
                    row["status"] = "Missing B0 anchor section"
                    continue
                for obj in objs:
                    addr = locate(obj, ref, target)
                    if addr is not None:
                        mapped.add((addr, obj["size"]))
            extents[k] = sorted(mapped)
            row["mapped"] = len(mapped)
            break
        save(out / "matches.json", rows)
        save(work / "vt-ranges.json", extents)


if __name__ == "__main__":
    main()
