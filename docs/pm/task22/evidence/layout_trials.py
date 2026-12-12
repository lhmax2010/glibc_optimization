"""Relink an existing Task 10 c0 Meson target with unchanged input objects."""

import argparse
import json
import shlex
import subprocess
from pathlib import Path
from elf_metrics import measure


def run(build, work, gcc):
    build = build.resolve()
    work = work.resolve()
    work.mkdir(exist_ok=True)
    line = subprocess.check_output(
        ["ninja", "-C", build, "-t", "commands", "src/libthorvg.so.1.1.0"], text=True
    ).splitlines()[-1]
    args = shlex.split(line)
    index = args.index("-o") + 1
    trials = {
        "c0": [],
        "4K maximum page": ["-Wl,-z,max-page-size=4096"],
        "separate load segments": ["-Wl,-z,separate-loadable-segments"],
        "4K separate load segments": [
            "-Wl,-z,max-page-size=4096,-z,separate-loadable-segments"
        ],
        "eager binding": ["-Wl,-z,now"],
    }
    result = {"g0": measure(gcc)}
    for name, opts in trials.items():
        elf = work / (name + ".so")
        args[index] = str(elf)
        subprocess.run(args + opts, cwd=build, check=True)
        result[name] = measure(elf)
    Path(__file__).with_name("layout.json").write_text(
        json.dumps(result, indent=1) + "\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for name in ("build", "work", "gcc"):
        parser.add_argument(name, type=Path)
    run(**vars(parser.parse_args()))
