# Dedicated-board system installation trial

## Installation and recovery gates

The installed package recorded in Task 13 was glibc 2.40-1.14. Its RPM metadata identifies public Tizen glibc revision `d319f41bce39dbfc2e2c874c55216344dd337b2d`. The isolated v2 loader used revision `d560c22199256bfa7e581e28534aaafa9ec5cddf`. The two revisions require separate build receipts. [Installed package](../task13/evidence/registration.json) · [Isolated build](../task12/evidence/build.json)

The PM approved a retained shell up to the first reboot and a boot-time recovery timer thereafter. Before installing a trial RPM, the original system must retain its verified network identity across a test reboot. Each experimental boot must be armed for automatic restoration and reboot at ten minutes unless confirmed. The timer depends on the kernel reaching systemd and the service being able to execute the static helper. Post-reboot SDB checks alone cannot establish recovery coverage for an early boot failure.

The ceiling is a whole-board upper bound. The isolated prototype admits cooperating processes with an owner-private cache and skips secure execution. A system-wide configuration would also have to enforce cache ownership and isolation between security domains. The aggregate ceiling does not establish how much a deployment preserving those boundaries would save. [Prototype ownership and secure-execution checks](../../../patches/shared_relro/0002-arm-identity-reservation.patch) · [Dedicated-board ceiling](../task14/board_ceiling.md)

