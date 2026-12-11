"""Run the dedicated-label trial and retain exact kernel-policy backups privately."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import sys

import run_board as previous
from domain_ceiling import process_domains

HERE=Path(__file__).resolve().parent
PM=HERE.parents[1]
q=previous.q
BASE='/var/lib/glibc-trial'
CACHE='/run/shared-relro'
RULES='/sys/fs/smackfs/load2'
UNIT='/etc/systemd/system/glibc-trial-cache-policy.service'
SERVICE=Path(UNIT).name
WANTS='/etc/systemd/system/multi-user.target.wants/'+SERVICE
DISK='/etc/smack'
RULE_ROOTS=(DISK,'/usr/lib/smack','/usr/share/smack','/var/lib/smack')
PREFIX='SR18.'
ROOT_LABEL='_'
STATUS=(PM/'task16/evidence/snapshot.sh').read_text()


def canonical(s):
    lines=set()
    for line in s.splitlines():
        if not line.strip() or line.startswith('%EXIT '):
            continue
        subject,obj,mode=line.split()
        if any(c not in 'rwxatl-' for c in mode):
            raise ValueError('unexpected Smack permissions')
        lines.add(f'{subject} {obj} {mode}')
    return lines


def key_of(uid,gid,label):
    return f'{uid:08x}{gid:08x}-'+label.encode().hex()


def cache_domains(path):
    """Keep the loader's credential exclusions, with one isolated root test."""
    domains=set()
    subjects=defaultdict(set)
    for row in process_domains(path).values():
        uid=tuple(map(int,row['Uid'].split()))
        gid=tuple(map(int,row.get('Gid','').split()))
        label=row['Label']
        if not re.fullmatch(r'[-A-Za-z0-9_.:+]{1,95}',label) or label in ('*','^','@','?'):
            continue
        subjects[uid[1]].add(label)
        if (len(uid)==len(gid)==4 and len(set(uid))==len(set(gid))==1 and row.get('Secure')=='0'
            and all(row.get(k)=='0000000000000000' for k in ('CapInh','CapPrm','CapEff'))):
            domains.add((uid[0],gid[0],label))
    assert ROOT_LABEL in subjects[0]
    domains.add((0,0,ROOT_LABEL))
    return sorted(domains),subjects


