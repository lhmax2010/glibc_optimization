"""Screen identifiable public consumer source trees and the TV thorvg layout."""

import hashlib
import re
import tarfile
from references import *


def main():
    s = load(work / "summary.json")
    cat = load(work / "packages.json")
    observed = load(out / "thorvg-clients.json")
    key = observed["image"]
    e = cached(key)
    build = inspect(next((work / "c0/build/src").glob("libthorvg.so.*.*.*")))
    pub = metrics(build)
    tv = metrics(e)
    row = dict(
        tv=tv,
        c0=pub,
        clients={},
        exports=sorted(s[0] for s in e["syms"] if s[5] and s[0].startswith(("_ZTV", "_ZTI"))),
    )
    pure = set()
    # Only compare source-build vtable extents if the three summary metrics agree.
    aligned = []
    if all(abs(a - b) <= a * 0.10 for a, b in zip(tv, pub)):
        public_image = next((work / "c0/build/src").glob("libthorvg.so.*.*.*"))
        ref, target = Layout(public_image), Layout(s[key]["path"])
        with public_image.open("rb") as infile:
            for sym in ELFFile(infile).get_section_by_name(".symtab").iter_symbols():
                if sym.name.startswith("_ZTV") and sym["st_size"]:
                    obj = dict(name=sym.name, addr=sym["st_value"], size=sym["st_size"])
                    addr = locate(obj, ref, target)
                    if addr is not None:
                        aligned.append((addr, obj["size"]))
    row["c0_b0_vtables"] = len(set(aligned))
    bounds = aligned + [(s[1], s[2]) for s in e["syms"] if s[5] and s[0].startswith("_ZTV") and s[2]]
    for p, rs in write_pages(e).items():
        if e["begin"] <= p * PAGE < e["end"] and all(
            t in (2, 21, 23) and any(x <= a and a + 4 <= x + y for x, y in bounds) for a, t, i in rs
        ):
            pure.add(p)
    row["tv_identified_pure"] = len(pure)
    for k in observed["clients"]:
        p = next((p for p in cat if s[k]["soname"] in p["provides"]), None)
        if not p:
            row["clients"][k] = None
            continue
        stage = work / "consumer-src" / k
        url = p["url"].split("/packages/")[0] + "/source/" + p["src"]
        extract(url, stage)
        used = []
        derived = []
        virtual = []
        for tarpath in stage.glob("*.tar*"):
            with tarfile.open(tarpath, "r|*") as tar:
                for m in tar:
                    if not m.isfile() or not re.search(
                        r"\.(?:c|cc|cpp|cxx|h|hpp|hh|inl)$", m.name, re.I
                    ):
                        continue
                    text = tar.extractfile(m).read().decode(errors="ignore")
                    if not re.search(r"\btvg::|#include[^\n]*thorvg", text):
                        continue
                    path = hashlib.sha256(m.name.encode()).hexdigest()[:16]
                    used.append(path)
                    classes = "Paint|Shape|Scene|Picture|Fill|Canvas|Accessor|Animation|Gradient|Text|SwCanvas|LinearGradient|RadialGradient"
                    for hit in re.finditer(
                        r"\b(?:class|struct)\s+[^;{}]{1,220}?\s:(?!:)\s*[^;{}]{0,150}?\b(?:tvg::)?(?:"
                        + classes
                        + r")\b",
                        text,
                    ):
                        derived.append([path, text.count("\n", 0, hit.start()) + 1])
                    for hit in re.finditer(r"(?:->|\.)type\s*\(", text):
                        virtual.append([path, text.count("\n", 0, hit.start()) + 1])
        row["clients"][k] = dict(
            files=len(set(used)),
            possible_subclasses=derived,
            possible_type_calls=virtual,
            source_rpm_sha256=hashlib.file_digest(
                (stage / "package.rpm").open("rb"), "sha256"
            ).hexdigest(),
        )
    save(out / "abi-source.json", row)


if __name__ == "__main__":
    main()
