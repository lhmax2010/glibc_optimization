# TV-D shared RELRO trial and rollback

**Keep sharing disabled on TV-D.** The installed policy grants a second label under the same account the access that this design requires the platform to deny. The trial stopped at the domain D01 admission check. No cache image, selection file or preparation unit was deployed. Enabled savings, hit rates, fallback counts and startup costs remain **unverified**.

Three independent disabled boots reproduced the stock domain D01 RELRO Private_Dirty medians exactly. The system median changed by −10 KiB at idle and 0 KiB during playback. System Pss rose by 5,803.5 and 4,373 KiB respectively. The disabled and stock Pss ranges overlap in both scenes. TV-D returned to the original runtime and passed the file, directory and package checks below.

## Delivery and build provenance

TV-D matched both registered identifiers on each connection. The device verified all 23 manifest entries before staging, again before installation and again before database rollback. The report header selected the requested third build and the candidate loader had the configuration string marker. All package data stayed on TV-D and its USB medium.

The following comparison completes the original-package check in [Task 28](../task28/README.md). It compares the image note recorded in Task 28 with the original payload notes supplied in the delivery report. Object aliases in this table refer to binaries.

| Object | Image ID vs corresponding original payload | Interpretation by the requested build-ID criterion |
| --- | --- | --- |
| R01 | Equal | Same build identity |
| R02 | Different for the default payload | Same build identity as the alternate performance payload |
| R05 | Equal | Same build identity |
| R06 | Equal | Same build identity |
| R07 | Equal | Same build identity |

All five image IDs therefore have a match in the original delivery. The default R02 file alone would give the wrong answer about the availability of a matching build. The image R02 file measured 1,429,552 bytes, versus 1,852,896 for the matching alternate and 1,853,180 for the default. Build IDs establish the correspondence under this criterion. The exact image processing steps and the cause of each size reduction remain unverified.

## Installation and the domain decision

The two installed subpackages alone were upgraded through the ordinary RPM transaction. Dependency and conflict checks stayed active. The controller verified the retained original A01 hard link, a separate standby copy, the rescue runtime digests and the open recovery shell before installation. A new ordinary shell listed the root directory successfully immediately after installation. Both active runtime digests then matched the candidate. S1 and S2 covered the same 510 upper paths. The wider tree comparison found 431 additions and no removals.

**Domain D01** is the process group from [Task 29](../task29/README.md). **Directory D01** is the separate package-managed directory from [Task 27](../task27/README.md). The latter has no role in cache selection.