def replica_receipt(out, **fields):
    p=out/'policy-receipt.json'
    value=json.loads(p.read_text()) if p.exists() else {}
    value.update(fields)
    p.write_text(json.dumps(value,indent=2)+'\n')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Policy:
    def __init__(self, roles, states, reference):
        self.roles=roles['critical']
        self.known=dict(roles['known'])
        self.steady=set((states/'steady-services').read_text().splitlines())
        if not re.fullmatch(r'[A-Za-z0-9_.+-]{1,160}',reference):
            raise ValueError('invalid reference SONAME')
        self.reference=reference
        for seq in (1,2):
            for line in (states/f'units-stock-{seq}').read_text().splitlines():
                fields=line.split()
                if len(fields)>=4 and fields[2]=='failed':
                    self.known.setdefault(fields[0],f'D{len(self.known)+1:02}')

    def health(self,b,out,phase):
        previous.boot_checks(b,out,phase,self.roles,self.steady,self.known)

    def stock(self,b,out):
        package=b.shell("rpm -q --qf '%{VCS}' glibc")
        assert package.endswith('#d319f41bce39dbfc2e2c874c55216344dd337b2d')
        self.health(b,out,'stock')
        for path in (UNIT,WANTS,CACHE+'.preparing'):
            b.shell('test ! -e '+path+' && test ! -L '+path)
        previous.snapshot(b,out,'stock')
        b.shell('cat '+RULES,60,out/'smack-stock.raw')
        self.baseline=canonical((out/'smack-stock.raw').read_text())
        if not self.baseline or any(word.startswith(PREFIX) for line in self.baseline for word in line.split()[:2]):
            raise RuntimeError('experimental label namespace not empty')
        self.domains,self.subjects=cache_domains(out/'stock.smaps')
        self.additions={f'{label} {PREFIX}{key_of(uid,gid,label)} rwxat' for uid,gid,label in self.domains}
        self.admin=b.shell("tr -d '\\000\\n' </proc/self/attr/current")
        allowed=b.shell('cat /sys/fs/smackfs/onlycap').split()
        assert self.admin in allowed and re.fullmatch(r'[A-Za-z0-9_.:+-]+',self.admin)
        roots=b.shell('for p in '+' '.join(RULE_ROOTS)+'; do if test -d "$p"; then printf "%s\\n" "$p"; fi; done')
        self.disk_roots=roots.splitlines()
        assert DISK in self.disk_roots and set(self.disk_roots)<=set(RULE_ROOTS)
        replica_receipt(out,stock_active_rules=len(self.baseline),experimental_grants=len(self.additions),
                        cache_domains=len(self.domains),root_cache_domains=sum(uid==0 for uid,_,_ in self.domains))

    def policy_disk_manifest(self,b,out,state):
        script='find '+' '.join(self.disk_roots)+' -xdev -type f -exec sha256sum {} + | LC_ALL=C sort'
        value=b.shell(script,60)
        (out/f'disk-{state}.sha256').write_text(value+'\n')
        return value

    def stage(self,b,out):
        self.policy_disk_manifest(b,out,'before')
        roots=' '.join(self.disk_roots)
        b.shell("grep -R -q -F 'SR18.' "+roots+"; test \"$?\" = 1")
        roots=' '.join(path.lstrip('/') for path in self.disk_roots)
        b.shell(f'cd {BASE} && tar --numeric-owner --xattrs --acls -cpf smack-stock.tar -C / {roots} && sha256sum smack-stock.tar >smack-stock.tar.sha256')
        b.transfer('pull',f'{BASE}/smack-stock.tar',out/'smack-stock.tar')
        archive_hash=b.shell(f'cd {BASE} && cat smack-stock.tar.sha256').split()[0]
        assert digest(out/'smack-stock.tar')==archive_hash
        (out/'smack-stock.tar.sha256').write_text(archive_hash+'\n')
        # The service is new and its stock rule files are untouched.
        # Applying one rule per write keeps each mutation within the Linux API.
        self.unit=f'''[Unit]
Description=Apply the confined shared RELRO trial rules
DefaultDependencies=no
After=local-fs.target systemd-tmpfiles-setup.service
Before=basic.target
[Service]
Type=oneshot
RemainAfterExit=yes
UMask=0077
SmackProcessLabel={self.admin}
ExecStart=/bin/sh {BASE}/provision-policy.sh
[Install]
WantedBy=multi-user.target
'''
        payload={'smack-baseline':'\n'.join(sorted(self.baseline))+'\n',
                 'smack-additions':'\n'.join(sorted(self.additions))+'\n',
                 'smack-domains':''.join(f'{uid} {gid} {key_of(uid,gid,label)} {PREFIX}{key_of(uid,gid,label)}\n'
                                         for uid,gid,label in self.domains),
                 'policy.service':self.unit,
                 'provision-policy.sh':(HERE/'provision_policy.sh').read_text(),
                 'remove-policy.sh':(HERE/'remove_policy.sh').read_text()}
        checks=[]
        for name,data in payload.items():
            local=out/name
            local.write_text(data)
            checks.append(digest(local)+'  '+name)
            b.transfer('push',local,f'{BASE}/{name}')
        b.shell(f'cd {BASE} && printf %s '+q('\n'.join(checks)+'\n')+' >policy.sha256 && sha256sum -c policy.sha256')
        replica_receipt(out,disk_backup_sha256=archive_hash,disk_files=len((out/'disk-before.sha256').read_text().splitlines()),
                        loaded_backup_sha256=digest(out/'smack-stock.raw'),
                        canonical_backup_sha256=digest(out/'smack-baseline'))

    def prepare_enable(self,b,out):
        # An unexpected stock policy change is a stop condition.
        b.shell('cat '+RULES,60,out/'smack-disabled.raw')
        if canonical((out/'smack-disabled.raw').read_text())!=self.baseline:
            raise RuntimeError('stock rules changed during disabled boot')
        assert self.policy_disk_manifest(b,out,'disabled')==(out/'disk-before.sha256').read_text().strip()
        b.shell(f'test ! -e {UNIT} && test ! -L {UNIT} && test ! -e {WANTS} && test ! -L {WANTS}')
        b.shell(f'install -m 644 {BASE}/policy.service {UNIT} && systemctl daemon-reload && systemctl enable {SERVICE}')
        # Keep the loader off during the native isolation check.
        b.shell(f'test ! -e /etc/glibc-shared-relro.conf && systemctl start {SERVICE}',60)
        self.verify_policy(b,out,'pre-enable')

    def remove(self,b,out):
        script=HERE/'remove_policy.sh'
        b.shell(script.read_text())
        for path in (UNIT,WANTS,CACHE,CACHE+'.preparing',BASE+'/smack-additions'):
            b.shell('test ! -e '+path+' && test ! -L '+path)

    def prove(self,b,uid,gid,label,command):
        script=(f'test "$(id -u)" = {uid} && '
                f'test "$(tr -d \'\\000\\n\' </proc/self/attr/current)" = {q(label)} && '
                # Read with the probe shell's builtins so systemd does not
                # reinterpret a dollar escape or inspect a second process.
                "{ count=0; while read -r field value rest; do "
                'case "$field" in CapInh:|CapPrm:|CapEff:) '
                'case "$value" in ""|*[!0]*) exit 1;; esac; '
                "count=$((count+1));; esac; done </proc/self/status && "
                'test "$count" = 3; } && '
                f'{{ {command}; }}')
        argv=(f'systemd-run --wait --pipe --collect --quiet -p User={uid} -p Group={gid} '
              f'-p {q("SmackProcessLabel="+label)} -p "CapabilityBoundingSet=" -p NoNewPrivileges=yes '
               '/bin/sh -c '+q(script))
        return b.shell(argv,45)

    def enabled(self,b,out):
        self.verify_policy(b,out,'enabled')

    def verify_policy(self,b,out,phase):
        before=out/('smack-'+phase+'-before')
        after=out/('smack-'+phase+'-after')
        live=out/('smack-'+phase+'.raw')
        b.transfer('pull',BASE+'/policy-before-addition',before)
        b.transfer('pull',BASE+'/policy-with-additions',after)
        boot_before=canonical(before.read_text())
        boot_after=canonical(after.read_text())
        assert boot_after==boot_before|self.additions
        b.shell('cat '+RULES,60,live)
        actual=canonical(live.read_text())
        new=actual-self.baseline
        removed=self.baseline-actual
        replica_receipt(out,added_rules=len(new),removed_stock_rules=len(removed),
                        exact_additions=(not removed and new==self.additions),
                        boot_before_sha256=digest(before),
                        boot_after_sha256=digest(after),
                        boot_transaction_exact=True)
        if removed or new!=self.additions:
            raise RuntimeError('loaded rules differ from the authorized additions')
        assert self.policy_disk_manifest(b,out,phase)==(out/'disk-before.sha256').read_text().strip()
        positive,negative=0,0
        # A test file created by the confined process must inherit the object
        # label. A peer is checked with the same UID/GID to exercise Smack.
        for uid,gid,label in self.domains:
            directory=CACHE+'/'+key_of(uid,gid,label)
            probe=directory+'/policy-probe'
            peers=sorted(self.subjects[uid]-{label})
            if not peers and uid!=0:
                continue
            self.prove(b,uid,gid,label,f'umask 077; printf %s check >{q(probe)} && test "$(cat {q(probe)})" = check')
            assert PREFIX+key_of(uid,gid,label) in b.shell('chsmack '+q(probe))
            positive+=1
            for peer in peers:
                self.prove(b,uid,gid,peer,f'! (cd {q(directory)}) && ! cat {q(probe)}')
                negative+=1
            b.shell('rm -f '+q(probe))
        replica_receipt(out,successful_same_domain_probes=positive,denied_peer_probes=negative,
                        policies_unmodified_on_disk=True)
        replica_receipt(out,**{phase.replace('-','_')+'_verified':True})

    def native_loader(self,b,out):
        """Exercise the actual installed loader twice after system sampling."""
        reference=self.reference
        directory=CACHE+'/'+key_of(0,0,ROOT_LABEL)
        b.shell(f'grep -Fxq {q(reference)} {BASE}/selection')
        pages=[]
        for _ in range(2):
            output=self.prove(b,0,0,ROOT_LABEL,
                f'LD_DEBUG=statistics LD_PRELOAD={q(reference)} /bin/true 2>&1')
            pattern=r'SR12 shared=(\d+) private=(\d+) hints=(\d+) hits=(\d+)'
            summary=re.search(pattern,output)
            if not summary or int(summary[1])==0:
                raise RuntimeError('root-domain loader probe did not share RELRO')
            pages.append(dict(shared_pages=int(summary[1]),hints=int(summary[3]),hits=int(summary[4])))
        b.shell('test -f '+q(directory+'/'+reference+'.record')+' && test -f '+q(directory+'/'+reference+'.image'))
        if not pages[1]['hits']:
            raise RuntimeError('root-domain loader reader did not use the shared base')
        replica_receipt(out,native_root_loader_runs=pages)

    def restored(self,b,out):
        b.shell('cat '+RULES,60,out/'smack-restored.raw')
        actual=canonical((out/'smack-restored.raw').read_text())
        disk=self.policy_disk_manifest(b,out,'restored')
        exact=actual==self.baseline
        same_disk=disk==(out/'disk-before.sha256').read_text().strip()
        replica_receipt(out,restored_active_rules=len(actual),active_rules_restored=exact,disk_rules_restored=same_disk)
        if not exact or not same_disk:
            raise RuntimeError('post-restoration policy differs from the stock backup')


