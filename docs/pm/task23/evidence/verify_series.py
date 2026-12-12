"""Apply the product series to public sources in a temporary work directory."""

import hashlib
import io
import json
import subprocess
import tarfile
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SERIES = ROOT / "patches/shared_relro/product/series"
REV = "d319f41bce39dbfc2e2c874c55216344dd337b2d"
FILES = (
    "elf/Makefile",
    "elf/dl-close.c",
    "elf/dl-fini.c",
    "elf/dl-load.c",
    "elf/dl-map-segments.h",
    "elf/dl-reloc.c",
    "elf/dl-tunables.list",
    "include/link.h",
)


def main():
    archive = subprocess.check_output(
        ["git", "--git-dir=temp/task1/tizen.git", "archive", REV, "--", *FILES]
    )
    patches = []
    with TemporaryDirectory(dir=ROOT / "temp/private/task23") as directory:
        work = Path(directory)
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(work, filter="data")
        subprocess.run(["git", "init", "-q"], cwd=work, check=True)
        tunables = work / "elf/dl-tunables.list"
        original = tunables.read_bytes()
        for entry in SERIES.read_text().splitlines():
            patch = (SERIES.parent / entry).resolve()
            for options in (["--check"], []):
                subprocess.run(["git", "apply", *options, patch], cwd=work, check=True)
            patches.append(
                dict(
                    file=patch.name,
                    sha256=hashlib.sha256(patch.read_bytes()).hexdigest(),
                )
            )
        assert original == tunables.read_bytes()
        impl = (work / "elf/dl-shared-relro.c").read_text()
        assert "_dl_sr_report (void)\n{\n  /*" in impl
        assert (
            "if (!configured)\n    return;" in impl.split("_dl_sr_report (void)", 1)[1]
        )
        assert "TUNABLE_GET" not in impl
        paths = sorted(
            str(p.relative_to(work))
            for p in work.rglob("*")
            if p.is_file() and ".git" not in p.relative_to(work).parts
        )
    record = dict(
        public_base=REV,
        patches=patches,
        files_checked=paths,
        stock_tunable_definitions=True,
        absent_policy_suppresses_counters=True,
        verification="ordered git apply and source assertions",
    )
    (HERE / "series.json").write_text(json.dumps(record, indent=2) + "\n")


if __name__ == "__main__":
    main()
