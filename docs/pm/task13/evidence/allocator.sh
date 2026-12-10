#!/bin/sh
# Run in the private test directory. Only the product run reads the private
# environment assignment. Collect matched observer windows for Task 9 ratios.
set -eu
unset GLIBC_TUNABLES MALLOC_MMAP_THRESHOLD_ MALLOC_TRIM_THRESHOLD_ MALLOC_ARENA_MAX
mkdir -p result
index=0
for rep in 1 2 3; do
    for load in idle w2 sparse observer; do
        if [ "$rep" = 2 ]; then groups="disabled default"; else groups="default disabled"; fi
        for group in $groups; do
            index=$((index+1))
            id=$load-$group-$rep
            rc=0
            (
                if [ "$group" = disabled ]; then export "$(cat private-control)"; fi
                exec ./product/ld-linux.so.3 --library-path ./product ./alloc_bench --window "$load" 15 0
            ) >"result/$id.json" 2>"result/$id.err" || rc=$?
            printf '%s\t%s\t%s\n' "$index" "$id" "$rc" >>result/order.tsv
        done
    done
done
