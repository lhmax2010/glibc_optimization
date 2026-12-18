# TV-D overlay rollback and shared RELRO trial

**The document rehearsal passed. TV-D retained stock release 1.119.** The stock idle and playback measurements are complete. Only an RPM dry run was performed. A candidate installation, memory comparison and package rollback remain unverified.

## Delivery and rollback scope

TV-D matched both [registered identifiers](../task24/tv_glibc_facts.md) before privilege elevation on each connection. The TV verified all 23 delivery digests. The build marker identified 1.119.relro2. The four extracted runtime files and the original main package matched their independent references. The device performed all delivery checks. The RPMs and extracted payloads stayed on the device side.

R1 confirmed read and search access to the upper directory of the active root overlay. R2 checked the 351 paths listed by installed packages G01 and G03, including their parents, directory aliases and the database tree. The expanded inventory covered 510 distinct upper pathnames, including auxiliary checks. Five existed, all directories. The attribute viewer showed no opaque marker on those directories. The inventory contained no whiteout character devices.

| Scope | Observation before rehearsal | Consequence for recovery |
| --- | --- | --- |
| 350 package paths on the root overlay | No corresponding upper entries | Only entries introduced by the trial qualify for removal. Absence in the upper tree alone does not establish presence in the lower tree. |
| One package directory D01 | Directory on separate writable data mount M06 | An upper-tree comparison cannot detect changes here. |
| A01, the auxiliary cache in D01 | Existing regular file on M06, also in the [314-entry inventory](../task25/README.md#p1-6-backup-and-restore-checks) | Its contents and attributes require a separate check. |
| Package database | M06, one directory and 19 files | Database rollback is independent of upper-tree rollback. |

The installed package's post-uninstall action invokes the cache builder. In upstream glibc 2.40, [the cache builder can request an auxiliary save](https://github.com/bminor/glibc/blob/glibc-2.40/elf/ldconfig.c#L1231-L1237) and [the writer can rename a temporary file over the existing cache](https://github.com/bminor/glibc/blob/glibc-2.40/elf/cache.c#L992-L1027). That is a recovery risk. Whether the product transaction would change A01 is unverified.

## R3 document rehearsal

The controller backed up an unrelated 827-byte license document and checked its digest against the read-only image. It appended a marker through the merged mount and created a second, previously absent file. It verified both upper copies by digest and confirmed that the lower document was unchanged. The controller removed just those two entries and their two new empty parent directories, then requested a reboot.

| Check after a changed boot ID | Result |
| --- | --- |
| Document content and type | Original SHA-256 and size, regular file |
| Mode and numeric owner | Unchanged, 0644 and UID/GID 0/0 |
| Smack reader and visible extended attributes | Complete outputs matched |
| New path and new upper parents | Absent |
| R2 inventory | All 510 upper records matched. The 26 separately checked data-mount records matched on path, type, mode and inspected overlay flags. |

The result applies to these two inactive files across one reboot. [Linux OverlayFS documentation](https://docs.kernel.org/filesystems/overlayfs.html#changes-to-underlying-filesystems) describes live changes to a backing filesystem as unsupported, with undefined overlay behavior. It allows offline upper-tree changes. This rehearsal does not establish that an in-use loader, database or generated cache can be recovered by the same operation.

## P2 stock measurements

Each of the six sweeps followed a successful `sync` and `echo 3 > /proc/sys/vm/drop_caches`. The controller checked both commands before requesting smaps. Idle times are seconds since boot. Playback times are seconds since MFC STREAMON. The three readings in each scenario are successive samples on the same boot. They measure within-run variation. No between-boot replication was performed.

The player opened the verified [Task 21 clip](../task21/dedicated_tv_allocator_ab.md). The media service PID matched both the decoder and video sink events. STREAMON to EOS took 630.291 seconds, within the 630.3 ± 2 second window. The three target services ran during playback. S01 was inactive at idle and its main process exited successfully after playback. Its stop hook then exited with status 255, leaving the unit failed. One additional service, F06, appeared in the failed set during the stock run. Its cause is unverified. All six monitored dump directories contained zero regular files before and after playback. A complete inventory of all possible crash destinations is unverified.

The collector checked process start times on either side of each smaps read. System Pss sums all VMAs for stable, readable processes. RELRO Private_Dirty sums only attributed mappings from the [Task 23 scanner](../../../tools/relro_scan/scan.py#L331-L405). The controller read ARM ELF program headers from the running image for this build. It matched file paths and used unique device and inode matches for aliases within each capture. Unmatched mappings remain outside the RELRO subtotal.

| Scenario | Start (s) | PIDs attempted / stable / readable | Library paths matched / observed | System Pss (KiB) | Attributed RELRO Private_Dirty (KiB) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Idle | 481.67 | 325 / 324 / 108 | 1253 / 1256 | 398,920 | 96,628 |
| Idle | 530.67 | 327 / 326 / 107 | 1253 / 1255 | 396,071 | 95,668 |
| Idle | 580.60 | 326 / 325 / 106 | 1253 / 1255 | 392,585 | 94,608 |
| Playback | 60.14 | 331 / 329 / 107 | 1306 / 1308 | 450,246 | 98,660 |
| Playback | 300.28 | 326 / 326 / 108 | 1306 / 1308 | 450,470 | 98,680 |
| Playback | 600.26 | 327 / 326 / 107 | 1306 / 1308 | 450,343 | 98,660 |

| Stock scenario | System Pss median [range], KiB | RELRO Private_Dirty median [range], KiB |
| --- | ---: | ---: |
| Idle | 396,071 [392,585–398,920] | 95,668 [94,608–96,628] |
| Playback | 450,343 [450,246–450,470] | 98,660 [98,660–98,680] |

A second pass over the raw records reproduced every Pss sum. Unmatched library paths contributed 8–12 KiB of read-only Private_Dirty per sweep. Their RELRO portion is unknown. The idle Pss fell by 6,335 KiB between the first and third sweeps. Any later build comparison should match sampling offsets and include repeated boots.

## Installation decision

The two temporary rescue files matched the installed runtime digests. In a preflight drill, a retained interactive shell reported UID 0 both before and after a separate shell reported UID 5001. This tests session continuity with the original loader. Rescue commands after a failed upgrade remain unverified.

The S1 snapshot matched R2. An RPM test transaction for G01 and G03 returned status 0 with a post-transaction plugin hook failure warning. Its effect on an actual upgrade is unverified. No dependency or force override was used.

Installation stopped before the first write transaction. The standing 30-minute TV window left less than six minutes after the stock run, shorter than one required 630-second playback even before reboot and recovery. No extension or independent recovery of A01 had been approved at release. Before installing, reserve time for all boots and playback checks, verify an independent recovery path for A01, and review the plugin warning with the platform owner. The rehearsal alone cannot establish a safe system rollback.

## P3 policy review

The loaded policy had zero entries with the required dedicated object prefix in 6,987 lines, both before and after the rehearsal reboot. Neither the selection file nor the cache parent existed. [Patch 8](../../../patches/shared_relro/0008-arm-dedicated-smack-cache-labels.patch#L12-L47) validates the domain object label and transmute flag. The [reference provisioning service](../task18/evidence/provision_policy.sh) adds subject-to-object rules. No approved pre-existing policy for these domains was verified. P3 stayed off. Enabling it would require platform review of domain access, transmutation and isolation, with provisioning before participating services start. No policy or configuration was changed.

## Preflight and release

The candidate-disabled and candidate-enabled states remain **unverified**. All three pairwise Pss and RELRO Private_Dirty differences, the build-only effect, startup cost, cache hit rates and realized savings against the [Task 23 D1 ceiling of 15,256–15,260 KiB](../task23/domain_capmask_bounds.md) are unavailable. The stock measurements do not establish a sharing benefit. There was no installation delta S2 and no P4 database or file rollback to perform.

The controller removed the clip and rescue directory and verified their absence. The scoped upper inventory still matched S1. A final stock reboot cleared the observed S01 stop failure. S01 returned to inactive, S02 and S03 were running, and the failed-service list matched the initial five at the check. Both installed packages reported 1.119. All 314 manifest entries matched on content or link target where applicable, file type, mode, owner, Smack output and visible attributes. The 39 originally missing package paths remained absent. Neither selection file nor cache directory was present.

The full device session took 27 minutes 39 seconds. The controller disabled root access, verified UID 5001, confirmed targeted disconnect and released both locks. The USB drive can be removed.
