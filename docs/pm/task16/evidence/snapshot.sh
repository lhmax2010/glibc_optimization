# Keep credentials and smaps in one PID sweep. Discard unstable identities on the host.
for task in /proc/[0-9]*; do
    pid=${task##*/}
    echo "%BEGIN $pid status"
    sed -n '/^Name:/p;/^Uid:/p;/^Gid:/p;/^CapInh:/p;/^CapPrm:/p;/^CapEff:/p' "$task/status" 2>/dev/null
    printf 'Label: '; tr -d '\000\n' <"$task/attr/current" 2>/dev/null; echo
    printf 'Start: '; sed 's/.*) //' "$task/stat" 2>/dev/null | cut -d' ' -f20
    # The platform is ARM32. Each auxv entry is two native 32-bit words.
    printf 'Secure: '; od -An -v -tu4 -w8 "$task/auxv" 2>/dev/null | awk '$1==23 {print $2; found=1} END {if (!found) print "unknown"}'
    echo "%END $pid status 0"
    echo "%BEGIN $pid smaps"
    cat "$task/smaps" 2>/dev/null
    echo "%END $pid smaps $?"
    printf 'After %s ' "$pid"; sed 's/.*) //' "$task/stat" 2>/dev/null | cut -d' ' -f20
    echo
done
echo %END_SNAPSHOT
