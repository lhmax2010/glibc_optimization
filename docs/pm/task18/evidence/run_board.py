"""Reuse the verified RPM transaction with the revised health rule."""
import argparse
import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
from collections import defaultdict

HERE = Path(__file__).resolve().parent
PM = HERE.parents[1]
sys.path.insert(0, str(PM/'task17/evidence'))
from stock_controls import RegisteredBoard, q
from domain_ceiling import process_domains

spec=importlib.util.spec_from_file_location('system_trial',PM/'task15/evidence/trial.py')
transaction=importlib.util.module_from_spec(spec)
spec.loader.exec_module(transaction)

class ReliableRebootBoard(RegisteredBoard):
    def reboot(self):
        old=self.shell('cat /proc/sys/kernel/random/boot_id')
        self.invoke(self.sdb+['shell','sync; systemctl reboot'],20)
        self.connected=False
        began=time.monotonic()
        for seconds in (120,240,360,480,600,720,840,1800):
            if began+seconds>=self.deadline:
                raise RuntimeError('reboot exceeds the authorized session')
            while time.monotonic()<began+seconds:
                time.sleep(min(30,max(0,began+seconds-time.monotonic())))
            if not self.connect():
                continue
            # Verify every new transport before shell, including beyond the
            # watchdog interval. A failed boot-ID query gets one targeted retry.
            try:
                self.check_identity()
                now=self.shell('cat /proc/sys/kernel/random/boot_id',60)
            except subprocess.TimeoutExpired:
                self.invoke(['sdb','disconnect',self.endpoint])
                self.connected=False
                if not self.connect():
                    raise RuntimeError('targeted reconnect failed during boot verification')
                self.check_identity()
                now=self.shell('cat /proc/sys/kernel/random/boot_id',60)
            if not re.fullmatch('[a-f0-9-]{36}',now) or now==old:
                raise RuntimeError('reboot not verified')
            return
        raise RuntimeError('board unreachable after watchdog window')


def boot_checks(board,out,phase,roles,steady,known):
    lines=board.shell('systemctl list-units --all --plain --no-pager --no-legend',60)
    units={cols[0]:cols[2] for line in lines.splitlines() if len(cols:=line.split())>=4}
    failed=sorted(line.split()[0] for line in board.shell(
        'systemctl list-units --failed --plain --no-pager --no-legend',60).splitlines())
    missing={unit for unit in steady if units.get(unit)!='active'}
    inactive_roles={role for role,required in roles.items() if any(units.get(unit)!='active' for unit in required)}
    new_failed=set(failed)-known.keys()
    data=dict(phase=phase,known_failures=[known[u] for u in failed if u in known],new_failures=len(new_failed),
              critical_inactive_roles=sorted(inactive_roles),other_steady_inactive=len(missing))
    with (out/'health.jsonl').open('a') as stream:
        stream.write(json.dumps(data)+'\n')
    if new_failed or missing or inactive_roles:
        diagnostics=new_failed|missing|{unit for role in inactive_roles for unit in roles[role]}
        for i,unit in enumerate(sorted(diagnostics),1):
            path=out/f'journal-{phase}-{i}'
            if not path.exists():
                board.shell('journalctl -b --no-pager -n 100 -u '+q(unit),60,path)
        raise RuntimeError('revised boot health gate failed')


def snapshot(board,out,label):
    board.shell((PM/'task16/evidence/snapshot.sh').read_text(),240,out/(label+'.smaps'))
    board.shell((PM/'task13/evidence/headers.sh').read_text(),180,out/(label+'.headers'))

def verify_label_policy(board,out):
    """Check read/search access among observed same-UID peers on stock."""
    candidates=defaultdict(set)
    subjects=defaultdict(set)
    for record in process_domains(out/'stock.smaps').values():
        uid=tuple(map(int,record['Uid'].split()))
        gid=tuple(map(int,record.get('Gid','').split()))
        label=record['Label']
        if not re.fullmatch(r'[^\s]{1,95}',label):
            continue
        subjects[uid[-1]].add(label)
        if (len(set(uid))==len(set(gid))==1 and record.get('Secure')=='0'
            and all(record.get(k)=='0000000000000000' for k in ('CapEff','CapPrm','CapInh'))):
            candidates[uid[-1]].add(label)
    pairs=sorted({(source,target) for uid,labels in candidates.items() for target in labels
                  for source in subjects[uid]-{target}})
    answers=[]
    for source,target in pairs:
        query=q(f'{source} {target} rx')
        value=board.shell(f'exec 7<>/sys/fs/smackfs/access2 && printf "%s" {query} >&7 && cat <&7').rstrip('\0')
        if value not in ('0','1'):
            raise RuntimeError('Smack access query unavailable')
        answers.append(value=='1')
    if not pairs:
        board.shell("test -r /sys/fs/smackfs/load2 && awk '$3==\"smackfs\" {found=1} END {exit !found}' /proc/mounts")
    (out/'label-policy.json').write_text(json.dumps(dict(pairs_checked=len(pairs),cross_label_read_search=sum(answers)),indent=2)+'\n')
    return not any(answers)


def run(args):
    roles=json.loads(args.roles.read_text())
    historical=args.controls
    records=[(historical/f'units-stock-{i}').read_text() for i in (1,2)]
    known=dict(roles['known'])
    for text in records:
        for line in text.splitlines():
            fields=line.split()
            if len(fields)>=4 and fields[2]=='failed':
                known.setdefault(fields[0],f'D{len(known)+1:02}')
    steady=set((historical/'steady-services').read_text().splitlines())
    def health(board,out,phase):
        boot_checks(board,out,phase,roles['critical'],steady,known)
    can_enable=False
    def stock(board,out):
        nonlocal can_enable
        assert board.shell("rpm -q --qf '%{VCS}' glibc").endswith('#d319f41bce39dbfc2e2c874c55216344dd337b2d')
        health(board,out,'stock')
        if args.reuse_stock:
            for suffix in ('smaps','headers'):
                name='stock.'+suffix
                shutil.copyfile(args.reuse_stock/name,out/name)
        else:
            snapshot(board,out,'stock')
        can_enable=verify_label_policy(board,out)
    def before_enable(board,out):
        if not can_enable:
            raise RuntimeError('active Smack policy permits read and search across observed cache labels')
    if args.stock_only:
        with ReliableRebootBoard(args.endpoint,args.registration,args.private/'stock-session') as board:
            board.root(True)
            stock(board,args.private)
    else:
        transaction.run(args.endpoint,args.private,args.registration,(args.private/'app-check.sh').read_text(),
                        board_type=ReliableRebootBoard,stock_check=stock,health_check=health,
                        snapshot_script=(PM/'task16/evidence/snapshot.sh').read_text(),cache_inventory=True,
                        before_enable=before_enable)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--stock-only',action='store_true')
    p.add_argument('--reuse-stock',type=Path,help='Stock snapshot collected before this transaction')
    p.add_argument('endpoint')
    for key in ('registration','private','controls','roles'):
        p.add_argument(key,type=Path)
    run(p.parse_args())
