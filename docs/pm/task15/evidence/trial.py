"""Run the gated RPM experiment on the registered dedicated device."""
import hashlib
import json
from pathlib import Path
import re
import sys
import time
from retained import Retained
from transport import Board,q

HERE=Path(__file__).resolve().parent
T='/var/lib/glibc-trial'
S='/usr/.glibc-trial-rollback'
CONF='/etc/glibc-shared-relro.conf'
TMP='/etc/tmpfiles.d/glibc-shared-relro.conf'
SERVICE='/etc/systemd/system/glibc-trial-watchdog.service'
TIMER='/etc/systemd/system/glibc-trial-watchdog.timer'
CACHE='/run/shared-relro'


def run(endpoint,w,registration,client,*,board_type=Board,stock_check=None,health_check=None,
        snapshot_script=None,cache_inventory=False,before_enable=None,cache_mode='1777',
        stage_extras=None,remove_extras=None,restored_check=None,enabled_check=None,watchdog_service=None,
        final_experiment_check=None):
    seq=1
    while (w/f'system-measurements-{seq}').exists():seq+=1
    out=w/f'system-measurements-{seq}'
    out.mkdir(exist_ok=False,mode=0o700)
    receipt=dict(installed=False,stock_verified=False,trial_configured=False)
    def update(**values):
        receipt.update(values)
        (out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    with board_type(endpoint,registration,out/'session') as b:
        b.root(True)
        def sh(script,timeout=40):
            return b.shell(script,timeout)
        def writable():
            flags=sh("awk '$2==\"/\" {print $3, $4}' /proc/mounts")
            if flags=='ext4 ro,relatime':sh('mount -o remount,rw /')
            elif flags!='ext4 rw,relatime':raise RuntimeError('unexpected root mount')
        def package():
            return sh("rpm -q --qf '%{VERSION}-%{RELEASE}' glibc")
        def fails():
            return sorted(line.split()[0] for line in sh('systemctl list-units --failed --plain --no-legend --no-pager').splitlines() if line.strip())
        def count():
            return int(sh('n=0; for p in /proc/[0-9]*/exe; do test ! -e "$p" || n=$((n+1)); done; echo "$n"'))
        baseline=fails()
        initial=count()
        known_stock=set(baseline)
        stock_log=w/'network-session/commands.jsonl'
        if stock_log.exists():
            events=[json.loads(line) for line in stock_log.read_text().splitlines()]
            for i,event in enumerate(events[:-1]):
                if 'systemctl --failed --plain --no-legend --no-pager' in str(event.get('argv',[])):
                    output=events[i+1].get('stdout','').split('%EXIT')[0]
                    known_stock.update(line.split()[0] for line in output.splitlines() if ' failed ' in line)
        def recovery_health():
            if health_check is not None:
                health_check(b,out,'restored')
                return
            if sh('systemctl is-active basic.target connman.service').splitlines()!=['active','active']:
                raise RuntimeError('critical service inactive on stock')
            if set(fails())-known_stock:
                raise RuntimeError('previously unobserved failed unit on stock')
        assert package()=='2.40-1.14'
        assert sh('systemctl is-active basic.target connman.service')=='active\nactive'
        update(initial_processes=initial,initial_failed=len(baseline))
        def healthy():
            if health_check is not None:
                health_check(b,out,'trial')
                return
            if sh('systemctl is-active basic.target connman.service').splitlines()!=['active','active']:
                raise RuntimeError('critical service inactive')
            current=fails()
            if current!=baseline:
                update(failed_count_observed=len(current),failed_count_expected=len(baseline))
                raise RuntimeError('failed-unit set differs from stock control')
        def boot_health():
            healthy()
            n=count()
            if health_check is None and abs(n-initial)>max(5,initial//5):
                raise RuntimeError('process population differs by more than one fifth')
            return n
        def fresh(path):
            sh('test ! -e '+path+' && test ! -L '+path)
        for path in (T,S,CONF,TMP,SERVICE,TIMER,CACHE,'/etc/systemd/system/timers.target.wants/glibc-trial-watchdog.timer'):
            fresh(path)
        if stock_check is not None:
            stock_check(b,out)
        sh('umask 077; mkdir -m 700 '+T)
        backed=False
        armed=False
        mutated=False
        recovered=False
        def stage():
            payload={'original.rpm':w/'original.rpm','new.rpm':w/'trial.rpm',
                'prepare-restore':w/'recovery-installed/prepare-restore','restore':w/'recovery-installed/restore','paths':w/'recovery-installed/paths',
                'expected-absent.paths':w/'expected-absent.paths','manifest.sh':HERE/'manifest.sh','backup.sh':HERE/'backup.sh',
                'watchdog.service':watchdog_service or HERE/'watchdog.service','watchdog.timer':HERE/'watchdog.timer',
                'selection':w/'glibc-shared-relro.conf'}
            checks=[]
            for name,path in payload.items():
                checks.append(digests[name]+'  '+name)
                b.transfer('push',path,T+'/'+name)
            sh("cd "+T+" && chmod 700 restore prepare-restore && printf %s "+q('\n'.join(checks)+'\n')+' >transfer.sha256 && sha256sum -c transfer.sha256')
            if stage_extras is not None:
                stage_extras(b,out)
        def arm():
            sh('rm -f '+T+'/confirmed && touch '+T+'/armed && sync')
        def confirm():
            sh('touch '+T+'/confirmed && sync')
        def snapshot(label):
            b.shell(snapshot_script or (HERE.parents[1]/'task13/evidence/snapshot.sh').read_text(),240,out/(label+'.smaps'))
            b.shell((HERE.parents[1]/'task13/evidence/headers.sh').read_text(),140,out/(label+'.headers'))
            size=int(sh('if test -d '+CACHE+'; then du -sk '+CACHE+' | cut -f1; else echo 0; fi'))
            if cache_inventory:
                b.shell('if test -d '+CACHE+'; then du -k -d1 '+CACHE+'; fi',dest=out/(label+'.cache'))
            boot=sh('systemd-analyze time 2>/dev/null || :')
            receipt.setdefault('states',[]).append(dict(label=label,processes=count(),failed=len(fails()),
                    cache_kib=size,boot_time=boot,started_unix=sampling_time))
            update()
        def verify():
            sh('cd '+T+' && . ./manifest.sh && manifest / >after.sha256 && same_file before.sha256 after.sha256',100)
            b.transfer('pull',T+'/after.sha256',out/'after.sha256')
            assert (out/'after.sha256').read_bytes()==(out/'before.sha256').read_bytes()
        def restore():
            nonlocal recovered
            b.root(True)
            writable()
            sh('rm -f '+CONF+' '+TMP)
            if remove_extras is not None:
                remove_extras(b,out)
            sh('rpm -Uvh --replacepkgs --oldpackage '+T+'/original.rpm',150)
            sh(T+'/restore')
            # Remove only RPM entries recorded absent before the transaction.
            sh('cd '+T+' && sort -r absent.paths >recheck.paths && while IFS= read -r p; do '
               'if test -L "$p" || test -f "$p"; then rm -- "$p" || exit 1; elif test -d "$p"; then rmdir -- "$p" || exit 1; fi; '
               'test ! -e "$p" && test ! -L "$p" || exit 1; done <recheck.paths')
            verify()
            arm()
            b.reboot()
            b.root(True)
            assert package()=='2.40-1.14'
            verify()
            recovery_health()
            confirm()
            recovered=True
            update(stock_verified=True)
            if restored_check is not None:
                restored_check(b,out)
        digests=json.loads((w/'transfer-hashes.json').read_text())
        try:
            stage()
            writable()
            sh('cd '+T+' && sh -ex backup.sh',180)
            backed=True
            b.transfer('pull',T+'/before.sha256',out/'before.sha256')
            b.transfer('pull',T+'/absent.paths',out/'absent.paths')
            update(backed_up=True)
            # Run dependency and package policy checks before changing the RPM database.
            sh('rpm -Uvh --test --oldpackage --replacepkgs '+T+'/new.rpm',80)
            sh('install -m 644 '+T+'/watchdog.service '+SERVICE+' && install -m 644 '+T+'/watchdog.timer '+TIMER+
               ' && systemctl daemon-reload && systemctl enable glibc-trial-watchdog.timer')
            armed=True
            sh('systemd-run --unit=glibc-trial-probe --wait --collect -p Type=oneshot -p SuccessExitStatus=2 '+
               T+'/restore invalid-argument')
            sh('touch '+T+'/armed && sync && mount -o remount,ro /')
            sh('systemd-run --unit=glibc-trial-mount-probe --wait --collect -p Type=oneshot '+T+'/prepare-restore')
            assert sh("awk '$2==\"/\" {print $3, $4}' /proc/mounts")=='ext4 rw,relatime'
            sh('rm -f '+T+'/armed')
            update(watchdog_exec_probed=True,watchdog_mount_probed=True)
            healthy()
            sh(client,45)
            update(stock_application_probed=True)
            with Retained(b) as old:
                try:
                    mutated=True
                    sh('rpm -Uvh --oldpackage --replacepkgs '+T+'/new.rpm',150)
                    update(installed=True)
                    for _ in range(3):
                        assert sh('echo ready; /bin/true')=='ready'
                    assert package()=='2.40-0'
                    healthy()
                    # The private script launches the selected installed application,
                    # verifies its result and closes only the test-owned invocation.
                    sh(client,45)
                    update(new_shells=3,rpm_query=True,service_query=True,application=True)
                except BaseException:
                    old.run(T+'/restore',120)
                    update(retained_shell_restored_files=True)
                    raise
                arm()
                # The shell stays open until the kernel terminates it on reboot.
                b.reboot()
            b.root(True)
            n=boot_health()
            assert package()=='2.40-0'
            confirm()
            update(disabled_processes=n)
            sampling_time=time.time()
            snapshot('disabled')
            writable()
            if before_enable is not None:
                before_enable(b,out)
            sh('install -m 644 '+T+'/selection '+CONF)
            if cache_mode=='1777':
                sh('printf "%s\\n" "d /run/shared-relro 1777 root root -" >'+TMP)
            update(trial_configured=True)
            arm()
            b.reboot()
            b.root(True)
            n=boot_health()
            assert package()=='2.40-0' and sh('stat -c %a '+CACHE)==cache_mode
            if enabled_check is not None:
                enabled_check(b,out)
            confirm()
            update(enabled_processes=n)
            b.shell('head -1 /proc/stat; cat /proc/loadavg',dest=out/'idle-before')
            time.sleep(300)
            b.shell('head -1 /proc/stat; cat /proc/loadavg',dest=out/'idle-after')
            for seq in range(1,4):
                sampling_time=time.time()
                if health_check is not None:
                    health_check(b,out,'enabled-'+str(seq))
                snapshot('enabled-'+str(seq))
                if seq<3:time.sleep(120)
            if health_check is not None:
                health_check(b,out,'enabled-final')
            if final_experiment_check is not None:
                final_experiment_check(b,out)
            restore()
            sampling_time=time.time()
            snapshot('restored')
        except BaseException as e:
            update(failure=str(e))
            if mutated and backed and b.connected and b.identity_verified and not recovered:
                restore()
            raise
        finally:
            if b.connected and b.identity_verified and (not mutated or recovered):
                b.root(True)
                writable()
                if remove_extras is not None:
                    remove_extras(b,out)
                if armed:
                    sh('systemctl disable --now glibc-trial-watchdog.timer')
                sh('rm -f '+SERVICE+' '+TIMER+' '+CONF+' '+TMP+' && systemctl daemon-reload')
                for d in (CACHE,S,T):
                    sh('if test -d '+d+'; then find '+d+' -xdev -depth -delete; fi; test ! -e '+d)
                sh('sync && mount -o remount,ro /')
                if recovered: recovery_health()
                else: healthy()
                update(cleanup=True,final_package=package(),final_failed=len(fails()))

if __name__=='__main__':
    _,endpoint,w,registration=sys.argv
    w=Path(w)
    run(endpoint,w,Path(registration),(w/'app-check.sh').read_text())
