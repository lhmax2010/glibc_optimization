#!/bin/sh
# Execute within a new private scratch directory as the benchmark owner.
set -eu
umask 077
crypto=$1
mkdir trials
index=0
run() {
    workload=$1 mode=$2 count=$3 replicate=$4 kind=$5 cache=$6
    case "$workload" in fixture) soname=libsr_fixture.so;; reference) soname=$crypto;; *) exit 1;; esac
    index=$((index+1))
    id=$(printf '%03d' "$index")
    printf '%s %s %s %s %s %s\n' "$id" "$workload" "$mode" "$count" "$replicate" "$kind" >>order
    test ! -e STOP || exit 1
    if ./measure batch "$workload" "$soname" "$mode" "$cache" "$count" 20 >"trials/$id.tmp"; then
        mv "trials/$id.tmp" "trials/$id.json"
        if [ "$workload" = reference ] && [ "$mode" = 1 ] && [ ! -e reference.sha256 ]; then
            ./measure record-sha256 "$cache/$soname.record" >reference.sha256
        fi
    else
        printf 'ERROR %s\n' "$id" >done
        exit 1
    fi
}
# Alternate treatment order and rotate workload and fanout between replicates.
for rep in 1 2 3; do
    case $rep in 1) counts='1 10 30';; 2) counts='10 30 1';; 3) counts='30 1 10';; esac
    offset=0
    for n in $counts; do
        if [ $(((rep+offset)%2)) -eq 1 ]; then works='fixture reference'; else works='reference fixture'; fi
        for work in $works; do
            if [ $(((rep+offset)%2)) -eq 1 ]; then modes='0 1'; else modes='1 0'; fi
            for mode in $modes; do
                cache="$PWD/c-$rep-$n-$work-$mode"
                mkdir -m 700 "$cache"
                run "$work" "$mode" "$n" "$rep" main "$cache"
            done
            offset=$((offset+1))
        done
        offset=$((offset+1))
    done
done
cache="$PWD/missing"
mkdir -m 700 "$cache"
rmdir "$cache"
run fixture 1 1 1 missing-dir "$cache"
for what in image record; do
    cache="$PWD/fault-$what"
    mkdir -m 700 "$cache"
    run fixture 1 1 1 "seed-$what" "$cache"
    f="$cache/libsr_fixture.so.$what"
    ./measure flip "$f"
    run fixture 1 1 1 "changed-$what" "$cache"
    # A genuine address collision can short-circuit an image-integrity check.
    # Keep that observation and retry with fresh independent execs.
    if [ "$what" = image ]; then
        retry=0
        while grep -q '"reason":"hint-miss"' "trials/$id.json" && [ "$retry" -lt 4 ]; do
            retry=$((retry+1))
            run fixture 1 1 "$retry" changed-image-retry "$cache"
        done
    fi
done
echo COMPLETE >done
