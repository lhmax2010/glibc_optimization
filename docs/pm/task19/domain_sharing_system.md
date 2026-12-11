# Same-domain shared RELRO system trial

All three enabled snapshots showed 13 resident RELRO pages shared by two processes in one non-root domain. At 4 KiB per page this represents 52 KiB of gross duplicate-page savings. The cache occupied 2,396 KiB of tmpfs blocks. The separate root loader control failed after sampling, triggering the verified stock rollback. The trial used the Task 18 policy RPM and its 30-library selection. [Package receipt](../task18/evidence/policy_build.json) · [System receipt](evidence/trial.json) · [TV plan](tv_allocator_ab_plan.md)

## Isolation and controls

Before enabling the loader, the driver started the policy service while the loader selection file was absent. It compared the full rule sets and verified actual cache access with capability-free processes. Peer probes used the same UID and GID with a different Smack subject label. One probe attempted to enter the cache directory and read the owner-created file. The corrected capability check reads the probe shell’s own status. A second isolation check ran after enabling and rebooting. [Isolation driver](../task18/evidence/policy_trial.py) · [Policy provisioning](../task18/evidence/provision_policy.sh)

| Verification | Same-domain checks passed | Peer reads and traversal denied |
| --- | ---: | ---: |
| pre enable | 3 | 7 |
| enabled boot | 3 | 7 |

The rule export contained 926 stock rules. The only changes after provisioning were 12 trial grants. The comparison found 0 stock removals. The on-disk rule files retained their initial hashes. The rollback archives and original exports remain private. The known stock failure set and critical-unit checks follow Task 17. [Policy and service results](evidence/trial.json) · [Stock controls](../task17/evidence/stock.json)

## Measurement

The idle bracket was 300.1 seconds. Capture starts were 0.0 / 145.8 / 290.9 seconds from the first enabled capture.

The stock ceiling joins the self-relative ELF pages to fresh UID and Smack observations. 9 files were matched by the original RPM payload SHA-256 when the archived inode changed. 0 libraries remained unclassified. The label-only designs exclude and include root, respectively. The stricter subtotals add the GID, capability and secure-execution checks. 0 root and 12 non-root processes passed the sampled credential checks. [Ceiling script](../task18/evidence/domain_ceiling.py) · [Fresh stock ceiling](evidence/ceiling.json)

| Design | Label-based ceiling, all libraries (KiB) | Selected 30 (KiB) | Eligible-credential subtotal (KiB) | Eligible-credential subtotal, selected 30 (KiB) |
| --- | ---: | ---: | ---: | ---: |
| 1 | 1,252 | 1,232 | 88 | 84 |
| 2 | 1,780 | 1,740 | 88 | 84 |

| Rank | Design 1 | KiB | Design 2 | KiB |
| ---: | --- | ---: | --- | ---: |
| 1 | B0135 | 220 | B0083 | 252 |
| 2 | B0083 | 156 | B0135 | 220 |
| 3 | B0216 | 144 | B0216 | 204 |
| 4 | B0204 | 96 | B0204 | 136 |
| 5 | B0101 | 88 | B0432 | 128 |
| 6 | B0432 | 88 | B0101 | 120 |
| 7 | B0054 | 52 | B0054 | 88 |
| 8 | B0275 | 52 | B0275 | 84 |
| 9 | B0117 | 48 | B0253 | 80 |
| 10 | B0206 | 48 | B0117 | 68 |
| 11 | B0219 | 48 | B0206 | 68 |
| 12 | B0253 | 48 | B0219 | 68 |
| 13 | B0295 | 48 | B0295 | 68 |
| 14 | B0398 | 40 | B0398 | 56 |
| 15 | B0090 | 12 | B0090 | 24 |
| 16 | B0231 | 12 | B0351 | 24 |
| 17 | B0076 | 8 | B0076 | 20 |
| 18 | B0344 | 8 | B0231 | 16 |
| 19 | B0351 | 8 | B0385 | 12 |
| 20 | B0407 | 8 | B0242 | 8 |
| 21 | B0294 | 4 | B0344 | 8 |
| 22 | B0296 | 4 | B0407 | 8 |
| 23 | B0385 | 4 | B0294 | 4 |
| 24 | B0431 | 4 | B0296 | 4 |
| 25 | B0435 | 4 | B0431 | 4 |
| 26 | B0001 | 0 | B0435 | 4 |
| 27 | B0002 | 0 | B0481 | 4 |
| 28 | B0003 | 0 | B0001 | 0 |
| 29 | B0004 | 0 | B0002 | 0 |
| 30 | B0005 | 0 | B0003 | 0 |

