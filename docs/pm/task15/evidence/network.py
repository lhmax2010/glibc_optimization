"""Pin the existing wired identity and verify the stock-image reboot."""
import hashlib
import ipaddress
import json
from pathlib import Path
import re
import sys
from transport import Board, q

endpoint,root,registration=sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3])
ip=str(ipaddress.IPv4Address(endpoint.split(':')[0]))
temp='/var/lib/glibc-net-check'
link='/etc/systemd/network/05-glibc-trial.link'
units='/etc/systemd/system/glibc-network-guard'
unit=units+'.service'
timer=units+'.timer'
receipt={}
with Board(endpoint,registration,root/'network-session') as b:
    b.root(True)
    def health():
        return b.shell('systemctl --failed --plain --no-legend --no-pager').splitlines()
    def state():
        info=b.shell('ip -4 -o addr show')
        m=re.search(r'^\d+: (\w+)\s+inet '+re.escape(ip)+r'/(\d+)\b',info,re.M)
        if not m: raise RuntimeError('requested wired endpoint not assigned')
        iface,prefix=m.groups()
        mac=b.shell('cat /sys/class/net/'+iface+'/address')
        assert re.fullmatch(r'(?:[0-9a-f]{2}:){5}[0-9a-f]{2}',mac)
        svc='ethernet_'+mac.replace(':','')+'_cable'
        path=re.search(r'^ID_PATH=([\w.:-]+)$',b.shell('udevadm info -q property -p /sys/class/net/'+iface),re.M)[1]
        config=b.shell('connmanctl services '+svc)
        assert re.search(r'IPv4.Configuration\s*=\s*\[ Method=manual, Address='+re.escape(ip)+r'[, ]',config)
        settings='/var/lib/connman/'+svc+'/settings'
        text=b.shell('cat '+settings)
        assert 'IPv4.method=manual' in text and 'IPv4.local_address='+ip in text
        return iface,prefix,mac,path,settings
    def writable():
        opts=b.shell("awk '$2==\"/\" {print $3, $4}' /proc/mounts")
        if opts=='ext4 ro,relatime': b.shell('mount -o remount,rw /')
        elif opts!='ext4 rw,relatime': raise RuntimeError('unexpected root filesystem')
        return opts.startswith('ext4 ro,')
    before=state()
    failed=health()
    assert len(failed)==1 and b.shell("rpm -q --qf '%{VERSION}-%{RELEASE}' glibc")=='2.40-1.14'
    receipt.update(stock_before=True,manual_ip_already_persistent=True,initial_failed=len(failed))
    for path in (temp,link,unit,timer,'/etc/systemd/system/timers.target.wants/glibc-network-guard.timer'):
        b.shell('test ! -e '+path+' && test ! -L '+path)
    iface,prefix,mac,path,settings=before
    b.shell('umask 077; mkdir -m 700 '+temp+' && cp -a '+settings+' '+temp+'/connman.settings && sha256sum '+
            settings+' '+temp+'/connman.settings >'+temp+'/before.sha256')
    b.transfer('pull',temp+'/before.sha256',root/'network-before.sha256')
    b.transfer('pull',temp+'/connman.settings',root/'network-before.settings')
    assert hashlib.sha256((root/'network-before.settings').read_bytes()).hexdigest()==(root/'network-before.sha256').read_text().split()[0]
    files={link:'[Match]\nPath='+path+'\n\n[Link]\nMACAddress='+mac+'\n',
           unit:'[Unit]\nDescription=Roll back an unconfirmed wired identity test\nConditionPathExists='+temp+'/armed\nSuccessAction=reboot-force\n[Service]\nType=oneshot\nExecStartPre=/usr/bin/mount -o remount,rw /\nExecStart=/bin/rm -f '+link+' '+temp+'/armed\n',
           timer:'[Unit]\nDescription=Check the stock network boot\n[Timer]\nOnBootSec=10min\nAccuracySec=1s\nUnit=glibc-network-guard.service\n[Install]\nWantedBy=timers.target\n'}
    originally_ro=writable()
    installed=False
    booted=False
    try:
        for dest,content in files.items():
            b.shell("umask 022; printf %s "+q(content)+' >'+q(dest))
            assert b.shell('sha256sum '+dest).split()[0]==hashlib.sha256(content.encode()).hexdigest()
        b.shell('systemctl daemon-reload && systemctl enable glibc-network-guard.timer && touch '+temp+'/armed && sync')
        installed=True
        b.reboot()
        b.root(True)
        booted=True
        after=state()
        if after!=before or b.shell('test -f '+temp+'/armed && test -f '+link+' && echo present')!='present':
            raise RuntimeError('network identity not retained or watchdog rolled back')
        properties=b.shell('udevadm info -q property -p /sys/class/net/'+iface)
        receipt['link_file_reported']=('ID_NET_LINK_FILE='+link in properties)
        # Driver and device-path match plus the retained MAC are verified even
        # on udev versions that omit ID_NET_LINK_FILE.
        assert health()==failed
        assert b.shell("rpm -q --qf '%{VERSION}-%{RELEASE}' glibc")=='2.40-1.14'
        b.shell('rm -f '+temp+'/armed')
        receipt.update(stock_reboot=True,same_mac=True,same_endpoint=True,failed_units_stable=True)
    except BaseException:
        if b.connected:
            b.root(True)
            writable()
            b.shell('rm -f '+link+' '+temp+'/armed')
            if installed and booted:
                b.reboot()
                b.root(True)
        raise
    finally:
        if b.connected:
            b.root(True)
            postboot_ro=writable()
            b.shell('systemctl disable --now glibc-network-guard.timer >/dev/null 2>&1 || :; '
                    'rm -f '+timer+' '+unit+'; systemctl daemon-reload; '
                    'find '+temp+' -xdev -depth -delete && test ! -e '+temp+' && test ! -e '+unit+' && test ! -e '+timer)
            if postboot_ro or originally_ro:
                b.shell('sync && mount -o remount,ro /')
            receipt['network_guard_removed']=True
        (root/'network-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
