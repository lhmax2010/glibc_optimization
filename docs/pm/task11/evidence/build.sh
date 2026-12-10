#!/bin/bash
# Run from the repository root, with an isolated checkout at the specified revision.
set -eu
: "${HOST_GBS_LOCK:?}" "${SRC:?}" "${STAGE:?}" "${GBS_ROOT:?}" "${GBS_LAUNCHER:?}" "${GBS_CONFIG:?}"
repo=$PWD
mkdir -p "$STAGE/lib" "$STAGE/gbs-tmp"
exec 9>>"$HOST_GBS_LOCK"
flock -x 9
export TMPDIR="$STAGE/gbs-tmp" GLIBC_TASK3_GBS_TMP="$STAGE/gbs-tmp"
if [[ ${1:-all} == all ]]; then
    cd "$SRC"
    /usr/bin/python3 "$GBS_LAUNCHER" -c "$GBS_CONFIG" build -A armv7l -B "$GBS_ROOT" \
        --threads 1 --define '_smp_mflags -j4' --include-all --overwrite
    cd "$repo"
fi
root="$GBS_ROOT/local/BUILD-ROOTS/scratch.armv7l.0"
build="$root/home/abuild/rpmbuild/BUILD/glibc-2.40/build"
cp "$build/elf/ld.so" "$STAGE/lib/ld-linux.so.3"
cp "$build/libc.so" "$STAGE/lib/libc.so.6"
chmod 755 "$STAGE/lib/ld-linux.so.3" "$STAGE/lib/libc.so.6"
cc=(bwrap --tmpfs / --bind "$repo" "$repo" --ro-bind "$root/usr" /usr --ro-bind "$root/lib" /lib
    --ro-bind "$root/emul" /emul --tmpfs /tmp --proc /proc --dev /dev /emul/usr/bin/armv7l-tizen-linux-gnueabi-gcc
    -B/usr/lib/gcc/armv7l-tizen-linux-gnueabi/14.2.0/ -O2 -Wall -Wextra -Werror)
e=$repo/docs/pm/task11/evidence
"${cc[@]}" -shared -fPIC -Wl,-z,relro,-z,now,--build-id,-soname,libsr_fixture.so "$e/fixture.c" -o "$STAGE/lib/libsr_fixture.so"
"${cc[@]}" -Wl,-z,relro,-z,now,--build-id "$e/measure.c" -ldl -o "$STAGE/measure"
"${cc[@]}" -fPIC -DFIXTURE_CLIENT -Wl,-z,relro,-z,now,--build-id "$e/measure.c" -L"$STAGE/lib" -lsr_fixture -ldl -o "$STAGE/fixture-client"
bwrap --tmpfs / --bind "$repo" "$repo" --ro-bind "$root/usr" /usr --ro-bind "$root/lib" /lib \
    --ro-bind "$root/emul" /emul --tmpfs /tmp --dev /dev /emul/usr/bin/strip --strip-debug \
    "$STAGE/lib/ld-linux.so.3" "$STAGE/lib/libc.so.6"
cp "$e/campaign.sh" "$STAGE/"
