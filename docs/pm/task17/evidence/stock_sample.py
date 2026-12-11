"""Take a read-only stock comparison sample after the three stock boots."""
import argparse
import json
from pathlib import Path

from stock_controls import PM, RegisteredBoard, q


def sample(args):
    receipt=json.loads(args.controls.read_text())
    assert receipt['verified_network_reboots']==3 and receipt['ordinary_disconnect_verified']
    raw=args.private
    with RegisteredBoard(args.endpoint,args.registration,raw/'stock-sample-session') as b:
        b.root(True)
        assert b.shell("rpm -q --qf '%{VERSION}-%{RELEASE}' glibc")==receipt['registration']['stock_rpm']
        b.shell('test ! -e /etc/glibc-shared-relro.conf && test ! -e /var/lib/glibc-trial && test ! -e /run/shared-relro')
        ref=args.stock_manifest.read_text().splitlines()
        names=[]
        for line in ref:
            kind,first,rest=line.split(maxsplit=2)
            names.append(first if kind=='L' else rest)
        assert all(not n.startswith('/') and '..' not in Path(n).parts and '\n' not in n for n in names)
        script=(PM/'task15/evidence/manifest.sh').read_text()
        script=script.replace('done < /var/lib/glibc-trial/existing.paths','done')
        current=b.shell(script+"\nprintf '%s\\n' "+' '.join(q(n) for n in names)+' | manifest /',100)
        (raw/'current-stock.sha256').write_text(current+'\n')
        receipt['stock_manifest_match']=current.splitlines()==ref
        receipt['manifest_entries']=len(ref)
        absent=args.absent.read_text().splitlines()
        for n in absent:
            assert n.startswith('/') and '..' not in Path(n).parts
        b.shell('for f in '+' '.join(map(q,absent))+'; do test ! -e "$f" && test ! -L "$f" || exit 1; done')
        receipt['verified_absent_entries']=len(absent)
        b.shell((PM/'task16/evidence/snapshot.sh').read_text(),240,raw/'stock.smaps')
        b.shell((PM/'task13/evidence/headers.sh').read_text(),180,raw/'stock.headers')
        receipt['final_mount_read_only']='ro' in b.shell("awk '$2==\"/\" {print $4}' /proc/mounts").split(',')
        receipt['cleanup_verified']=b.shell('test ! -e /var/lib/glibc-net-check && test ! -e /etc/systemd/system/glibc-network-guard.service && test ! -e /etc/systemd/system/glibc-network-guard.timer && test ! -e /etc/systemd/system/timers.target.wants/glibc-network-guard.timer && echo clean')=='clean'
    receipt['sample_disconnect_verified']=True
    args.output.write_text(json.dumps(receipt,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('endpoint')
    for name in ('registration','private','controls','stock_manifest','absent','output'):
        p.add_argument(name,type=Path)
    sample(p.parse_args())
