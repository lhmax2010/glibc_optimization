"""Relink target objects from real library builds. Manifest paths are local."""

import argparse
import json
import subprocess
from pathlib import Path
from elf_metrics import measure


def dynamic_symbols(path):
    defined = set()
    undefined = set()
    text = subprocess.check_output(
        ["readelf", "-W", "--dyn-syms", path], text=True, errors="replace"
    )
    for line in text.splitlines():
        f = line.split()
        if (
            len(f) < 8
            or not f[0].rstrip(":").isdigit()
            or f[4] not in ("GLOBAL", "WEAK", "UNIQUE")
            or f[5] not in ("DEFAULT", "PROTECTED")
        ):
            continue
        n = f[7].partition("@")[0]
        if f[6] == "UND":
            undefined.add(n)
        elif f[6] != "ABS":
            defined.add(n)
    return defined, undefined


def build(manifest):
    plan = json.loads(manifest.read_text())
    tv = json.loads(Path("temp/private/task10/summary.json").read_text())
    external = {}
    for key in tv:
        external[key] = dynamic_symbols(tv[key]["path"])[1]
    results = []
    for g in plan["groups"]:
        separate = {k: measure(Path(v)) for k, v in g["separate"].items()}
        sym = [dynamic_symbols(f) for f in g["separate"].values()]
        exported = set.union(*(d for d, u in sym))
        inside = exported & set.union(*(u for d, u in sym))
        outside = set.union(*(v for k, v in external.items() if k not in separate))
        private = inside - outside
        output = Path(g["output"])
        script = output.with_suffix(".map")
        script.write_text(
            "{ global:\n"
            + "\n".join('"' + s + '";' for s in sorted(exported - private))
            + "\nlocal: *; };\n"
        )
        subprocess.run(
            [
                plan["cc"],
                "-O2",
                "-shared",
                "-flto",
                "-Wl,-Bsymbolic-functions,-z,defs,-z,relro",
                "-Wl,--version-script=" + str(script),
                *g["inputs"],
                *g["libs"],
                "-o",
                output,
            ],
            check=True,
        )
        linked = measure(output)
        obtained = dynamic_symbols(output)[0]
        lost = (exported - private) - obtained
        results.append(
            dict(
                aliases=list(separate),
                separate=separate,
                merged=linked,
                eligible_to_localize=len(private),
                imported_between_members=len(inside),
                lost_unversioned_exports=len(lost),
                aggregate={
                    k: sum(row[k] for row in separate.values())
                    for k in [
                        "relro_pages",
                        "rw_pages",
                        "got_pages",
                        "relro_written",
                        "outside_written",
                        "relocations",
                        "exports",
                    ]
                },
            )
        )
    Path(__file__).with_name("merged.json").write_text(
        json.dumps(results, indent=1) + "\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    build(parser.parse_args().manifest)
