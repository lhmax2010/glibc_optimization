"""Stage the reference package's codec SDKs outside the original build root."""

import subprocess
from inventory import *
from references import extract

packages = load(work / "packages.json")
deps = work / "deps"
deps.mkdir(exist_ok=True)
for p in packages:
    if p["name"] not in (
        "libpng",
        "libpng-devel",
        "libjpeg",
        "libjpeg-devel",
        "libjpeg-turbo",
        "zlib",
        "zlib-devel",
        "thorvg",
    ):
        continue
    stage = work / "rpm" / p["sha"]
    extract(p["url"], stage, p["sha"])
    if p["name"] != "thorvg":
        subprocess.run(["cp", "-a", str(stage / "usr"), deps], check=True)
    else:
        image = next(x for x in stage.rglob("libthorvg.so.*") if not x.is_symlink())
        e = inspect(image)
        save(work / "reference-thorvg.json", dict(needed=e["needed"], size=e["size"], data=e["sizes"]))
