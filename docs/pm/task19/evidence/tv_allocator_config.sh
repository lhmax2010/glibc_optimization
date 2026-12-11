#!/bin/sh
# Requires a future board authorization. Keeps one private rollback directory.
set -eu
set -f
umask 077
export LC_ALL=C
dropin=99-allocator-ab-trial.conf
unit_root=/etc/systemd/system

fail() { printf '%s\n' "$*" >&2; exit 1; }
property() {
    line=$(systemctl --no-pager show --all --property="$2" -- "$1") || return 1
    case "$line" in "$2="*) printf '%s\n' "${line#*=}";; *) return 1;; esac
}
boot_id() { cat /proc/sys/kernel/random/boot_id; }
valid_unit() { printf '%s\n' "$1" | grep -Eq '^[a-zA-Z0-9_.:@-]+\.service$'; }
validate_tunables() {
    printf '%s\n' "$1" | grep -Eq '^([a-zA-Z0-9_.-]+=[a-zA-Z0-9_.+/-]*(:[a-zA-Z0-9_.-]+=[a-zA-Z0-9_.+/-]*)*)?$'
}
environment() {
    pid=$(property "$1" MainPID)
    case $pid in ''|*[!0-9]*|0) fail 'selected service has no live main process';; esac
    # Read before piping so an inaccessible or vanished process fails the check.
    tr '\000' '\n' <"/proc/$pid/environ" >"$state/environment.tmp" || return 1
    awk '/^GLIBC_TUNABLES=/ {print; n++} END {if (n>1) exit 1}' "$state/environment.tmp" || return 1
    rm -f "$state/environment.tmp"
    test "$(property "$1" MainPID)" = "$pid"
}
target() { printf '%s/%s.d/%s\n' "$unit_root" "$1" "$dropin"; }
verify_sources() {
    while IFS= read -r unit; do
        sha256sum -c "$state/$unit/sources.sha256" >/dev/null
    done < "$state/units"
}
restore_files() {
    # Refuse to remove any file that diverged from this experiment's contents.
    while IFS= read -r unit; do
        file=$(target "$unit")
        if [ -e "$file" ] || [ -L "$file" ]; then
            test -f "$file" && test ! -L "$file" || fail 'trial path changed type'
            test "$(sha256sum "$file" | cut -d' ' -f1)" = "$(cat "$state/$unit/dropin.digest")" ||
                fail 'trial drop-in changed externally'
        fi
    done < "$state/units"
    while IFS= read -r unit; do
        file=$(target "$unit")
        rm -f -- "$file"
        test ! -e "$file"
        test ! -L "$file"
        if [ -f "$state/$unit/directory-created" ]; then rmdir -- "${file%/*}" 2>/dev/null || :; fi
    done < "$state/units"
    systemctl daemon-reload
}

if [ "$#" -lt 2 ]; then fail "usage: $0 apply|verify-off|restore|verify-stock STATE [SWITCH UNIT...]"; fi
action=$1
state=$2
shift 2
test "$(id -u)" = 0 || fail 'approved root privileges required'
printf '%s\n' "$state" | grep -Eq '^/var/lib/[a-zA-Z0-9_][a-zA-Z0-9_-]*$' ||
    fail 'use a dedicated directory directly below /var/lib'
case $action in
verify-stock|verify-off)
    # An explicit subset limits only the live process environment checks.
    for selected do
        valid_unit "$selected" && grep -Fxq -- "$selected" "$state/units" ||
            fail 'unrecognized unit in environment check'
    done
    ;;
