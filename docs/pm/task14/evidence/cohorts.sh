#!/bin/sh
# Execute as the unprivileged test user in a disposable private directory.
set -eu
umask 077
soname=$1
base=$PWD
mkdir results
run() (
    variant=$1 n=$2 rep=$3 enabled=$4 mode=$5 cache=$6
    name=$variant-$n-$rep-$enabled-$mode
    cd "$base/$variant"
    if [ "$mode" = simultaneous ]; then export SR_COHORT_BARRIER=1; else unset SR_COHORT_BARRIER; fi
    unset SR_PHASE_CLOCK
    if [ "$mode" = normal ]; then export SR_PHASE_CLOCK=1; fi
    ./measure batch reference "$soname" "$enabled" "$cache" "$n" 2 > "$base/results/$name.json"
    awk '/SR14 record_us=/{print FILENAME, substr($0, index($0,"SR14"))}' debug.* > "$base/results/$name.times"
    rm -f debug.*
)
for rep in 1 2 3; do
    for n in 1 10 30; do
        variants='profile optimized'
        flags='0 1'
        if [ "$rep" = 2 ]; then variants='optimized profile'; flags='1 0'; fi
        for v in $variants; do
            cache="$base/$v/cache-$n-$rep"
            mkdir "$cache"
            for e in $flags; do run "$v" "$n" "$rep" "$e" normal "$cache"; done
        done
    done
    for n in 1 10 30; do
        cache="$base/optimized/unprofiled-$n-$rep"
        mkdir "$cache"
        for e in $flags; do run optimized "$n" "$rep" "$e" unprofiled "$cache"; done
    done
    run optimized 30 "$rep" 0 simultaneous "$base/absent"
done
cache="$base/optimized/cache-1-3"
cd "$base/optimized"
run optimized 1 0 1 missing "$base/absent"
./measure flip "$cache/$soname.image"
run optimized 1 0 1 corrupt "$cache"
./measure flip "$cache/$soname.image"
./measure flip "$cache/$soname.record"
run optimized 1 0 1 boot "$cache"
