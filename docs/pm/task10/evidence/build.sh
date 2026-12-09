#!/bin/bash
# Invoke under the shared host lock, from the workspace root.
set -eu
work=$PWD/temp/private/task10
mkdir -p "$work/tmp"
export TMPDIR="$work/tmp"
export PATH="$work/tools/bin:$PATH" PYTHONPATH="$work/tools"
for v in "$@"; do
  tool=clang; driver=clang++; flags="-target armv7l-tizen-linux-gnueabi -resource-dir /usr/lib/clang/22 --gcc-toolchain=/usr -fuse-ld=lld -Qunused-arguments"
  if [[ $v == g0 ]]; then tool=gcc; driver=armv7l-tizen-linux-gnueabi-g++; flags="-B/usr/lib/gcc/armv7l-tizen-linux-gnueabi/14.2.0/ -I/usr/lib/gcc/armv7l-tizen-linux-gnueabi/14.2.0/include/c++ -I/usr/lib/gcc/armv7l-tizen-linux-gnueabi/14.2.0/include/c++/armv7l-tizen-linux-gnueabi"; fi
  root=$PWD/temp/task3d/gbs-$tool/local/BUILD-ROOTS/scratch.armv7l.0
  dir=$work/$v
  mkdir -p "$dir"
  cat > "$dir/cxx" <<WRAP
#!/bin/sh
exec bwrap --tmpfs / --bind "$PWD" "$PWD" --ro-bind "$root/usr" /usr --ro-bind "$root/lib" /lib --ro-bind "$root/emul" /emul --tmpfs /tmp --dev /dev --proc /proc /emul/usr/bin/$driver $flags -isystem "$work/deps/usr/include" -B/emul/usr/bin/ -march=armv7-a -mfpu=neon -mfloat-abi=softfp "\$@"
WRAP
  chmod +x "$dir/cxx"
  cat > "$dir/pkgconf" <<WRAP
#!/bin/sh
export PKG_CONFIG_SYSROOT_DIR="$work/deps" PKG_CONFIG_LIBDIR="$work/deps/usr/lib/pkgconfig"
exec qemu-arm-static -L "$root" "$root/usr/bin/pkg-config" "\$@"
WRAP
  chmod +x "$dir/pkgconf"
  args=()
  case $v in c1|c3) args+=("-fexperimental-relative-c++-abi-vtables");; esac
  case $v in c2|c3) args+=("-flto" "-fvisibility-inlines-hidden");; esac
  arglist=$(python3 -c 'import sys; print(repr(sys.argv[1:]))' "${args[@]}")
  cat > "$dir/cross" <<CROSS
[binaries]
cpp = '$dir/cxx'
ar = 'ar'
strip = 'strip'
pkg-config = '$dir/pkgconf'
[host_machine]
system = 'linux'
cpu_family = 'arm'
cpu = 'armv7'
endian = 'little'
[properties]
needs_exe_wrapper = true
[built-in options]
cpp_args = $arglist
cpp_link_args = $arglist + ['-Wl,-z,relro', '-L$work/deps/usr/lib']
CROSS
  refresh=()
  if [[ -f "$dir/build/meson-private/coredata.dat" ]]; then refresh=(--wipe); fi
  meson setup "${refresh[@]}" "$dir/build" "$work/src" --cross-file "$dir/cross" --prefix /usr --libdir /usr/lib
  meson compile -C "$dir/build" -j 3
done