esac
case $action in
apply)
    [ "$#" -ge 2 ] || fail 'provide the private switch file and at least one service'
    setting=$(cat "$1")
    shift
    printf '%s\n' "$setting" | grep -Eq '^GLIBC_TUNABLES=[a-zA-Z0-9_.-]+=[a-zA-Z0-9_.+/-]+$' ||
        fail 'switch file must contain exactly one tunable assignment'
    assignment=${setting#GLIBC_TUNABLES=}
    switch=${assignment%%=*}
    mkdir -m 700 -- "$state"
    : >"$state/units"
    boot_id >"$state/before.boot"
    for unit do
        valid_unit "$unit" || fail 'invalid service name'
        [ "$(property "$unit" Id)" = "$unit" ] || fail 'use the canonical service name'
        file=$(target "$unit")
        test ! -e "$file" && test ! -L "$file" || fail 'trial drop-in already exists'
        if [ -L "${file%/*}" ]; then fail 'drop-in directory is a symlink'; fi
        mkdir -m 700 "$state/$unit" "$state/$unit/originals"
        old=$(environment "$unit")
        printf '%s\n' "$old" >"$state/$unit/stock.env"
        old_value=${old#GLIBC_TUNABLES=}
        validate_tunables "$old_value" || fail 'unsupported existing tunable syntax'
        case :$old_value: in
            *:"$assignment":*) fail 'stock main process already has the requested setting';;
        esac
        merged=$(printf '%s\n' "$old_value" | awk -F ':' -v key="$switch" -v requested="$assignment" '
            { for (i=1;i<=NF;i++) if ($i!="" && index($i,key "=")!=1) printf "%s:", $i
              print requested }')
        printf 'GLIBC_TUNABLES=%s\n' "$merged" >"$state/$unit/expected.env"
        fragment=$(property "$unit" FragmentPath)
        [ -n "$fragment" ] || fail 'selected service has no unit fragment'
        dropins=$(property "$unit" DropInPaths)
        printf '%s\n' "$fragment" >"$state/$unit/stock.fragment"
        printf '%s\n' "$dropins" >"$state/$unit/stock.dropins"
        : >"$state/$unit/sources.sha256"
        for source in "$fragment" $dropins; do
            printf '%s\n' "$source" | grep -Eq '^/[a-zA-Z0-9_.@:/+-]+$' || fail 'unsupported unit file path'
            test -f "$source" || fail 'unit source is unreadable'
            backup="$state/$unit/originals$source"
            mkdir -p -- "${backup%/*}"
            cp -pL -- "$source" "$backup"
            sha256sum "$source" >>"$state/$unit/sources.sha256"
            test "$(sha256sum "$source" | cut -d' ' -f1)" = "$(sha256sum "$backup" | cut -d' ' -f1)"
        done
        # Retain these private source digests in the host command log before mutation.
        cat "$state/$unit/sources.sha256"
        printf '[Service]\nEnvironmentFile=%s/%s/expected.env\n' "$state" "$unit" >"$state/$unit/dropin"
        sha256sum "$state/$unit/dropin" | cut -d' ' -f1 >"$state/$unit/dropin.digest"
        printf '%s\n' "$unit" >>"$state/units"
    done
    # Everything is backed up before the first system configuration change.
    trap 'restore_files' EXIT
    trap 'exit 1' HUP INT TERM
    while IFS= read -r unit; do
        file=$(target "$unit")
        directory=${file%/*}
        if [ ! -d "$directory" ]; then
            (umask 022; mkdir -- "$directory")
            touch "$state/$unit/directory-created"
        fi
        test ! -L "$directory"
        staged=$(mktemp "$directory/.allocator-ab.XXXXXXXX")
        if install -m 644 "$state/$unit/dropin" "$staged" && ln -- "$staged" "$file"; then
            rm -f -- "$staged"
        else
            rm -f -- "$staged"
            fail 'could not create trial drop-in'
        fi
    done <"$state/units"
    verify_sources
    systemctl daemon-reload
    touch "$state/applied"
    sync
    trap - EXIT HUP INT TERM
    ;;
verify-off)
    test -f "$state/applied"
    test "$(boot_id)" != "$(cat "$state/before.boot")"
    verify_sources
    while IFS= read -r unit; do
        file=$(target "$unit")
        test "$(sha256sum "$file" | cut -d' ' -f1)" = "$(cat "$state/$unit/dropin.digest")"
        if [ "$#" -gt 0 ]; then
            case " $* " in *" $unit "*) ;; *) continue;; esac
        fi
        observed=$(environment "$unit")
        test "$observed" = "$(cat "$state/$unit/expected.env")" ||
            fail 'service main process did not inherit the exact experimental environment'
    done <"$state/units"
    ;;
restore)
    test -f "$state/units"
    restore_files
    boot_id >"$state/restoration.boot"
    sync
    verify_sources
    ;;
verify-stock)
    test -s "$state/restoration.boot"
    test "$(boot_id)" != "$(cat "$state/restoration.boot")"
    verify_sources
    while IFS= read -r unit; do
        file=$(target "$unit")
        test ! -e "$file"
        test ! -L "$file"
        test "$(property "$unit" FragmentPath)" = "$(cat "$state/$unit/stock.fragment")"
        test "$(property "$unit" DropInPaths)" = "$(cat "$state/$unit/stock.dropins")"
        if [ "$#" -gt 0 ]; then
            case " $* " in *" $unit "*) ;; *) continue;; esac
        fi
        observed=$(environment "$unit")
        test "$observed" = "$(cat "$state/$unit/stock.env")" ||
            fail 'service environment differs from stock'
    done <"$state/units"
    ;;
*) fail 'unknown configuration action';;
esac
