"""Arm a stock-boot rollback before updating an existing MAC link file."""
import hashlib
import re
from transport import q

STATE='/var/lib/glibc-net-check'
UNIT='/etc/systemd/system/glibc-network-guard.service'
TIMER='/etc/systemd/system/glibc-network-guard.timer'
WANTS='/etc/systemd/system/timers.target.wants/glibc-network-guard.timer'
LINK='/etc/systemd/network/05-glibc-trial.link'


def writable(board):
    flags=board.shell("awk '$2==\"/\" {print $3, $4}' /proc/mounts")
    if flags=='ext4 ro,relatime':
        board.shell('mount -o remount,rw /')
        return True
    if flags!='ext4 rw,relatime':
        raise RuntimeError('unexpected root mount')
    return False


def prepare(board, private, mac, link_text):
    for path in (STATE,UNIT,TIMER,WANTS):
        board.shell('test ! -e '+path+' && test ! -L '+path)
    expected=hashlib.sha256((private/'before-link').read_bytes()).hexdigest()
    assert board.shell('sha256sum '+LINK).split()[0]==expected
    new,n=re.subn(r'^MACAddress=(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$','MACAddress='+mac,link_text,flags=re.M)
    assert n==1
    service=f'''[Unit]
Description=Restore the saved wired device identity after an unconfirmed boot
ConditionPathExists={STATE}/armed
SuccessAction=reboot-force
[Service]
Type=oneshot
ExecStartPre=/usr/bin/mount -o remount,rw /
ExecStart=/bin/cp -a {STATE}/saved.link {LINK}
ExecStartPost=/bin/sync
ExecStartPost=/bin/rm -f {STATE}/armed
'''
    timer='''[Unit]
Description=Check the wired identity after the network test
[Timer]
OnBootSec=10min
AccuracySec=1s
Unit=glibc-network-guard.service
[Install]
WantedBy=timers.target
'''
    was_ro=writable(board)
    try:
        board.shell('umask 077; mkdir -m 700 '+STATE+' && cp -a '+LINK+' '+STATE+'/saved.link')
        assert board.shell('sha256sum '+STATE+'/saved.link').split()[0]==expected
        for path,data in ((UNIT,service),(TIMER,timer)):
            board.shell('umask 022; printf %s '+q(data)+' >'+path)
        board.shell('systemctl daemon-reload && systemctl enable glibc-network-guard.timer && touch '+STATE+'/armed && sync')
        board.shell('printf %s '+q(new)+' >'+LINK+' && sync')
        assert board.shell('sha256sum '+LINK).split()[0]==hashlib.sha256(new.encode()).hexdigest()
    except BaseException:
        if board.connected and board.identity_verified:
            clear(board,restore=True)
        raise
    finally:
        if was_ro and board.connected and board.identity_verified:
            board.shell('sync && mount -o remount,ro /')


def clear(board,restore):
    was_ro=writable(board)
    try:
        if restore:
            board.shell('if test -f '+STATE+'/saved.link; then cp -a '+STATE+'/saved.link '+LINK+' && sync; fi')
        board.shell('rm -f '+STATE+'/armed')
        board.shell('if test -f '+TIMER+'; then systemctl disable --now glibc-network-guard.timer; fi')
        board.shell('rm -f '+UNIT+' '+TIMER+' && systemctl daemon-reload && rm -f '+STATE+'/saved.link && rmdir '+STATE)
        for path in (STATE,UNIT,TIMER,WANTS):
            board.shell('test ! -e '+path+' && test ! -L '+path)
    finally:
        if was_ro:
            board.shell('sync && mount -o remount,ro /')
