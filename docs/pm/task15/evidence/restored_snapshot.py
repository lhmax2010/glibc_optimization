"""Capture the stock state after a stopped trial and verified cleanup."""
from pathlib import Path
import sys
import json
import time
from transport import Board

endpoint,registration,raw=sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3])
with Board(endpoint,registration,raw/'restored-session') as b:
    b.root(True)
    assert b.shell("rpm -q --qf '%{VERSION}-%{RELEASE}' glibc")=='2.40-1.14'
    assert b.shell('systemctl is-active basic.target connman.service')=='active\nactive'
    for path in ('/etc/glibc-shared-relro.conf','/run/shared-relro','/var/lib/glibc-trial',
                 '/usr/.glibc-trial-rollback','/etc/tmpfiles.d/glibc-shared-relro.conf',
                 '/etc/systemd/system/glibc-trial-watchdog.service','/etc/systemd/system/glibc-trial-watchdog.timer',
                 '/etc/systemd/system/timers.target.wants/glibc-trial-watchdog.timer'):
        b.shell('test ! -e '+path+' && test ! -L '+path)
    assert b.shell('test -f /etc/systemd/network/05-glibc-trial.link && echo present')=='present'
    ro=b.shell("awk '$2==\"/\" {print $3, $4}' /proc/mounts")
    assert ro=='ext4 ro,relatime'
    time0=time.time()
    here=Path(__file__).resolve().parents[2]/'task13/evidence'
    b.shell((here/'snapshot.sh').read_text(),240,raw/'restored.smaps')
    b.shell((here/'headers.sh').read_text(),140,raw/'restored.headers')
    n=int(b.shell('n=0; for p in /proc/[0-9]*/exe; do test ! -e "$p" || n=$((n+1)); done; echo "$n"'))
    failed=b.shell('systemctl list-units --failed --plain --no-legend --no-pager').splitlines()
    boot=b.shell('systemd-analyze time 2>/dev/null || :')
    b.shell('journalctl --list-boots --no-pager; journalctl -b -1 -p err --no-pager -n 80 2>/dev/null || :',
            dest=raw/'previous-boot-diagnostics')
    (raw/'restored-observation.json').write_text(json.dumps(dict(label='restored',started_unix=time0,
                    processes=n,failed=len(failed),cache_kib=0,boot_time=boot,
                    stock_package=True,root_read_only=True,critical_services_active=True,
                    trial_paths_absent=True,approved_network_pin_present=True),indent=2)+'\n')
