"""Record build input identity, compiler versions and the executed probe outputs."""

import hashlib
import platform
import subprocess
from inventory import *


def version(*cmd):
    return subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT).splitlines()[0]


def digest(p):
    with p.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    root = Path("temp/task3d/gbs-clang/local/BUILD-ROOTS/scratch.armv7l.0").resolve()
    wrap = [
        "bwrap",
        "--tmpfs",
        "/",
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
    ]
    log = (work / "probes.log").read_text()
    assert log.splitlines()[:2] == ["256/256 pixels correct"] * 2
    probes = []
    for arch in ("armv7l-tizen-linux-gnueabi", "aarch64-linux-gnu"):
        for mode in ("SWITCH", "ARRAY"):
            stem = work / (arch + "-" + mode)
            ir = stem.with_suffix(".ll").read_text()
            rel = subprocess.check_output(["readelf", "-Wr", stem.with_suffix(".so")], text=True)
            probes.append(
                dict(
                    arch=arch.split("-")[0],
                    case=mode,
                    IR_operations=[
                        line.strip()
                        for line in ir.splitlines()
                        if " = getelementptr " in line
                        or " = load ptr" in line
                        or "call ptr @llvm.load.relative" in line
                    ],
                    relative_IR_calls=ir.count("call ptr @llvm.load.relative"),
                    relative_relocations=rel.count("R_ARM_RELATIVE") + rel.count("R_AARCH64_RELATIVE"),
                    all_relocations=sum(" R_" in l for l in rel.splitlines()),
                )
            )
    rejected = subprocess.run(
        [
            work / "g0/cxx",
            "-x",
            "c++",
            "-fexperimental-relative-c++-abi-vtables",
            "-fsyntax-only",
            "/dev/null",
        ],
        capture_output=True,
        text=True,
    )
    assert rejected.returncode and "unrecognized command-line option" in rejected.stderr
    receipt = dict(
        gcc_relative_vtable_flag="rejected as unrecognized",
        pixels={"c0": 256, "c3": 256},
        probes=probes,
        source_rpm=digest(work / "dist/thorvg.rpm"),
        source_tar=digest(next((work / "dist").glob("*.tar*"))),
        python=platform.python_version(),
        clang=version(work / "c0/cxx", "--version"),
        gcc="14.2.0",
        lld=version(*wrap, "/emul/usr/bin/ld.lld", "--version"),
        gnu_ld="2.43",
        readelf=version("readelf", "--version"),
        qemu=version("qemu-arm-static", "--version"),
        ninja=version(work / "tools/bin/ninja", "--version"),
        meson="1.12.1",
        pyelftools="0.32",
        catalogs={p.name: digest(p) for p in work.glob("*.gz")},
        build_output={
            v: digest(next((work / v / "build/src").glob("libthorvg.so.*.*.*")))
            for v in ("c0", "c1", "c2", "c3", "g0")
        },
    )
    save(out / "receipt.json", receipt)


if __name__ == "__main__":
    main()
