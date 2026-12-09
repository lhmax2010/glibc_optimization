#!/bin/sh
# Run from a private per-session staging directory. Supply the product control
# assignment as argument 2 only for the stock-runtime experiment.
set -eu
unset GLIBC_TUNABLES MALLOC_MMAP_THRESHOLD_ MALLOC_TRIM_THRESHOLD_ MALLOC_ARENA_MAX
target=$1
control=${2-}
mkdir -p result
: > result/order.tsv
n=0
run_trial() {
    load=$1 group=$2 rep=$3
    mode=0 interval=1000 trim=0 stats=1 extra=
    case "$group" in
        1) mode=1 ;;
        6s) mode=6; interval=250 ;;
        6l) mode=6 ;;
        7l) mode=7 ;;
        trim) trim=1 ;;
        uncounted) mode=6; stats=0 ;;
    esac
    profile=$load
    if [ "$load" = shared ]; then profile=w3; extra=:glibc.malloc.arena_max=1; fi
    id=$load-$group-$rep
    n=$((n+1))
    rc=0
    if [ "$target" = reference ]; then
        tunables="glibc.malloc.eager_release=$mode:glibc.malloc.eager_stats=$stats:glibc.malloc.eager_release_interval_ms=$interval:glibc.malloc.eager_release_budget=1048576:glibc.malloc.eager_release_walk_pages=256$extra"
        env GLIBC_TUNABLES="$tunables" ./lib/ld-linux.so.3 --library-path ./lib ./alloc_bench --window "$profile" 15 "$trim" >"result/$id.json" 2>"result/$id.err" || rc=$?
    elif [ "$group" = disabled ]; then
        env "$control" ./alloc_bench --window "$profile" 15 0 >"result/$id.json" 2>"result/$id.err" || rc=$?
    else
        ./alloc_bench --window "$profile" 15 0 >"result/$id.json" 2>"result/$id.err" || rc=$?
    fi
    printf '%s\t%s\t%s\n' "$n" "$id" "$rc" >>result/order.tsv
}
if [ "$target" = reference ]; then
    for mode in 4 6 7; do
        for name in forward backward top align arenas; do
            tunables="glibc.malloc.eager_release=$mode:glibc.malloc.eager_stats=2:glibc.malloc.eager_release_interval_ms=1"
            env GLIBC_TUNABLES="$tunables" ./lib/ld-linux.so.3 --library-path ./lib ./bitmap "$name" >"result/bitmap-$mode-$name.xml" 2>"result/bitmap-$mode-$name.err"
        done
    done
fi
for rep in 1 2 3; do
    if [ "$target" = reference ]; then loads="idle tick w2 sparse w3 w4 shared observer"; else loads="idle w2 sparse observer"; fi
    index=0
    for load in $loads; do
        index=$((index+1))
        if [ "$target" = reference ]; then
            groups="0 1 6s 6l 7l"
            case "$load" in
                idle|tick) groups="$groups trim" ;;
                shared) groups="0 1 6l" ;;
                observer) groups=0 ;;
                w2) groups="$groups uncounted" ;;
            esac
        else
            groups="default disabled"
        fi
        set -- $groups
        rotate=$(((rep+index-2)%$#))
        while [ "$rotate" -gt 0 ]; do first=$1; shift; set -- "$@" "$first"; rotate=$((rotate-1)); done
        for group do run_trial "$load" "$group" "$rep"; done
    done
done
echo MATRIX_COMPLETE
