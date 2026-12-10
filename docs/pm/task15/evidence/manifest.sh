# Sourced by the stock backup and restoration checks.
manifest() (
    cd "$1"
    while IFS= read -r f; do
        if [ -L "$f" ]; then
            printf 'L %s ' "$f"; readlink -n "$f" | sha256sum
        elif [ -f "$f" ]; then
            printf 'F '; sha256sum "$f"
        elif [ -d "$f" ]; then
            printf 'D %s %s\n' "$(stat -c '%a:%u:%g' "$f")" "$f"
        else exit 12; fi
    done < /var/lib/glibc-trial/existing.paths
)

same_file() {
    left=$(sha256sum "$1") || return 1
    right=$(sha256sum "$2") || return 1
    test "${left%% *}" = "${right%% *}"
}