For comparison, the three Task 13 idle snapshots recorded system Pss of 169,808, 169,411 and 169,365 KiB, with library RELRO Pss of 22,050, 22,050 and 22,082 KiB. These are historical readings from the stock installation. A disabled trial boot requires its own measurement so that image drift and reboot effects remain visible. [Three capture totals and coverage](../task13/board_baseline.md#baseline)

## Package and recovery preparation

The system variant reads a root-owned SONAME list at `/etc/glibc-shared-relro.conf`. A missing or invalid list leaves the loader on its ordinary relocation path. The boot-local parent directory is `/run/shared-relro`. Cache selection checks the real, effective and saved credentials, Linux capabilities, owner-only directory permissions and the mandatory access-control label. Root, secure execution, credential transitions and unsupported labels take the ordinary path. The measured ceiling combines processes that the package deliberately handles in separate domains. [System-mode patch](../../../patches/shared_relro/0006-arm-system-config.patch)

The static ARM recovery helper embeds paths from the stock package inventory. A private stock tree anchors each saved inode. A second set of hard links supplies the rename sources. The helper replaces each file atomically and syncs both parent directories. On retry, a consumed source is accepted only if the destination already matches the stock inode. The test covers a regular file, a symlink, interrupted recovery and a destination with the wrong inode. [Helper](evidence/restore.c) · [Build and QEMU check](evidence/build_restore.py)

The board uses different filesystems for the runtime and the trial state under `/var`. The recovery slots therefore live on the runtime filesystem. Preflight checks compare the device number of every target parent to its slot and verify that the slot and its stock anchor identify the same inode. The separate control directory holds the original RPM, SHA-256 inventory and watchdog state. [Backup and same-filesystem checks](evidence/backup.sh) · [Manifest calculation](evidence/manifest.sh)

## Stock network reboot

ConnMan already stored the assigned IPv4 address, prefix and gateway as a persistent manual configuration on the active Ethernet service. A systemd link file pins the observed MAC to the adapter's device path. On the next stock boot the host reconnected to the same endpoint and verified the same registered board, MAC, IPv4 configuration and failed-unit list. Udev reported that it had selected the new link file. The approved link file remains on the device. The private backup holds the original network settings and their SHA-256. [Stock reboot receipt](evidence/network.json) · [Network procedure](evidence/network.py) · [ConnMan provisioning fields](https://manpages.debian.org/experimental/connman/connman-service.config.5.en.html)

A fresh stock boot mounted the root filesystem read-only. The temporary network guard had already been disarmed. Its removal required a temporary read/write remount, followed by a verified read-only remount. The RPM watchdog has a separate static helper for this condition. It accepts no arguments and checks the armed marker, confirmation marker and root filesystem type before making a read-only ext4 root writable. The rollback executable itself only handles the file renames and directory syncs. [Mount preparation](evidence/prepare_restore.c) · [Watchdog unit](evidence/watchdog.service) · [Timer](evidence/watchdog.timer)

The archived original RPM matched the installed version, architecture, source revision, signed-header payload identifier and complete RPM file dump. Both packages list the same 65 paths. Before the transaction, all existing package paths were copied with permissions, extended attributes and symlinks, and the two SHA-256 inventories matched. Seventeen RPM entries were already absent on this image. The recovery build used the 45 present regular files and symlinks, including the live loader cache. The driver checks the absent set separately. [Package digests](evidence/build.json) · [Recovery test](evidence/recovery.json) · [Backup procedure](evidence/backup.sh)

Before reboot, the trial RPM passed the package manager's transaction check. The system service manager executed the static recovery probe and the static helper remounted the stock read-only root as required. With the trial installed and the selection file absent, three fresh SDB shells ran successfully, the RPM and service queries succeeded, the Tizen application manager accepted the same launch request as on stock, and an installed runtime client returned its expected version. The application-manager check verifies a launch response with a positive PID. It does not establish continued GUI residency. The retained shell was verified before the transaction and remained open until reboot. [Trial procedure](evidence/trial.py) · [Retained shell protocol](evidence/retained.py)

In the first installed control boot, the number of failed units changed from one to zero. The trial stopped before enabling sharing because the failed-unit sets differed. It reinstalled stock, restored the file inventory and rebooted. That fresh stock boot also had zero failed units. Its service manager reported running, the previously failed diagnostic reported success, and the runtime files matched their pre-install SHA-256 values. This was a change in the control population. No new critical-service failure was observed. The repeat uses a freshly verified stock control and still requires exact failed-unit agreement. [Stock verification after the first control](evidence/first_control.json)

## System measurements and stop condition

On the repeat, the freshly restored stock control and the disabled experimental boot each had zero failed units. The disabled boot had 51 processes with executable links, compared with 49 before installation. On the enabled boot, the manager again listed the integrity diagnostic (D01) as failed. The trial began rollback at that check, before the idle window. D01 had also failed on the initial stock image and was failed again on the final stock boot. These observations do not isolate the cause. The retained journal index did not contain the enabled boot ID. [Run receipt](evidence/trial.json) · [Stock reboot control](evidence/first_control.json)

| State | Processes with executable | System Pss (KiB) | RELRO Private_Dirty (KiB) | RELRO Pss (KiB) | Image-backed page mappings | Cache (KiB) | Failed units | Boot (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| disabled | 51 | 113340 | 18092 | 19218 | 0 | 0 | 0 | unavailable |
| Enabled boot, stopped at service check | — | — | — | — | — | — | 1 | — |
| restored | 50 | 114510 | 17800 | 18922 | 0 | 0 | 1 | unavailable |

The enabled boot stopped before smaps and image-directory sampling. Per-library mapped and resident shared-page counts are unavailable for all 30 selected aliases.

The disabled snapshot included 213 complete smaps reads out of 214 attempts. The restored snapshot included 215 out of 216. System Pss sums each complete process once. Library RELRO accounting uses the program headers captured on the corresponding boot. Boot duration was unavailable from the board's systemd timing command. [Per-library and system counters](evidence/memory.json) · [Accounting script](evidence/memory.py) · [Tables](evidence/tables.py)

Task 13's idle system Pss ranged from 169,365 to 169,808 KiB. Both control readings here were lower. Their different process populations and sampling times prevent attributing that difference to the experimental loader. The dedicated-board ceiling was 6,992–6,996 KiB. Without an enabled sample, neither a system-level saving nor a fraction of the ceiling realized can be reported. [Task 13 baseline](../task13/board_baseline.md#baseline) · [Dedicated-board ceiling](../task14/board_ceiling.md#results)

## Final state

The stock RPM was reinstalled, its files restored and the board rebooted. The post-reboot SHA-256 manifest matched the pre-install manifest byte for byte. The 17 initially absent entries were still absent. The basic system target and wired network service were active. D01 was the sole failed unit, as on the initial stock image. The stock root was verified read-only, temporary trial and backup directories, watchdog units, timer link, selection file and cache were absent, and the approved network pin remained. Ordinary privileges and targeted disconnect were verified. The watchdog's dispatch and mount preparation were tested on stock. The host initiated both rollbacks over the verified device connection. No boot was deliberately left unconfirmed to trigger the timer. [Restoration checks](evidence/restoration.json) · [Device sessions](evidence/sessions.json) · [Final snapshot procedure](evidence/restored_snapshot.py)

## Repeat with revised stop rule

The repeat stopped at device identification, before the first stock reboot. The endpoint responded, but its device-tree hardware identifier differed from the private Task 13 registration and the identifier verified at the Task 15 installation. The host closed the targeted connection and verified disconnection. The sole device-shell operation read the identifier. The session made no privilege change, wrote no files, installed no package and requested no reboot. A fresh confirmation of the dedicated board's identity and endpoint is needed before installation. [Identity check and disconnect procedure](evidence/transport.py) · [Repeat receipt](../task16/evidence/session.json)

The revised rule calls for two stock reboots. Their failed-unit sets, together with the historical D01 observation, would define known stock failures. Critical service failures or newly failed units would trigger journal capture and stock restoration. The identity check preceded those controls, so this session produced no new failure sets or service-health observations. [Stock control procedure](../task16/evidence/stock.py) · [Historical stock restoration](evidence/restoration.json)

| Requested repeat state | Observations collected | Interpretation |
| --- | ---: | --- |
| New stock controls | 0 of 2 reboots | No new stock domain or service census |
| Installed, sharing disabled | 0 of 1 snapshots | No repeat control for Pss or RELRO |
| Installed, sharing enabled | 0 of 3 snapshots | Shared pages, consumers, cache occupancy and domain breakdown unavailable |
| Restored after repeat | No installation | Last verified stock manifest is from Task 15 |

Task 15's earlier disabled and restored observations remain in the preceding table. A comparison of actual repeat savings with design 1 requires a measured enabled state and a matching control. The historical UID data support a ceiling estimate only. [Domain coverage](../task16/domain_coverage.md)
