"""Extend the historical GCC comparison to both current TV workload rankings."""

import json
from pathlib import Path
from elftools.elf.elffile import ELFFile
import rpm_compare
import compiler_provenance

here = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text())


def main():
    domain = read(here / "domains.json")
    inputs = read(rpm_compare.raw / "board/verified-inputs.json")
    prior = {r["alias"]: r for r in read(here / "rpm_comparison.json")}
    ranks = {}
    for state, snap in domain.items():
        rows = snap["rows"]
        ranks[state] = sorted(rows, key=lambda k: (-rows[k]["dirty_kib"][0], k))[:30]
    allkeys = list(dict.fromkeys(k for rank in ranks.values() for k in rank))
    results = {}
    extra = {}
    for k in allkeys:
        image = inputs[k]
        path = Path(image["path"])
        historic = rpm_compare.tv.get(k, {})
        if k in prior and path == Path(historic.get("path", "")):
            results[k] = prior[k]
            continue
        basename = Path(image["image_path"]).name
        with path.open("rb") as f:
            dyn = ELFFile(f).get_section_by_name(".dynamic")
            sn = (
                next((t.soname for t in dyn.iter_tags("DT_SONAME")), basename)
                if dyn
                else basename
            )
        extra[k] = dict(
            path=str(path),
            soname=sn,
            basename=basename,
            archive_version_valid=path == Path(historic.get("path", "")),
        )
    if extra:
        dest = rpm_compare.raw / "extra-proxies.json"
        rpm_compare.main(extra, extra, dest)
        compiler_provenance.main(dest, extra)
        results.update({r["alias"]: r for r in read(dest)})
    (here / "current_comparison.json").write_text(
        json.dumps(dict(ranks=ranks, images=results), indent=1) + "\n"
    )


if __name__ == "__main__":
    main()
