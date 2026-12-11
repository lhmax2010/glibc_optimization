#!/bin/sh
# Run only from the dedicated experimental unit under its administrative label.
set -eu
export LC_ALL=C
cd /var/lib/glibc-trial
. ./manifest.sh
parent=/run/shared-relro
pending=/run/shared-relro.preparing
test ! -e "$parent" && test ! -L "$parent"
test ! -e "$pending" && test ! -L "$pending"
canonical() { awk 'NF==3 {print $1, $2, $3}' /sys/fs/smackfs/load2 | sort -u; }
canonical > policy-before-addition
# Boot-time rules may still be loading. Check the transaction against the
# immediate before image, and the initialized policy again from the host.
awk '($1 ~ /^SR18\./ || $2 ~ /^SR18\./) { collision=1 } END {exit collision}' policy-before-addition
sort -u policy-before-addition smack-additions > policy-boot-expected
# Provision on tmpfs. The parent remains unsearchable until all labels are set.
mkdir -m 700 "$pending"
while read -r uid gid key object; do
    test "$object" = "SR18.$key"
    dir="$pending/$key"
    mkdir -m 700 "$dir"
    chown "$uid:$gid" "$dir"
    chsmack -a "$object" -t "$dir"
done <smack-domains
while IFS= read -r rule; do
    printf '%s\n' "$rule" >/sys/fs/smackfs/load2
done <smack-additions
canonical > policy-with-additions
same_file policy-boot-expected policy-with-additions
chsmack -a _ "$pending"
chmod 711 "$pending"
mv -T "$pending" "$parent"
