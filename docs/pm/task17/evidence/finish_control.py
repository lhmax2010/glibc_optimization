"""Finish a stock boot after its post-reconnect boot-ID read timed out."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from stock_controls import RegisteredBoard, q

class TargetedRetry(RegisteredBoard):
    attempted=False

    def connect(self):
        if self.attempted:
            return False
        self.attempted=True
        return super().connect()

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('endpoint')
for arg in ('registration','private','roles','receipt'):
    p.add_argument(arg,type=Path)
a=p.parse_args()
data=json.loads(a.receipt.read_text())
assert [r['state'] for r in data['boots']]==['initial','network','stock-1']
history=[json.loads(l) for l in (a.private/'stock-boots/commands.jsonl').read_text().splitlines()]
reboots=[i for i,r in enumerate(history) if 'systemctl reboot' in str(r.get('argv',[]))]
assert len(reboots)==3
i=reboots[-1]
assert 'boot_id' in str(history[i-2]['argv'])
old=history[i-1]['stdout'].split()[0]
roles=json.loads(a.roles.read_text())
with TargetedRetry(a.endpoint,a.registration,a.private/'stock-2-resume') as b:
    now=b.shell('cat /proc/sys/kernel/random/boot_id',60)
    assert re.fullmatch('[0-9a-f-]{36}',now) and old!=now
    b.root(True)
    assert b.shell("rpm -q --qf '%{VERSION}-%{RELEASE}' glibc")==data['registration']['stock_rpm']
    b.shell('test ! -e /etc/glibc-shared-relro.conf && test ! -e /var/lib/glibc-trial')
    settings=(a.private/'stock-1-settings').read_text()
    fields=dict(s.split('=',1) for s in settings.splitlines() if '=' in s)
    link=(a.private/'stock-1-link').read_bytes()
    assert b.shell('sha256sum /etc/systemd/network/05-glibc-trial.link').split()[0]==hashlib.sha256(link).hexdigest()
    mac=re.search(br'^MACAddress=(.*)$',link,re.M)[1].decode()
    address=a.endpoint.partition(':')[0]
    ips=b.shell('ip -o -4 addr show')
    iface=re.search(r'^\d+: (\w+)\s+inet '+re.escape(address+'/'+fields['IPv4.netmask_prefixlen'])+r'\b',ips,re.M)[1]
    assert b.shell('cat /sys/class/net/'+iface+'/address')==mac
    assert 'default via '+fields['IPv4.gateway']+' dev '+iface in b.shell('ip -4 route show')
    current=b.shell('cat '+q('/var/lib/connman/ethernet_'+mac.replace(':','')+'_cable/settings'))
    for k in ('IPv4.method','IPv4.netmask_prefixlen','IPv4.local_address','IPv4.gateway'):
        assert k+'='+fields[k] in current.splitlines()
    units=b.shell('systemctl list-units --all --no-pager --plain --no-legend',60)
    (a.private/'units-stock-2').write_text(units)
    def running(text):
        return {r[0] for line in text.splitlines() if len(r:=line.split())>=4 and r[2:4]==['active','running'] and r[0].endswith('.service')}
    active=running(units)
    failed=sorted(l.split()[0] for l in b.shell('systemctl list-units --failed --plain --no-legend --no-pager').splitlines())
    role_state={k:set(vs)<=active for k,vs in roles['critical'].items()}
    if not all(role_state.values()):
        for i,name in enumerate(sorted({v for k,vs in roles['critical'].items() if not role_state[k] for v in vs})):
            b.shell('journalctl -b --no-pager -n 100 -u '+q(name),dest=a.private/f'critical-{i}')
        raise RuntimeError('stock critical service inactive')
    data['boots'].append(dict(state='stock-2',failed=[roles['known'].get(v,'unclassified') for v in failed],roles=role_state))
    steady=active & running((a.private/'units-stock-1').read_text())
    (a.private/'steady-services').write_text('\n'.join(sorted(steady))+'\n')
    data.update(always_running_services=len(steady),verified_network_reboots=3,same_mask_gateway_mac=True,
                stock_config_absent=True,last_boot_id_read_retried_once=True)
data['ordinary_disconnect_verified']=True
a.receipt.write_text(json.dumps(data,indent=2)+'\n')
