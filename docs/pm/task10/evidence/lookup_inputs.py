"""Screen on TV addresses. Use existing reference source only after B0 object alignment."""

import hashlib
import re
import subprocess
from bisect import bisect_left
from references import Layout, locate
from inventory import *


def main():
    summary = load(work / "summary.json")
    pkgs = load(work / "packages.json")
    public = {n: p for p in pkgs for n in p["provides"] if n}
    check = load("temp/task5/round2-scan.private.json")
    alias = load("temp/task4/joined.private.json")["alias"]
    candidates = [
        (v["relro"]["size_B"], summary[alias[v["path"]]]["dirty"], alias[v["path"]])
        for v in check["libraries"]
        if v["relro"] and v["soname"] in public
    ]
    pairs = load("temp/private/task9/pairs.json")
    result = {}
    for _, _, k in sorted(candidates, reverse=True)[:5]:
        e = cached(k)
        path = Path(summary[k]["path"])
        p = public[e["soname"]]
        url = p["url"].split("/packages/")[0] + "/source/" + p["src"]
        subprocess.run(["curl", "--retry", "2", "-fsSI", "-o", "/dev/null", url], check=True)
        with path.open("rb") as stream:
            elf = ELFFile(stream)
            d = elf.get_section_by_name(".data.rel.ro")
            raw = d.data()
            lo = d["sh_addr"]
            hi = lo + len(raw)
            const = [
                (s["sh_addr"], s["sh_addr"] + s["sh_size"])
                for s in elf.iter_sections()
                if s["sh_flags"] & 2 and not s["sh_flags"] & 5 and s["sh_type"] == "SHT_PROGBITS"
            ]
        sites = set()
        for a, t, i in e["locations"]:
            if not lo <= a <= hi - 4 or not e["begin"] <= a < e["end"]:
                continue
            if t != 23 or i:
                continue
            target = struct.unpack_from("<I", raw, a - lo)[0]
            if any(x <= target < y for x, y in const) or lo <= target < hi:
                sites.add(a)
        adjacent = {a for a in sites if a + 4 in sites or a - 4 in sites}
        # Reject runs with an exported/interposable object or a materialized pointer
        # to a slot. Direct PC-relative code uses are invisible in this screen.
        named = sorted(
            (s[1], s[1] + s[2]) for s in e["syms"] if s[5] and s[2] and s[4] in (0, 3) and s[3] & 15 == 1
        )
        refs = set()
        with path.open("rb") as stream:
            image = ELFFile(stream)
            loads = [
                (g["p_vaddr"], g["p_vaddr"] + g["p_filesz"], g.data())
                for g in image.iter_segments()
                if g["p_type"] == "PT_LOAD" and g["p_flags"] & 2
            ]
        for a, t, i in e["locations"]:
            if t not in (2, 23):
                continue
            for low, high, data in loads:
                if low <= a <= high - 4:
                    val = struct.unpack_from("<I", data, a - low)[0]
                    if i:
                        val = (val + e["syms"][i][1]) & 0xFFFFFFFF
                    if lo <= val < hi:
                        refs.add(val)
                    break
        refs = sorted(refs)
        runs = []
        for a in sorted(adjacent):
            if runs and runs[-1][1] == a:
                runs[-1][1] += 4
            else:
                runs.append([a, a + 4])
        plausible = sum(
            (y - x) // 4
            for x, y in runs
            if not any(u < y and x < v for u, v in named)
            and bisect_left(refs, x) == bisect_left(refs, y)
        )
        row = dict(
            plausible_slots=plausible,
            relro=e["size"],
            source_catalog=True,
            adjacent=len(adjacent),
            all_local_const_targets=len(sites),
            adjacent_pages=len({a // PAGE for a in adjacent}),
            current=0,
            ir_mapped=0,
        )
        if k in pairs:
            pair = pairs[k]
            ref = Layout(pair["public"])
            tv = Layout(pair["tv"])
            debug = Path("temp/private/task8") / k / "usr/src/debug"
            source = next(debug.glob("*/crypto/store/store_strings.c"))
            # Compile the actual standalone definition and accessor. Their only header
            # dependency is NULL. Both target IRs use the identical function body.
            code = re.sub(r"^#include.*$", "#define NULL ((void *)0)", source.read_text(), flags=re.M)
            tmp = work / (k + "-source.c")
            tmp.write_text(code)
            root = Path("temp/task3d/gbs-clang/local/BUILD-ROOTS/scratch.armv7l.0").resolve()
            ir = {}
            for target in ["armv7l-tizen-linux-gnueabi", "aarch64-linux-gnu"]:
                cmd = [
                    "bwrap",
                    "--tmpfs",
                    "/",
                    "--bind",
                    str(Path.cwd()),
                    str(Path.cwd()),
                    "--ro-bind",
                    str(root / "usr"),
                    "/usr",
                    "--ro-bind",
                    str(root / "lib"),
                    "/lib",
                    "--ro-bind",
                    str(root / "emul"),
                    "/emul",
                    "--dev",
                    "/dev",
                    "--proc",
                    "/proc",
                    "/emul/usr/bin/clang",
                    "--target=" + target,
                    "-O2",
                    "-fPIC",
                    "-S",
                    "-emit-llvm",
                    str(tmp),
                    "-o",
                    "-",
                ]
                ir[target] = subprocess.check_output(cmd, text=True)
            for arch, text in ir.items():
                (work / (k + "-" + arch + ".ll")).write_text(text)
            row["source_ir_aarch64_relative"] = "llvm.load.relative" in ir["aarch64-linux-gnu"]
            assert "llvm.load.relative" not in ir["armv7l-tizen-linux-gnueabi"]
            sym = next((o for o in pair["objects"] if o["name"] == "type_strings"), None)
            if sym is None:
                # Include smaller objects outside the Task 8 shortlist.
                dfile = next(
                    x
                    for x in (Path("temp/private/task8") / k).rglob("*.debug")
                    if x.is_file() and x.name.startswith(Path(pair["public"]).name)
                )
                with dfile.open("rb") as st:
                    sy = next(
                        x
                        for x in ELFFile(st).get_section_by_name(".symtab").iter_symbols()
                        if x.name == "type_strings"
                    )
                    sym = dict(name=sy.name, addr=sy["st_value"], size=sy["st_size"])
            addr = locate(sym, ref, tv)
            count = len(tv.locations(addr, sym["size"])) if addr is not None else 0
            row.update(
                ir_mapped=count,
                source_ir_slots=sym["size"] // 4,
                source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
            )
        result[k] = row
    save(out / "lookup-inputs.json", result)


if __name__ == "__main__":
    main()
