#!/bin/sh
# Supplement the standard bitmap fixture with a larger top and immediate
# budget pressure. These parameters apply only to the coherence controls.
set -eu
for mode in 6 7; do
    for name in backward top; do
        t="glibc.malloc.eager_release=$mode:glibc.malloc.eager_stats=2:glibc.malloc.eager_release_interval_ms=1:glibc.malloc.eager_release_budget=0:glibc.malloc.top_pad=262144"
        env GLIBC_TUNABLES="$t" ./lib/ld-linux.so.3 --library-path ./lib ./bitmap "$name" >"result/control-$mode-$name.xml" 2>"result/control-$mode-$name.err"
    done
done
