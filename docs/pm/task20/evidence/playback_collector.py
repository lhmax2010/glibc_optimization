"""Construct read-only sampling requests. The caller supplies eight local process names.

Requests use S01–S07 for the service roles and APP for the player. Add a
status marker in the transport and validate it for every response.
"""

from shlex import quote


def requests(names, memory=True):
    if len(names) != 8:
        raise ValueError("Expected seven services and one player")
    header = """export LC_ALL=C
printf 'BEFORE '; cat /proc/uptime
grep '^cpu ' /proc/stat
grep -E '^(pgfault|pgmajfault) ' /proc/vmstat
grep '^MemAvailable:' /proc/meminfo
"""
    groups = [header]
    for index, name in enumerate(names, 1):
        alias = "APP" if index == 8 else f"S{index:02d}"
        process = f"""for p in $(pidof {quote(name)}); do
    test -r /proc/$p/stat || continue
    printf 'T {alias} '; cat /proc/$p/stat
"""
        if memory:
            process += """    if test -r /proc/$p/smaps_rollup; then f=/proc/$p/smaps_rollup; else f=/proc/$p/smaps; fi
    awk -v p=$p '$1=="Pss:" {ps+=$2;n++} $1=="Private_Dirty:" {pd+=$2;d++} END{if(n>0 && n==d)print "M",p,ps,pd}' "$f"
"""
        groups.append(process + "done; echo ROLE_DONE")
    if memory:
        system = """a=0; ok=0; nonempty=0; sum=0
for path in /proc/[0-9]*;do
 a=$((a+1)); if test -r "$path/smaps_rollup"; then f="$path/smaps_rollup"; else f="$path/smaps"; fi
 v=$(awk '$1=="Pss:"{s+=$2;n++} END{if(n)print s+0;else print "-"}' "$f" 2>/dev/null) || continue
 ok=$((ok+1)); case "$v" in ''|*[!0-9]*) continue;; esac
 nonempty=$((nonempty+1)); sum=$((sum+v))
done
echo SUM $sum $a $ok $nonempty
"""
        groups.append(system)
    groups.append("printf 'AFTER '; cat /proc/uptime")
    # Reserve 45 bytes for the status wrapper and six for SDB framing.
    if any(len(part.encode()) + 51 > 448 for part in groups):
        raise ValueError("Sampling request exceeds 448 bytes on the wire")
    return groups
