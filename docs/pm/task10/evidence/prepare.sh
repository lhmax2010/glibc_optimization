#!/bin/bash
set -eu
work=$PWD/temp/private/task10
mkdir -p "$work"/{dist,src,tools}
cd "$work/dist"
curl -fsSL --retry 2 -o thorvg.rpm https://download.tizen.org/snapshots/TIZEN/Tizen/Tizen-Unified/reference/repos/standard/source/thorvg-1.0.0-1.src.rpm
rpm2cpio thorvg.rpm | cpio -idm --quiet
tar -xf thorvg-1.0.0.tar.gz --strip-components=1 -C "$work/src"
python3 -m pip install --no-cache-dir --disable-pip-version-check --target "$work/tools" meson==1.12.1 ninja==1.13.2
