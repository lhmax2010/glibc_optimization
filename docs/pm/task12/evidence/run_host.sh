#!/bin/bash
# GBS_ROOT is the completed reference build root used for the new loader.
# Run after GBS exits. V1 is the untouched Task 11 staging directory.
set -eu
: "${GBS_ROOT:?}" "${HOST_GBS_LOCK:?}" "${V1:?}" "${V2:?}" "${PRIVATE_ELF:?}" "${REFERENCE_SONAME:?}" "${RESULT:?}"
exec 9>>"$HOST_GBS_LOCK"
flock -x 9
repo=$PWD
root="$GBS_ROOT/local/BUILD-ROOTS/scratch.armv7l.0"
build="$root/home/abuild/rpmbuild/BUILD/glibc-2.40/build"
mkdir -p "$V2/lib"
cp "$build/elf/ld.so" "$V2/lib/ld-linux.so.3"
cp "$build/libc.so" "$V2/lib/libc.so.6"
cp "$V1/lib/libsr_fixture.so" "$V2/lib/"
cp "$V1/fixture-client" "$V1/measure" "$V2/"
bwrap --tmpfs / --bind "$repo" "$repo" --ro-bind "$root/usr" /usr --ro-bind "$root/lib" /lib \
      --ro-bind "$root/emul" /emul --tmpfs /tmp --proc /proc --dev /dev \
      /emul/usr/bin/armv7l-tizen-linux-gnueabi-gcc -B/usr/lib/gcc/armv7l-tizen-linux-gnueabi/14.2.0/ \
      -O2 -Wall -Wextra -Werror docs/pm/task12/evidence/as_limit.c -o "$V2/as-limit"
cc -O2 -Wall -Wextra -Werror docs/pm/task12/evidence/as_limit.c -o "$V2/as-limit-native"
python3 docs/pm/task12/evidence/host.py --v1 "$V1" --v2 "$V2" --reference "$PRIVATE_ELF" \
        --soname "$REFERENCE_SONAME" --scratch "$V2/controls" --sysroot "$root" --output "$RESULT"
