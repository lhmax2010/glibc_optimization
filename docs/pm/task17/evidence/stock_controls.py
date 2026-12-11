"""Verify the assigned network configuration and run stock-boot controls.

Inputs identifying the board and services are private. The existing Task 15
transport takes the project lock, logs all commands and spaces reboot retries.
"""
import argparse
import hashlib
import ipaddress
import json
from pathlib import Path
import re
import sys


PM = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PM / 'task15/evidence'))
from transport import Board, q
import network_guard


class RegisteredBoard(Board):
    def connect(self):
        self.identity_verified = False
        if not super().connect():
            return False
        # Use invoke directly, so a lost identity read cannot replay any shell
        # command before a new connection has established the device identity.
        rc, value = self.invoke(self.sdb + ['shell', "tr -d '\\000' </proc/device-tree/serial-number"])
        if rc or value != self.serial:
            raise RuntimeError('hardware registration mismatch')
        self.identity_verified = True
        return True

    def check_identity(self):
        assert self.identity_verified
        if self.shell('uname -m') != 'armv7l':
            raise RuntimeError('unexpected registered architecture')


def take_controls(endpoint, registration, private, role_file, receipt):
    address = str(ipaddress.IPv4Address(endpoint.partition(':')[0]))
    roles = json.loads(role_file.read_text())
    historical = json.loads((PM/'task13/evidence/registration.json').read_text())
    result = {'boots': [], 'wrote_network_configuration': False}
    unit_dir = '/etc/systemd/network/05-glibc-trial.link'
    with RegisteredBoard(endpoint, registration, private/'stock-boots') as board:
        board.root(True)

        def network(label):
            assigned = board.shell('ip -4 -o addr show')
            found = re.search(r'^\d+: (\w+)\s+inet ' + re.escape(address) + r'/(\d+)\b', assigned, re.M)
            if not found:
                raise RuntimeError('expected live address missing')
            iface, prefix = found.groups()
            mac = board.shell('cat /sys/class/net/'+iface+'/address')
            assert re.fullmatch(r'(?:[0-9a-f]{2}:){5}[0-9a-f]{2}',mac)
            service = 'ethernet_'+mac.replace(':','')+'_cable'
            settings = '/var/lib/connman/'+service+'/settings'
            digest = {}
            for filename, source in [('settings',settings),('link',unit_dir)]:
                dst = private/(label+'-'+filename)
                digest[filename] = board.shell('sha256sum '+q(source)).split()[0]
                board.transfer('pull',source,dst)
                assert hashlib.sha256(dst.read_bytes()).hexdigest()==digest[filename]
            fields = dict(line.split('=',1) for line in (private/(label+'-settings')).read_text().splitlines() if '=' in line)
            assert fields['IPv4.method']=='manual' and fields['IPv4.local_address']==address
            assert fields['IPv4.netmask_prefixlen']==prefix
            gateway = fields['IPv4.gateway']
            routes = board.shell('ip -4 route show')
            assert re.search(r'^default via '+re.escape(gateway)+r' dev '+re.escape(iface)+r'\b',routes,re.M)
            props = board.shell('udevadm info -q property -p /sys/class/net/'+iface)
            assert 'ID_NET_LINK_FILE='+unit_dir in props
            link_text = (private/(label+'-link')).read_text()
            assert 'Path='+re.search(r'^ID_PATH=(.+)$',props,re.M)[1] in link_text
            if 'MACAddress='+mac not in link_text:
                assert label=='before'
                network_guard.prepare(board, private, mac, link_text)
                result['wrote_network_configuration']=True
                digest['link']=board.shell('sha256sum '+unit_dir).split()[0]
            return iface,prefix,mac,gateway,digest['link']

        registered = board.shell('cat /etc/os-release; rpm -q --qf "%{NAME} %{VERSION}-%{RELEASE} %{VCS}\\n" glibc')
        (private/'registration').write_text(registered)
        pkg, vcs = re.search(r'^glibc ([\d.-]+) \S+#([a-f0-9]{40})$',registered,re.M).groups()
        build = re.search(r'^BUILD_ID=(.*)$',registered,re.M)[1]
        previous_build = re.search(r'^BUILD_ID=(.*)$',registration.read_text(),re.M)[1]
        result['registration'] = dict(image_matches=build==previous_build,stock_rpm=pkg,source_revision=vcs,
                                      package_matches=pkg==historical['glibc_rpm'],revision_matches=vcs==historical['vcs_revision'])
        try:
            before = network('before')
            units = {}
            for phase in ('initial','network','stock-1','stock-2'):
                if phase != 'initial':
                    board.reboot()
                    board.root(True)
                    assert network(phase)==before
                assert board.shell("rpm -q --qf '%{VERSION}-%{RELEASE}' glibc")==pkg
                board.shell('test ! -e /etc/glibc-shared-relro.conf && test ! -e /var/lib/glibc-trial')
                lines = board.shell('systemctl list-units --all --no-pager --plain --no-legend')
                (private/('units-'+phase)).write_text(lines)
                units[phase] = {r[0]:r[2:4] for line in lines.splitlines() if len(r:=line.split())>=4}
                failed = set(board.shell('systemctl list-units --failed --plain --no-legend --no-pager').splitlines())
                names = sorted(line.split()[0] for line in failed)
                role_state = {k:all(units[phase].get(v)==['active','running'] for v in vs) for k,vs in roles['critical'].items()}
                unknown = set(names)-set(roles['known'])
                failed_roles = [key for key,healthy in role_state.items() if not healthy]
                result['boots'].append(dict(state=phase,failed=[roles['known'].get(x,'unclassified') for x in names],roles=role_state))
                if failed_roles or (phase=='network' and unknown):
                    for i,name in enumerate(sorted(set(names)|{v for k in failed_roles for v in roles['critical'][k]})):
                        board.shell('journalctl -b -u '+q(name)+' --no-pager -n 100',dest=private/f'journal-{phase}-{i}')
                    raise RuntimeError('stock health gate failed')
                if phase=='network' and result['wrote_network_configuration']:
                    board.shell('test -f '+network_guard.STATE+'/armed')
                    network_guard.clear(board,restore=False)
                    result['network_change_confirmed']=True
                receipt.write_text(json.dumps(result,indent=2)+'\n')
        except BaseException:
            if (board.connected and board.identity_verified and result['wrote_network_configuration']
                    and not result.get('network_change_confirmed')):
                network_guard.clear(board,restore=True)
            raise
        steady = set.intersection(*({k for k,v in units[p].items() if k.endswith('.service') and v==['active','running']}
                                   for p in ('stock-1','stock-2')))
        (private/'steady-services').write_text('\n'.join(sorted(steady))+'\n')
        result.update(always_running_services=len(steady),verified_network_reboots=3,
                      same_mask_gateway_mac=True,stock_config_absent=True)
    result['ordinary_disconnect_verified'] = True
    receipt.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('endpoint')
    for arg in ('registration','private','roles','receipt'):
        parser.add_argument(arg,type=Path)
    a=parser.parse_args()
    take_controls(a.endpoint,a.registration,a.private,a.roles,a.receipt)