The read-only check after T03 evaluated the exact proposed path permissions before creating the boot unit. [Patch 0010](../../../patches/shared_relro/0010-arm-same-label-cache.patch) uses the ordinary subject label for the private directory. Its parent would be root-owned at 0711 and the child owned by the domain account at 0700. The [Smack access rules](https://docs.kernel.org/admin-guide/LSM/Smack.html#smack-access-rules) apply independently of the loader's choice of directory.

| Admission evidence | Observed result |
| --- | --- |
| Same account under another label | Three D02 processes had the D01 account and group, zero effective, permitted and inheritable capabilities, and the same mount namespace as PID 1. |
| Parent search | The device policy query allowed D02 to search both the runtime mount label and the planned parent label. |
| Child and file label | The loaded rule granted D02 read, write and execute on the D01 label. The device policy query returned 1 for each and 1 for the combined request. The D01 control also returned 1. |
| Directory owner check | The proposed owner mode admits that same account. The two labels do not select different Unix owner bits. |
| Selection absent | No selection file or cache tree was present on any disabled boot. The trial did not observe an enabled lookup. |

These results fail the required policy isolation before any cache content exists. The D01 stop rule took precedence over installing the preparation unit and selecting a library. No policy changed. D02 and D04 were not selected as additional producers. No test process created files. Actual file access, address disclosure and use by a rejected process are **unverified**. No attempt was made to access another domain's data.

Boot ordering also remains unverified. Two observed consumers started at 10.69 and 10.72 s with default dependencies disabled, before the system initialization target at 11.82 s. The local filesystem target was active at 4.58 s. The controller could not verify a policy-ready unit or a complete ordering for every consumer. A future design needs a verified policy-ready event before provisioning and explicit ordering before the earliest consumers.

| Remaining acceptance item | Status |
| --- | --- |
| Provisioned owner, mode, label and absent transmute | Unverified. No preparation unit or directory was created. |
| Same-domain publication, consumption and forced fallback | Unverified. No single-library trial followed the failed check. |
| Direct access across labels and UIDs, credential changes, secure execution and capabilities | Unverified on live fixtures. The policy result above suffices to withhold enablement. |
| Existing mapping lifetime and address confidentiality | Unverified. No mappings or records were published. |
| Enabled boots and comparisons | Skipped under the D01 stop rule. The historical 14,660–14,664 KiB D1 ceiling remains an estimate. The realized fraction is unknown. |

## Measurement method

B01–B04 are the archived Task 29 stock boots. T01–T03 are new candidate boots with sharing disabled. E denotes the skipped enabled arm. R denotes the restored arm, with one **restored boot** V01. Each new measurement boot had a distinct boot ID. The restored measurement followed a separate rollback verification boot.

The Task 29 workload and collector files matched byte for byte. The ordinary account launched and closed the same clip. The controller used the same privilege changes, MFC process check, sink event and timing targets. Before each of the 24 new sweeps, it ran `sync` and wrote 3 to `/proc/sys/vm/drop_caches`, checking success before reading memory. All 24 archived sweeps also had a successful drop record. Idle offsets use boot time. Playback offsets use the media process's MFC STREAMON. The timing table shows sweep starts.

Each sweep retains readable processes with matching start ticks across the read. Pss is the sum of integer per-mapping values. Rollups were collected separately. The [RELRO scanner](../../../tools/relro_scan/) used each boot's ARM program headers and matched file identities as in Task 27. RELRO denotes attributed Private_Dirty in KiB. Unattributed mappings contribute to system Pss but have no inferred RELRO value. Replaying stock reproduced all eight published scene medians for system, assembly and assembly-excluded Pss.

- D01 includes every readable member with the matching effective UID and label. D01 D1 further requires zero effective capabilities. D01 screened also requires matching real, effective and saved IDs, the selected group and zero permitted and inheritable capabilities. Screening alone cannot establish loader admission.
- The three domain columns are nested subsets of the system column. All other memory columns are Pss. Assembly mappings use the Task 28 classification. Heap plus anonymous and system less assemblies are calculated within each sweep before taking medians.
- Each boot contributes one median of three observations per scene. Group cells show the median of those boot medians and their minimum–maximum range. Contrasts subtract group medians. R has one observation per scene. Independent column medians need not add up.

## Boot medians in KiB

| Boot | Scene | RELRO | D01 | D01 D1 | D01 screened | Pss | Pss excl. assemblies | Heap + anon. | Assemblies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B01 | Idle | 95,696 | 34,236 | 23,948 | 23,148 | 396,236 | 390,176 | 60,804 | 6,060 |
| B01 | Playback | 98,660 | 33,168 | 22,880 | 22,080 | 452,730 | 446,670 | 104,560 | 6,060 |
| B02 | Idle | 95,304 | 34,236 | 23,948 | 23,148 | 401,525 | 393,390 | 64,021 | 8,135 |
| B02 | Playback | 98,288 | 33,168 | 22,880 | 22,080 | 455,318 | 447,183 | 103,157 | 8,135 |
| B03 | Idle | 95,696 | 34,236 | 23,948 | 23,148 | 395,773 | 392,761 | 63,404 | 3,012 |
| B03 | Playback | 98,660 | 33,168 | 22,880 | 22,080 | 450,090 | 447,078 | 104,256 | 3,012 |
| B04 | Idle | 95,676 | 34,236 | 23,948 | 23,148 | 402,998 | 395,466 | 63,625 | 7,532 |
| B04 | Playback | 98,660 | 33,168 | 22,880 | 22,080 | 456,865 | 449,333 | 103,397 | 7,532 |
| T01 | Idle | 95,676 | 34,236 | 23,948 | 23,148 | 404,742 | 395,830 | 64,492 | 8,912 |
| T01 | Playback | 98,660 | 33,168 | 22,880 | 22,080 | 459,458 | 450,546 | 103,676 | 8,912 |
| T02 | Idle | 95,304 | 34,236 | 23,948 | 23,148 | 399,177 | 392,033 | 61,572 | 7,144 |
| T02 | Playback | 98,288 | 33,168 | 22,880 | 22,080 | 453,553 | 446,409 | 101,428 | 7,144 |
| T03 | Idle | 95,676 | 34,236 | 23,948 | 23,148 | 404,684 | 401,316 | 67,504 | 3,368 |
| T03 | Playback | 98,660 | 33,168 | 22,880 | 22,080 | 458,397 | 455,029 | 108,968 | 3,368 |
| V01 | Idle | 95,304 | 34,236 | 23,948 | 23,148 | 400,486 | 392,536 | 62,108 | 7,950 |
| V01 | Playback | 98,288 | 33,168 | 22,880 | 22,080 | 454,778 | 446,828 | 104,000 | 7,950 |

## Between-boot medians, ranges and contrasts in KiB

### Idle

| Metric | B | T | E | R | T − B | E − T | E − B | R − B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RELRO | 95,686 (95,304–95,696) | 95,676 (95,304–95,676) | Unverified | 95,304 (95,304–95,304) | -10 | Unverified | Unverified | -382 |
| D01 | 34,236 (34,236–34,236) | 34,236 (34,236–34,236) | Unverified | 34,236 (34,236–34,236) | 0 | Unverified | Unverified | 0 |
| D01 D1 | 23,948 (23,948–23,948) | 23,948 (23,948–23,948) | Unverified | 23,948 (23,948–23,948) | 0 | Unverified | Unverified | 0 |
| D01 screened | 23,148 (23,148–23,148) | 23,148 (23,148–23,148) | Unverified | 23,148 (23,148–23,148) | 0 | Unverified | Unverified | 0 |
| Pss | 398,880.5 (395,773–402,998) | 404,684 (399,177–404,742) | Unverified | 400,486 (400,486–400,486) | +5,803.5 | Unverified | Unverified | +1,605.5 |
| Pss excl. assemblies | 393,075.5 (390,176–395,466) | 395,830 (392,033–401,316) | Unverified | 392,536 (392,536–392,536) | +2,754.5 | Unverified | Unverified | -539.5 |
| Heap + anon. | 63,514.5 (60,804–64,021) | 64,492 (61,572–67,504) | Unverified | 62,108 (62,108–62,108) | +977.5 | Unverified | Unverified | -1,406.5 |
| Assemblies | 6,796 (3,012–8,135) | 7,144 (3,368–8,912) | Unverified | 7,950 (7,950–7,950) | +348 | Unverified | Unverified | +1,154 |

### Playback

| Metric | B | T | E | R | T − B | E − T | E − B | R − B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RELRO | 98,660 (98,288–98,660) | 98,660 (98,288–98,660) | Unverified | 98,288 (98,288–98,288) | 0 | Unverified | Unverified | -372 |
| D01 | 33,168 (33,168–33,168) | 33,168 (33,168–33,168) | Unverified | 33,168 (33,168–33,168) | 0 | Unverified | Unverified | 0 |
| D01 D1 | 22,880 (22,880–22,880) | 22,880 (22,880–22,880) | Unverified | 22,880 (22,880–22,880) | 0 | Unverified | Unverified | 0 |
| D01 screened | 22,080 (22,080–22,080) | 22,080 (22,080–22,080) | Unverified | 22,080 (22,080–22,080) | 0 | Unverified | Unverified | 0 |
| Pss | 454,024 (450,090–456,865) | 458,397 (453,553–459,458) | Unverified | 454,778 (454,778–454,778) | +4,373 | Unverified | Unverified | +754 |
| Pss excl. assemblies | 447,130.5 (446,670–449,333) | 450,546 (446,409–455,029) | Unverified | 446,828 (446,828–446,828) | +3,415.5 | Unverified | Unverified | -302.5 |
| Heap + anon. | 103,826.5 (103,157–104,560) | 103,676 (101,428–108,968) | Unverified | 104,000 (104,000–104,000) | -150.5 | Unverified | Unverified | +173.5 |
| Assemblies | 6,796 (3,012–8,135) | 7,144 (3,368–8,912) | Unverified | 7,950 (7,950–7,950) | +348 | Unverified | Unverified | +1,154 |

## Timing and coverage

| Boot | Scene | Start offsets (s) | Readable processes | D01 screened |
| --- | --- | --- | --- | --- |
| B01 | Idle | 481.36 / 530.74 / 580.58 | 108 / 108 / 106 | 23 / 22 / 21 |
| B01 | Playback | 60.20 / 300.22 / 600.17 | 107 / 107 / 107 | 21 / 21 / 21 |
| B02 | Idle | 481.51 / 530.57 / 580.58 | 107 / 106 / 105 | 23 / 22 / 21 |
| B02 | Playback | 60.17 / 300.15 / 600.25 | 106 / 106 / 106 | 21 / 21 / 21 |
| B03 | Idle | 481.38 / 530.56 / 580.56 | 108 / 108 / 106 | 23 / 22 / 21 |
| B03 | Playback | 60.22 / 300.22 / 600.17 | 107 / 107 / 107 | 21 / 21 / 21 |
| B04 | Idle | 481.44 / 530.60 / 580.57 | 108 / 107 / 106 | 23 / 22 / 21 |
| B04 | Playback | 60.16 / 300.17 / 600.18 | 107 / 107 / 107 | 21 / 21 / 21 |
| T01 | Idle | 481.40 / 530.63 / 580.60 | 108 / 107 / 106 | 23 / 22 / 21 |
| T01 | Playback | 60.14 / 300.22 / 600.20 | 107 / 107 / 107 | 21 / 21 / 21 |
| T02 | Idle | 481.53 / 530.65 / 580.60 | 107 / 106 / 105 | 23 / 22 / 21 |
| T02 | Playback | 60.15 / 300.18 / 600.22 | 106 / 106 / 106 | 21 / 21 / 21 |
| T03 | Idle | 481.36 / 530.58 / 580.60 | 108 / 107 / 106 | 23 / 22 / 21 |
| T03 | Playback | 60.15 / 300.19 / 600.18 | 107 / 107 / 107 | 21 / 21 / 21 |
| V01 | Idle | 481.30 / 530.75 / 580.60 | 107 / 106 / 105 | 23 / 22 / 21 |
| V01 | Playback | 60.15 / 300.22 / 600.22 | 106 / 106 / 106 | 21 / 21 / 21 |

| Boot | MFC to sink EOS (s) | Failed at boot | Failed after playback | Visible dump files across checks |
| --- | --- | --- | --- | --- |
| T01 | 630.341 | 5 | 7 | 0 |
| T02 | 630.277 | 5 | 7 | 0 |
| T03 | 630.285 | 5 | 7 | 0 |
| V01 | 630.359 | 5 | 7 | 0 |

All four new boots reproduced the same checkpoint service sets as B01. S02 and S03 were running throughout the checks. S01 was inactive at boot, running at playback and in the known failed state after close. F01–F05 appeared at boot, F06 joined during playback and F07 after close. Four dump directories were visible to the ordinary account. No files appeared there. Counts for inaccessible locations remain unverified.

## Interpretation

The disabled system RELRO medians are within the stock ranges. No boot-level domain D01 median changed in either scene, including the narrower credential screens. The exposure to assembly residency differs markedly across the three disabled boots. Even excluding assemblies, disabled median Pss exceeded the stock median by 2,754.5 KiB idle and 3,415.5 KiB playing. T03 supplied the largest assembly-excluded observation in both scenes. Heap plus anonymous Pss was also highest among the disabled boots on T03. No single mapping class has been established as the cause of the system delta.

Restored Pss was within the historical stock ranges in both scenes. After removing assemblies it was 539.5 KiB below the stock idle median and 302.5 KiB below the playback median. One restored boot cannot quantify drift variance. The three candidate boots were collected together after the historical controls. Attribution of the Pss difference to a specific build change remains unverified.

## Rollback and release

| Check | Verified result |
| --- | --- |
| Package database | The database-only downgrade restored both original packages. The package query reported glibc 2.40 release 1.119. Both verification outputs exactly reproduced the pre-install reports, including their existing nonzero statuses and 37 and 291 diagnostic lines. |
| Upper layer | The removal plan matched S2 minus S1 exactly. It removed 429 scoped additions and two additional empty directories. All 510 scoped records matched S1 after rollback and again at handoff. |
| A01 | Installation replaced the inode. The retained hard link kept the original digest. Moving it back restored the inode, link count, contents, mode, ownership and visible attributes. The holding directory was removed. |
| Directory D01 | The [single-attribute tool](../../../tools/xattr_remove_one/BUILD.md) passed the on-device digest and read-only value checks. One removal succeeded. Independent checks matched the Task 27 pre-install attributes, Smack output, ownership and permissions. The temporary tool and directory were removed immediately and their upper path was absent. |
| Database lock | The zero-length file had inode 31635 after installation and after database rollback. No RPM process or open descriptor was found. The controller rechecked before removing the file. All 19 original database filenames remained, with no extra file. Database byte identity is unverified. |
| Original files | All 314 records matched the Task 27 pre-install list for content or symlink target, type, metadata, Smack output and visible attributes. The same 39 package paths remained absent. The two runtime digests matched stock on both restored boots. |
| Cleanup | No selection, preparation unit, cache, clip, recovery copy or tool remained from the trial. Ordinary UID 5001 was verified, the target was disconnected and both project locks were released. **The USB drive can be removed.** |

The [Linux OverlayFS documentation](https://docs.kernel.org/filesystems/overlayfs.html#changes-to-underlying-filesystems) describes live changes to backing filesystems as unsupported. The checks above describe this device after reboot. They give no general guarantee for that recovery method.

Rollback began about 78 minutes after the first connection, leaving over 250 minutes of the 330-minute window. Final disconnect occurred after about 104 minutes. The private command audit recorded a maximum shell request of 398 bytes including the command prefix. All raw process, path, build and device identifiers remain private.