| State | Reads / attempts | System Pss (KiB) | RELRO Private_Dirty (KiB) | RELRO Pss (KiB) | Cache (KiB) | Failed units |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| stock | 194 / 196 | 109,356 | 16,596 | 17,546 | — | None |
| disabled | 212 / 215 | 111,425 | 15,732 | 16,670 | 0 | D01 |
| enabled-1 | 189 / 192 | 106,240 | 16,260 | 17,266 | 2,396 | None |
| enabled-2 | 195 / 197 | 106,740 | 16,216 | 17,222 | 2,396 | None |
| enabled-3 | 194 / 196 | 106,936 | 16,260 | 17,266 | 2,396 | None |
| restored, package and services verified | — | — | — | — | — | D01 |

| Selected library | Image-backed page mappings | Image-mapping processes | File page offsets with multiple mappers | Resident shared image KiB | Processes reporting resident sharing |
| --- | ---: | ---: | ---: | ---: | ---: |
| B0001 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0004 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0005 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0054 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0056 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0076 | 2 / 2 / 2 | 2 / 2 / 2 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0083 | 27 / 27 / 27 | 9 / 9 / 9 | 3 / 3 / 3 | 24 / 24 / 24 | 2 / 2 / 2 |
| B0090 | 2 / 2 / 2 | 2 / 2 / 2 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0101 | 19 / 19 / 19 | 7 / 7 / 7 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0117 | 19 / 19 / 19 | 11 / 11 / 11 | 1 / 1 / 1 | 8 / 8 / 8 | 2 / 2 / 2 |
| B0134 | 22 / 22 / 22 | 1 / 1 / 1 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0135 | 165 / 165 / 165 | 3 / 3 / 3 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0203 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0204 | 18 / 18 / 18 | 9 / 9 / 9 | 2 / 2 / 2 | 16 / 16 / 16 | 2 / 2 / 2 |
| B0206 | 8 / 8 / 8 | 8 / 8 / 8 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0208 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0216 | 36 / 36 / 36 | 8 / 8 / 8 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0219 | 14 / 14 / 14 | 8 / 8 / 8 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0230 | 22 / 22 / 22 | 2 / 2 / 2 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0231 | 3 / 3 / 3 | 3 / 3 / 3 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0253 | 10 / 10 / 10 | 10 / 10 / 10 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0275 | 9 / 9 / 9 | 9 / 9 / 9 | 1 / 1 / 1 | 8 / 8 / 8 | 2 / 2 / 2 |
| B0295 | 9 / 9 / 9 | 9 / 9 / 9 | 1 / 1 / 1 | 8 / 8 / 8 | 2 / 2 / 2 |
| B0300 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0326 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0344 | 10 / 10 / 10 | 2 / 2 / 2 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0351 | 8 / 8 / 8 | 5 / 5 / 5 | 1 / 1 / 1 | 8 / 8 / 8 | 2 / 2 / 2 |
| B0398 | 6 / 6 / 6 | 6 / 6 / 6 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0407 | 2 / 2 / 2 | 1 / 1 / 1 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| B0432 | 36 / 36 / 36 | 9 / 9 / 9 | 4 / 4 / 4 | 32 / 32 / 32 | 2 / 2 / 2 |

