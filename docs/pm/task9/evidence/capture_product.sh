#!/bin/sh
# Run in private device scratch. Inputs are prepared from the archived image.
# Collected paths, process identities, maps and build strings stay private.
set -eu
grep '^BUILD_ID=' /etc/os-release > result/build
while read -r alias path; do
    if digest=$(sha256sum "$path"); then
        printf '%s %s\n' "$alias" "${digest%% *}"
    else
        printf '%s missing\n' "$alias"
    fi
done < images > result/digests
: > result/processes
for path in /proc/[0-9]*; do
    pid=${path##*/}
    exe=$(readlink "$path/exe") || continue
    parent=$(awk '/^PPid:/ {print $2}' "$path/status") || continue
    name=$(cat "$path/comm") || continue
    printf '%s\t%s\t%s\t%s\n' "$pid" "$parent" "$name" "$exe" >> result/processes
done
sort -n result/processes > result/sorted
awk 'NR==FNR {n++;next} {i=NR-FNR; if (FNR==int(1+k*(n-1)/14)) {print $1;k++}}' result/sorted result/sorted > result/sample
while read -r pid; do
    cp "/proc/$pid/maps" "result/sample-$pid" || :
done < result/sample
parent_name=$(cat parent)
awk -F '\t' -v name="$parent_name" '$3==name {print $1}' result/sorted > result/parents
while read -r parent; do
    awk -F '\t' -v parent="$parent" '$2==parent {print $1}' result/sorted
done < result/parents > result/children
while read -r pid; do
    readlink "/proc/$pid/exe" > "result/exe-$pid" || :
    cp "/proc/$pid/maps" "result/maps-$pid" || :
done < result/children