def main(a):
    w=a.private
    watchdog=w/'policy-watchdog.service'
    text=(PM/'task15/evidence/watchdog.service').read_text()
    text=text.replace('ExecStartPost=/bin/rm',f'ExecStartPost=/bin/sh {BASE}/remove-policy.sh\nExecStartPost=/bin/rm')
    watchdog.write_text(text)
    hashes=w/'transfer-hashes.json'
    entries=json.loads(hashes.read_text())
    entries['watchdog.service']=digest(watchdog)
    hashes.write_text(json.dumps(entries,indent=2)+'\n')
    reference=json.loads(a.selection.read_text())['B0135']
    policy=Policy(json.loads(a.roles.read_text()),a.controls,reference)
    previous.transaction.run(a.endpoint,w,a.registration,(w/'app-check.sh').read_text(),
        board_type=previous.ReliableRebootBoard,stock_check=policy.stock,health_check=policy.health,
        snapshot_script=STATUS,cache_inventory=True,before_enable=policy.prepare_enable,cache_mode='711',
        stage_extras=policy.stage,remove_extras=policy.remove,restored_check=policy.restored,
        enabled_check=policy.enabled,watchdog_service=watchdog,final_experiment_check=policy.native_loader)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('endpoint')
    for key in ('registration','private','controls','roles','selection'):
        p.add_argument(key,type=Path)
    main(p.parse_args())
