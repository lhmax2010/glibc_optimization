"""Resolve public package families and SONAMEs in the two reference catalogs."""

import gzip
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

work = Path("temp/private/task10")
packages = []
archived = "--archive" in sys.argv
names = (
    [
        f"Tizen-{release}/Tizen-{release}-{flavor}"
        for release in ("10.0", "9.0")
        for flavor in ("Base", "Unified")
    ]
    if archived
    else ["Tizen/Tizen-Base", "Tizen/Tizen-Unified"]
)
for name in names:
    base = f"https://download.tizen.org/snapshots/TIZEN/{name}/reference/repos/standard/packages/"
    repomd = ET.fromstring(subprocess.check_output(["curl", "-fsSL", base + "repodata/repomd.xml"]))
    href = repomd.find("{*}data[@type='primary']/{*}location").get("href")
    target = work / (name.split("/")[-1] + ".gz")
    subprocess.run(["curl", "-fsSL", "--retry", "2", base + href, "-o", target], check=True)
    with gzip.open(target) as stream:
        for _, node in ET.iterparse(stream):
            if node.tag.split("}")[-1] != "package":
                continue
            if node.findtext("{*}arch") == "armv7l":
                fmt = node.find("{*}format")
                packages.append(
                    dict(
                        name=node.findtext("{*}name"),
                        src=fmt.findtext("{*}sourcerpm"),
                        url=base + node.find("{*}location").get("href"),
                        sha=node.findtext("{*}checksum"),
                        provides=[
                            e.get("name")
                            for e in fmt.findall("{*}provides/{*}entry")
                            if ".so" in e.get("name")
                        ],
                    )
                )
            node.clear()
(work / ("older-packages.json" if archived else "packages.json")).write_text(json.dumps(packages))
