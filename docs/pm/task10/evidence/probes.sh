#!/bin/bash
set -eu
work=$PWD/temp/private/task10
src=$PWD/docs/pm/task10/evidence
root=$PWD/temp/task3d/gbs-clang/local/BUILD-ROOTS/scratch.armv7l.0
for v in c0 c3; do
  lib=$work/$v/build/src
  "$work/c0/cxx" "$src/render.cpp" -I"$work/src/src/bindings/capi" -L"$lib" -Wl,-rpath-link,"$work/deps/usr/lib" -lthorvg -o "$work/render"
  qemu-arm-static -L "$root" -E LD_LIBRARY_PATH="$lib:$work/deps/usr/lib" "$work/render"
done
for arch in armv7l-tizen-linux-gnueabi aarch64-linux-gnu; do
  for mode in SWITCH ARRAY; do
    stem=$work/$arch-$mode
    cmd=(bwrap --tmpfs / --bind "$PWD" "$PWD" --ro-bind "$root/usr" /usr --ro-bind "$root/lib" /lib --ro-bind "$root/emul" /emul --tmpfs /tmp --dev /dev --proc /proc /emul/usr/bin/clang --target="$arch" -O2 -fPIC -D"$mode")
    "${cmd[@]}" -S -emit-llvm "$src/lookup.c" -o "$stem.ll"
    "${cmd[@]}" -B/emul/usr/bin -fuse-ld=lld -shared -nostdlib "$src/lookup.c" -o "$stem.so"
    echo "$arch $mode"; rg 'call.*llvm.load.relative' "$stem.ll" || true
    readelf -rW "$stem.so"
  done
done
