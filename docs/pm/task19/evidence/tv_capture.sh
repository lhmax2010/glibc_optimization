#!/bin/sh
# Stream a private snapshot. Run with the approved read privileges on the TV.
set -eu
export LC_ALL=C
counters() {
    printf 'COUNTERS %s\n' "$1"
    sed -n '/^cpu /p' /proc/stat
    awk '$1=="pgfault" || $1=="pgmajfault" {print $1, $2}' /proc/vmstat
    printf 'UPTIME '
    cat /proc/uptime
}
start_time() {
    # Strip the parenthesized comm field, which can contain spaces and ")".
    sed 's/.*) //' "$1/stat" 2>/dev/null | cut -d' ' -f20
}
printf 'BEGIN\n'
printf 'BOOT '
cat /proc/sys/kernel/random/boot_id
counters before
attempted=0
readable=0
for proc in /proc/[0-9]*; do
    pid=${proc##*/}
    attempted=$((attempted+1))
    before=$(start_time "$proc")
    if [ -z "$before" ]; then continue; fi
    if values=$(awk '
        $1=="Rss:"           {rss+=$2; maps++}
        $1=="Pss:"           {pss+=$2; apportioned++}
        $1=="Private_Dirty:" {dirty+=$2; private_fields++}
        END {
            if (maps!=apportioned || maps!=private_fields) exit 2
            printf "%d %d %d %d\n", maps, rss, pss, dirty
        }' "$proc/smaps" 2>/dev/null); then
        after=$(start_time "$proc")
        if [ "$before" = "$after" ]; then
            readable=$((readable+1))
            printf 'PROCESS %s %s %s\n' "$pid" "$before" "$values"
        fi
    fi
done
counters after
printf 'COVERAGE %s %s\nEND\n' "$attempted" "$readable"