| Sample | Domain | User | Root | Image-backed page mappings | Image-mapping processes | File page offsets with multiple mappers | Cache KiB |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| enabled-1 | A001 | U001 | False | 21 | 1 | 0 | 152 |
| enabled-1 | A002 | U002 | False | 34 | 1 | 0 | 220 |
| enabled-1 | A003 | U003 | False | 26 | 1 | 0 | 152 |
| enabled-1 | A004 | U004 | False | 89 | 1 | 0 | 424 |
| enabled-1 | A005 | U005 | False | 24 | 1 | 0 | 140 |
| enabled-1 | A006 | U006 | False | 137 | 2 | 13 | 576 |
| enabled-1 | A007 | U007 | False | 3 | 1 | 0 | 20 |
| enabled-1 | A008 | U008 | False | 58 | 1 | 0 | 392 |
| enabled-1 | A009 | U009 | False | 28 | 1 | 0 | 164 |
| enabled-1 | A010 | U010 | False | 27 | 1 | 0 | 156 |
| enabled-1 | A011 | U011 | False | 0 | 0 | 0 | 0 |
| enabled-1 | A012 | U012 | True | 0 | 0 | 0 | 0 |
| enabled-2 | A001 | U001 | False | 21 | 1 | 0 | 152 |
| enabled-2 | A002 | U002 | False | 34 | 1 | 0 | 220 |
| enabled-2 | A003 | U003 | False | 26 | 1 | 0 | 152 |
| enabled-2 | A004 | U004 | False | 89 | 1 | 0 | 424 |
| enabled-2 | A005 | U005 | False | 24 | 1 | 0 | 140 |
| enabled-2 | A006 | U006 | False | 137 | 2 | 13 | 576 |
| enabled-2 | A007 | U007 | False | 3 | 1 | 0 | 20 |
| enabled-2 | A008 | U008 | False | 58 | 1 | 0 | 392 |
| enabled-2 | A009 | U009 | False | 28 | 1 | 0 | 164 |
| enabled-2 | A010 | U010 | False | 27 | 1 | 0 | 156 |
| enabled-2 | A011 | U011 | False | 0 | 0 | 0 | 0 |
| enabled-2 | A012 | U012 | True | 0 | 0 | 0 | 0 |
| enabled-3 | A001 | U001 | False | 21 | 1 | 0 | 152 |
| enabled-3 | A002 | U002 | False | 34 | 1 | 0 | 220 |
| enabled-3 | A003 | U003 | False | 26 | 1 | 0 | 152 |
| enabled-3 | A004 | U004 | False | 89 | 1 | 0 | 424 |
| enabled-3 | A005 | U005 | False | 24 | 1 | 0 | 140 |
| enabled-3 | A006 | U006 | False | 137 | 2 | 13 | 576 |
| enabled-3 | A007 | U007 | False | 3 | 1 | 0 | 20 |
| enabled-3 | A008 | U008 | False | 58 | 1 | 0 | 392 |
| enabled-3 | A009 | U009 | False | 28 | 1 | 0 | 164 |
| enabled-3 | A010 | U010 | False | 27 | 1 | 0 | 156 |
| enabled-3 | A011 | U011 | False | 0 | 0 | 0 | 0 |
| enabled-3 | A012 | U012 | True | 0 | 0 | 0 | 0 |

- RELRO Private_Dirty increased by 528 KiB from disabled to median enabled.
- RELRO Pss increased by 596 KiB from disabled to median enabled.
- System Pss decreased by 4,685 KiB from disabled to median enabled.

Multiple-mapper offsets are deduplicated by cache domain, device, inode and file offset and require distinct PIDs. They do not imply that every offset was resident in both processes. Shared-resident KiB sums the shared fields reported for each mapping. Pss apportions resident bytes across mappers. Per-domain cache sizes are allocated tmpfs blocks. The disabled-to-enabled differences include differences between boots and process populations. These totals and the ceilings are overlapping observations. [System counts and per-domain attribution](evidence/memory.json) · [Accounting](../task18/evidence/account_trial.py)

The same 447 image-backed page mappings appeared in every enabled snapshot. Domain A006 was the only domain with multiple image mappers. It had two such processes, 13 common file page offsets and 104 KiB summed across their shared-resident smaps fields. This accounts for two resident mappings of each 4 KiB page. The 52 KiB saved against two private copies represents 4.2% of the selected design 1 ceiling, 3.0% of design 2, and 61.9% of the 84 KiB credential-filtered ceiling for either design. This estimate excludes the cost of creating and retaining images. The system Pss difference spans distinct boot populations and cannot establish a net system saving. [Sample-level accounting](evidence/memory.json) · [Stock ceilings](evidence/ceiling.json)

The root domain had no image mappings in the system samples. After the third capture, the separate capability-free root control exited successfully but did not emit the loader statistics required to verify sharing. The driver triggered rollback before the second control. Root loader sharing remains unverified. The same-domain cache-access probes above tested file access separately. Product deployment requires review by the platform Smack policy owner. [Control and rollback receipt](evidence/trial.json) · [Probe implementation](../task18/evidence/policy_trial.py)

To regenerate the tables from the public JSON, run `python3 docs/pm/task18/evidence/tables.py --directory docs/pm/task19/evidence` from the repository root.

## Restoration

The post-reboot stock manifest matched the pre-install manifest. It covered 48 files and directories and verified that 17 previously absent RPM paths remained absent.
The restored live Smack set and on-disk file hashes matched the stock backups. The driver removed the trial rules file, cache directories, unit and watchdog.
The driver verified ordinary privileges and disconnected the dedicated board after a 1088-second session.

[Recovery receipt](evidence/trial.json) · [Original static recovery](../task15/system_trial.md#package-and-recovery-preparation)
