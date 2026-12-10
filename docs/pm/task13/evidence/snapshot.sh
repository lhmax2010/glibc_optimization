# Expand the process list once. An exited process retains its read status.
for task in /proc/[0-9]*; do
    pid=${task##*/}
    echo "%BEGIN $pid status"
    sed -n '/^Name:/p;/^PPid:/p;/^Uid:/p' "$task/status" 2>/dev/null
    echo "%END $pid status $?"
    echo "%BEGIN $pid smaps"
    cat "$task/smaps" 2>/dev/null
    echo "%END $pid smaps $?"
done
echo %END_SNAPSHOT
