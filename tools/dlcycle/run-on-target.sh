#!/bin/sh
set -eu
if [ "$#" -lt 5 ]; then
    echo "usage: sh run-on-target.sh WORK_PARENT OUTPUT_DIR SIGNED_HARNESS INTENT MODULE [harness options]" >&2
    exit 2
fi
parent=$1
output=$2
harness=$3
intent=$4
module=$5
shift 5
case "$parent" in /*) ;; *) exit 2 ;; esac
case "$output" in /*) ;; *) exit 2 ;; esac
case "$harness" in /*) ;; *) exit 2 ;; esac
bare=0
for arg do
    [ "$arg" != "-N" ] || bare=1
done
case "$module" in
    /*) test "$bare" -eq 0 ;;
    ""|*/*) exit 2 ;;
    *) test "$bare" -eq 1 ;;
esac
test "$(uname -m)" = armv7l
umask 077
mkdir "$output"
scratch=$(mktemp -d "$parent/dlcycle.XXXXXXXX")
cleanup() {
    find "$scratch" -depth -delete
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM
status=0
"$harness" -n 10 -w 3 "$@" -x "$scratch" -- "$intent" "$module" \
    >"$output/cycles.tsv" 2>"$output/loader-and-summary.log" || status=$?
for xml in "$scratch"/*.xml; do
    [ -f "$xml" ] || continue
    cp "$xml" "$output/"
done
# Preserve row-to-XML correspondence after deleting scratch.
awk -F '\t' 'BEGIN { OFS = FS } NR == 1 {
    for (i = 1; i <= NF; ++i) if ($i == "M_xml") xml = i
    if (!xml) exit 2
} NR > 1 && $xml != "" { sub(/.*\//, "", $xml) } { print }' \
    "$output/cycles.tsv" > "$output/cycles.final"
mv "$output/cycles.final" "$output/cycles.tsv"
exit "$status"
