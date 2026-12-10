#!/bin/sh
# Baseline, producer, then fresh execs at increasing RLIMIT_AS headroom.
set -eu
soname=$1
span=$2
mkdir -m 700 limits limits/cache
GLIBC_TUNABLES="glibc.rtld.shared_relro=1:glibc.rtld.shared_relro_dir=$PWD/limits/cache:glibc.rtld.shared_relro_list=$soname"
export GLIBC_TUNABLES LD_DEBUG=statistics
run() {
    rc=0
    ./lib/ld-linux.so.3 --library-path ./lib ./limited-dlopen "$soname" "$1" >"limits/$2.json" 2>"limits/$2.err" || rc=$?
    printf '%s %s %s\n' "$2" "$1" "$rc" >>limits/order
    return "$rc"
}
run 65536 seed
# Sweep within one DSO span of the load threshold. The cache view needs
# additional address space after the library itself has mapped.
n=$((span-512))
[ "$n" -gt 0 ] || n=16
while [ "$n" -le $((span+2048)) ]; do
    run "$n" "$n" || :
    n=$((n+32))
done
