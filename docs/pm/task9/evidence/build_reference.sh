#!/bin/sh
# Set paths to the reference GBS configuration, patched source checkout,
# workspace build roots and the shared-host lock before invoking this script.
set -eu
: "${HOST_GBS_LOCK:?}" "${REFERENCE_GBS_CONFIG:?}" "${GBS_ROOT:?}"
: "${PATCHED_SOURCE:?}" "${GBS_LAUNCHER:?}" "${ARMV7L_ROOT:?}" "${STAGE:?}"
repo=$(pwd)
mkdir -p "$STAGE/lib" "$STAGE/gbs-tmp"
export TMPDIR="$STAGE/gbs-tmp" GLIBC_TASK3_GBS_TMP="$STAGE/gbs-tmp"
(
    flock -x 9
    cd "$PATCHED_SOURCE"
    nice -n 10 /usr/bin/python3 "$GBS_LAUNCHER" -c "$REFERENCE_GBS_CONFIG" build \
        -A armv7l -B "$GBS_ROOT" --threads 1 --define '_smp_mflags -j4' \
        --include-all --overwrite
    cd "$repo"
    make -C tools/alloc_bench armv7l ARMV7L_ROOT="$ARMV7L_ROOT"
    make -C tools/alloc_bench armv7l ARMV7L_ROOT="$ARMV7L_ROOT" \
        SRC="$repo/docs/pm/task9/evidence/bitmap_test.c" ARMV7L_BIN="$STAGE/bitmap" \
        ARMV7L_BUILD_BIN="$STAGE/bitmap.arm" COMMON_CFLAGS='-std=c99 -O2 -g -Wall -Wextra -Werror'
    build="$GBS_ROOT/local/BUILD-ROOTS/scratch.armv7l.0/home/abuild/rpmbuild/BUILD/glibc-2.40/build"
    cp "$build/libc.so" "$STAGE/lib/libc.so.6"
    cp "$build/elf/ld.so" "$STAGE/lib/ld-linux.so.3"
    cp tools/alloc_bench/alloc_bench.armv7l "$STAGE/alloc_bench"
    chmod 755 "$STAGE/lib/libc.so.6" "$STAGE/lib/ld-linux.so.3"
    readelf --version-info "$STAGE/alloc_bench"
) 9>>"$HOST_GBS_LOCK"
