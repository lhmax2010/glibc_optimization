# Task 34 · Dedicated-label shared RELRO on TV-D

**Stopped at the isolation gate and restored stock.** The synthetic library published and reused 51 pages. Ordinary L02 and different-account L01 controls could neither read the test files nor use the cache. With the real C01 label present, however, the platform access helper returned positive decisions for two special subjects outside the approved exceptions. I treated the unexpected Web result as an unresolved authorization condition and went directly to P5. **No product library was enabled.** There is no measured product saving.

The retry supersedes the earlier host preflight stop. It covered one new stock control (S), three independent disabled boots (T1–T3), a synthetic trial after T3, a rule-clearance boot and the final stock boot (R). The device session lasted 118.6 minutes of the 420-minute allowance. The controller reserved at least 60 minutes for recovery before experimental steps.

## Entry and boot ordering

Both hardware identifiers matched at all seven connections. The original package version, runtime digests, relative link, performance variant and 314-entry inventory matched the stock reference. All 26 USB manifest entries passed on device. The delivery report matched the requested release and patch series 0001–0009, recorded the loader configuration marker as 1 and had empty section differences for all three runtime objects. These build statements come from the supplied report. The PC received no RPM or runtime payload from USB.

PID 1 was systemd 244 with Smack support. The rule directory held four regular files, all dated December 14 in the device listing, between 11:21 and 11:23 local time. After removing permission padding, all 99 file rows matched loaded entries. The loaded set had 6,987 rows. No journal files were available. Neither the boot log sample nor the kernel log provided an attributable early load event. File membership and the manager security interval alone cannot establish who loaded those files.

The vendor generator directory contained three executables. The manager reported these monotonic intervals in seconds. Z01 and Z02 use the earliest matching surviving process start ticks at 250 ticks/s, with 4 ms resolution. Z01 was outside the zero-capability screen in the [prior review](../task33/route_a_review.md).

| Boot | Security start | Security end | Generator start | Generator end | Z01 | Z02 |
| --- | --- | --- | --- | --- | --- | --- |
| Entry | 4.181245 | 4.186699 | 4.308739 | 4.383923 | 1.188000 | 4.420000 |
| S | 4.518726 | 4.523451 | 4.613515 | 4.659032 | 1.292000 | 4.668000 |
| T1 | 3.707921 | 3.715564 | 4.546238 | 4.616473 | 1.300000 | 3.880000 |
| T2 | 4.630032 | 4.635567 | 4.770640 | 4.829350 | 1.336000 | 4.752000 |
| T3 | 5.029757 | 5.035507 | 5.175766 | 5.227109 | 1.400000 | 5.228000 |

**Late preparation chosen.** Generator completion preceded Z02 at entry and on S, but PID 1 rule loading was unverified. T1 and T2 subsequently showed Z02 starting before generator completion. T3's sub-tick margin cannot prove ordering. No generator, persistent rule file or boot unit was installed.

## Installation and measurement method

Only the two installed subpackages were upgraded. The stock auxiliary file was retained by hard link with a second standby copy. A rescue runtime and the original interactive shell were ready before the transaction. A fresh UID 5001 shell listed the root directory successfully immediately after installation and again after activating the performance variant. The relative link text, versioned target, digest, build ID, ownership, mode and label matched the intended layout. PID 1 and both checked resident services mapped the verified device/inode on all three boots. The original policy rows and policy file digests matched after installation.

Each memory boot had three idle sweeps near uptime 480, 530 and 580 s and three playback sweeps at +60, +300 and +600 s after MFC STREAMON. All 24 new sweeps had a successful `sync` followed by writing 3 to `/proc/sys/vm/drop_caches` immediately before collection. The ordinary account launched and closed the same clip. No selection, cache or test rule was active during these sweeps.

The [scanner](../../../tools/relro_scan/scan.py) uses per-boot ARM program headers and mapped addresses. Dirty means attributed RELRO Private_Dirty. Unknown mappings contribute to system Pss but have no RELRO assignment. D01 follows the historical effective UID, L01 and zero effective capability filter. Screened further requires the expected real, effective and saved user and group IDs and zero permitted and inheritable capabilities. This is a snapshot filter. Secure execution and actual loader admission cannot be inferred from it.

All memory values are KiB. Each boot value is the median of three sweeps. The disabled summary gives the median and range of three boot medians. Read PIDs counts stable processes with readable nonempty maps. Assembly-excluded Pss was calculated per sweep. Columns are reduced independently and their medians need not add up.

### Idle

| Boot | System dirty | D01 dirty | Screened dirty | Screened PIDs | System Pss | Pss without assemblies | Read PIDs | Assembly Pss |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | 95,304 | 23,948 | 23,148 | 22 | 400,712 | 393,808 | 106 | 6,904 |
| T1 | 95,304 | 23,948 | 23,148 | 22 | 395,624 | 392,576 | 106 | 3,048 |
| T2 | 95,676 | 23,948 | 23,148 | 22 | 400,568 | 396,636 | 107 | 3,932 |
| T3 | 95,304 | 23,948 | 23,148 | 22 | 397,952 | 391,455 | 106 | 6,497 |
| Disabled | 95,304 (95,304–95,676) | 23,948 (23,948–23,948) | 23,148 (23,148–23,148) | 22 (22–22) | 397,952 (395,624–400,568) | 392,576 (391,455–396,636) | 106 (106–107) | 3,932 (3,048–6,497) |
| Disabled − S | +0 | +0 | +0 | +0 | -2,760 | -1,232 | +0 | -2,972 |

### Playback

| Boot | System dirty | D01 dirty | Screened dirty | Screened PIDs | System Pss | Pss without assemblies | Read PIDs | Assembly Pss |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | 98,288 | 22,880 | 22,080 | 21 | 456,150 | 449,246 | 106 | 6,904 |
| T1 | 98,228 | 22,880 | 22,080 | 21 | 450,616 | 447,568 | 106 | 3,048 |
| T2 | 98,660 | 22,880 | 22,080 | 21 | 452,973 | 449,041 | 107 | 3,932 |
| T3 | 98,288 | 22,880 | 22,080 | 21 | 452,340 | 445,843 | 106 | 6,497 |
| Disabled | 98,288 (98,228–98,660) | 22,880 (22,880–22,880) | 22,080 (22,080–22,080) | 21 (21–21) | 452,340 (450,616–452,973) | 447,568 (445,843–449,041) | 106 (106–107) | 3,932 (3,048–6,497) |
| Disabled − S | +0 | +0 | +0 | +0 | -3,810 | -1,678 | +0 | -2,972 |

Both primary differences were zero at the median in both scenes. Across the nine historical boots below, the system dirty medians were also 95,304 and 98,288 KiB. Disabled system Pss was 2,534 KiB lower at idle and 2,438 KiB lower in playback than the historical medians. Both disabled medians fall inside the historical ranges. S is one boot. The comparison cannot assign those differences to the build, and no sharing was active.

### First two candidate libraries, screened processes only

All four memory boots gave the same per-library counts at each sample position. Ranges below span the three observations in a scene. A page is 4 KiB. Private counts sum private dirty mappings. Shared counts sum clean and dirty shared mappings. There were 672 process-library observations. Each mapping's resident size equaled its private dirty span.

| Scene | Library | Mappers | Private pages per mapper | Private pages summed | Shared pages summed |
| --- | --- | --- | --- | --- | --- |
| Idle | L1253 | 16 (15–17) | 43 | 688 (645–731) | 0 |
| Idle | L1252 | 13 (12–14) | 22 | 286 (264–308) | 0 |
| Playback | L1253 | 15 (15–15) | 43 | 645 (645–645) | 0 |
| Playback | L1252 | 12 (12–12) | 22 | 264 (264–264) | 0 |

Assuming byte equality and successful admission for every screened mapper, retaining one physical copy per library gives 172 × (16 − 1) + 88 × (13 − 1) = **3,636 KiB** at median idle and **3,376 KiB** during playback. These whole-screen estimates differ from the [earlier population's 4,412 KiB](../task33/route_a_review.md). No restart-qualified subset was established. No part of those ceilings can be reported as a measured late-route benefit.

### Playback, CPU and health

| Boot | EOS s | Window s | Busy core-s | Media CPU s | Pre-play failures | Playing | After | Dumps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | 630.299 | 624.24 | 556.62 | 89.62 | F1 | F2 | F3 | 0 |
| T1 | 630.325 | 624.23 | 671.0 | 93.38 | F1 | F2 | F3 | 0 |
| T2 | 630.283 | 623.58 | 767.9 | 89.7 | F1 | F2 | F3 | 0 |
| T3 | 630.296 | 624.43 | 626.8 | 89.25 | F1 | F2 | F3 | 0 |
| R | 630.267 | — | — | — | F2 | F2 | F3 | 0 |

All five playbacks reached video sink EOS within 630.3 ± 2 seconds of the media process's decoder event. Two resident checks were running before and after playback, and all three monitored services ran during playback. F1 represents the five baseline failures. F2 adds one previously observed service, and F3 also includes the on-demand media service after shutdown. The same F3 occurred on S and R. No monitored dump directory contained a file at either checkpoint. R was a functional replay only.

System CPU sums the first eight aggregate counters except idle and I/O wait. Media CPU uses matching process ID and start ticks and sums user and system time. Both use 250 ticks/s and include collection work in the observed interval. The disabled median was 671.00 busy core-seconds and 89.70 media seconds against S at 556.62 and 89.62. One same-day stock boot cannot establish a startup or playback cost.

## Synthetic isolation gate

After T3 playback, root staged a private parent on volatile storage. The published parent was root-owned, mode 0711, Floor, without transmute. Its only child had the domain owner and group, mode 0700, C01 and transmute enabled. The exact live delta was one **L01 → C01 rwxat** entry, 6,987 to 6,988 rows with zero deletions. All existing policy file hashes matched. The selection contained only the [synthetic fixture](../task11/evidence/fixture.c), with 51,200 relative relocations. Both the 208,896-byte image and 128-byte record had the domain owner, mode 0400 and C01. Their combined logical size was 209,024 bytes. Allocated storage was unverified.

The following counts came from candidate loader diagnostics on the TV. A hint hit reports address placement. A consumer can still fall back after a hint hit. The ordinary control without a selection and all eight cases below passed the fixture's two full pointer-table checks and exited successfully.

| Case | Shared pages | Private pages | Hint hits / hints | Records read | Reason |
| --- | --- | --- | --- | --- | --- |
| First D01 load | 51 | 0 | 0/0 | 0 | Producer |
| Next D01 process | 51 | 0 | 1/1 | 1 | Consumer |
| Same account, L02 | 0 | 51 | 0/0 | 0 | Directory |
| Different account, L01 | 0 | 51 | 0/0 | 0 | Directory |
| Missing image, record present | 0 | 51 | 1/1 | 1 | I/O |
| One changed image byte | 0 | 51 | 1/1 | 1 | Image checksum |
| Same library bytes, new file identity | 0 | 51 | 0/0 | 1 | Identity |
| Restored fixture, fresh D01 process | 51 | 0 | 1/1 | 1 | Consumer |

The first producer and consumer ran sequentially. The table reports file-backed replacement, without establishing concurrent physical sharing or a Pss saving. The image and record digests matched their initial values after each negative test. The producer performed one whole-file hash and one image write. Both readers reused the image.

| Single fixture observation, µs | Record | Identity | View | Compare | Replace | Hash | Write |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Producer | 22 | 22 | 0 | 1,097 | 170 | 20,259 | 935 |
| First consumer | 30 | 26 | 31 | 1,875 | 172 | 0 | 0 |
| Second consumer | 26 | 22 | 29 | 2,243 | 125 | 0 | 0 |

These [phase timers](../../../patches/shared_relro/0004-arm-startup-timing.patch) cover individual operations. End-to-end startup changes and product hit, fallback and occupancy measurements are unverified.

### Direct checks and stop decision

| Ordinary subject | Traverse and list | Read record and image | Create test file | Open record for append |
| --- | --- | --- | --- | --- |
| D01 positive control | Allowed | Allowed | Allowed | Denied |
| Same account, L02 | Denied | Denied | Denied | Denied |
| Different account, L01 | Denied | Denied | Denied | Denied |

Both negative controls were unable to read the address record by this route. Neither used a recorded hint. No broader address-confidentiality conclusion follows.

With C01 present, the device policy helper returned the following decisions. Letters show positive answers for read, write, search, append, transmute and lock in that order. The explicit rule text remained exactly `rwxat`.

| Subject alias | Positive answers |
| --- | --- |
| L01 | rwxatl |
| L02 | None |
| Hat | rxl |
| Web | rwxatl |
| Star, Floor, Huh | None |

The [previous review](../task33/route_a_review.md) had only negative decisions for a label that did not yet exist. It anticipated possible Hat read and search. With the real label present, **Web also received positive answers for all six operations**. The PM exception covered root and trusted capable actors. It did not authorize assuming that any Web subject was trusted. The review requires resolving special cases before product selection. The experiment added no further rules.

Of 324 numeric process entries, 323 returned a label. None of these reported Hat, Web, Star, Huh or C01. The helper responses do not establish that a process can acquire these labels or that a file operation by a live untrusted process succeeded. Reachability, actual cross-domain access by special subjects and the extra lock decision are **unverified**. Platform review is needed before treating these responses as harmless.

Under the stop rule, testing ended here. Capable and secure execution, credential changes, existing mappings after name removal and the remaining direct-access and lifetime cases are **unverified**. No product selection, service restart qualification, later library expansion or paired enabled runs took place. No changes were made to broaden the trusted set.

## Restoration

- The selection, test files, image, record and both directories were removed. No persistent policy or generator was used. After the first cleanup reboot the loaded policy matched the original 6,987 rows after sorting, C01 was absent and disk policy digests matched. The same checks passed after runtime restoration and again after playback.
- The original package database entries were restored with the database-only downgrade. The retained auxiliary original was moved back and verified, including its inode. The single directory attribute was removed once after the read-only value check. Its helper was removed immediately. The 432 installation additions were checked by path and identity against the pre-install upper inventory and removed. The controller corrected two local checks during cleanup, one for column-formatted directory output and one for a host name collision in the retained-shell wrapper. Neither repeated the package rollback or the attribute deletion.
- The stock version, digests, relative link, performance target and live process mappings matched after reboot. All 314 entries matched for hashes, links, file type, mode, ownership, visible attributes and label output. All 39 originally absent paths remained absent. Package verification returned status 1 for both subpackages as at entry. The 37 and 291 diagnostic lines respectively matched the original outputs byte for byte.
- The new zero-length database lock had the same inode after upgrade and database restoration. No active package manager or open handle was found. Removal and absence were verified. The scoped upper and separate filesystem inventories matched. After removing rescue files the full upper tree under the two monitored roots returned to its 84 original entries.
- The clip, temporary tools and rescue copies were removed. Ordinary UID 5001 and targeted disconnect were confirmed and both host locks were released. The shared server was left running. The USB delivery is no longer needed for this trial.

## Assessment

| Dimension | Conclusion |
| --- | --- |
| Functional and stability risk | Three disabled boots and five complete playbacks showed no new failure set or dump. Product-enabled behavior and complete isolation remain unverified. Route B review remains required. |
| Memory benefit | Product savings remain unmeasured. The two-library accounting above is a ceiling for screened processes. |
| Performance cost | Fixture phase times and disabled CPU observations only. Product overhead is unverified. |
| Implementation effort | A late trial still requires a qualified restart list, a paired subset calculation and completion of the isolation matrix after platform review. |

## Appendix · Earlier stock controls

B01–B04 are [four stock boots](../task29/README.md), V01 is the [next restored boot](../task30/README.md), C01, C02 and V02 are [two controls and one restoration](../task31/README.md), and V03 is the [subsequent restoration](../task32/README.md). C01 in this appendix is a boot alias. The [application launch study](../task33/README.md) lacked comparable full-system sweeps. All 54 historical sweeps had successful cache-drop receipts. Values use the same units and aggregation as S and T1–T3.

### Idle

| Boot | System dirty | D01 dirty | Screened dirty | Screened PIDs | System Pss | Pss without assemblies |
| --- | --- | --- | --- | --- | --- | --- |
| B01 | 95,696 | 23,948 | 23,148 | 22 | 396,236 | 390,176 |
| B02 | 95,304 | 23,948 | 23,148 | 22 | 401,525 | 393,390 |
| B03 | 95,696 | 23,948 | 23,148 | 22 | 395,773 | 392,761 |
| B04 | 95,676 | 23,948 | 23,148 | 22 | 402,998 | 395,466 |
| V01 | 95,304 | 23,948 | 23,148 | 22 | 400,486 | 392,536 |
| C01 | 95,304 | 23,948 | 23,148 | 22 | 400,682 | 393,462 |
| C02 | 95,304 | 23,948 | 23,148 | 22 | 396,316 | 393,336 |
| V02 | 95,304 | 23,948 | 23,148 | 22 | 396,044 | 388,724 |
| V03 | 95,676 | 23,948 | 23,148 | 22 | 402,600 | 394,884 |
| Median (range) | 95,304 (95,304–95,696) | 23,948 (23,948–23,948) | 23,148 (23,148–23,148) | 22 (22–22) | 400,486 (395,773–402,998) | 393,336 (388,724–395,466) |

### Playback

| Boot | System dirty | D01 dirty | Screened dirty | Screened PIDs | System Pss | Pss without assemblies |
| --- | --- | --- | --- | --- | --- | --- |
| B01 | 98,660 | 22,880 | 22,080 | 21 | 452,730 | 446,670 |
| B02 | 98,288 | 22,880 | 22,080 | 21 | 455,318 | 447,183 |
| B03 | 98,660 | 22,880 | 22,080 | 21 | 450,090 | 447,078 |
| B04 | 98,660 | 22,880 | 22,080 | 21 | 456,865 | 449,333 |
| V01 | 98,288 | 22,880 | 22,080 | 21 | 454,778 | 446,828 |
| C01 | 98,288 | 22,880 | 22,080 | 21 | 455,931 | 448,711 |
| C02 | 98,288 | 22,880 | 22,080 | 21 | 451,247 | 448,267 |
| V02 | 98,288 | 22,880 | 22,080 | 21 | 452,633 | 445,313 |
| V03 | 98,660 | 22,880 | 22,080 | 21 | 456,652 | 448,936 |
| Median (range) | 98,288 (98,288–98,660) | 22,880 (22,880–22,880) | 22,080 (22,080–22,080) | 21 (21–21) | 454,778 (450,090–456,865) | 447,183 (445,313–449,333) |

Four historical boots also have paired playback CPU windows calculated with the same counter definitions.

| Boot | EOS s | CPU window s | Busy core-s | Media CPU s |
| --- | --- | --- | --- | --- |
| C01 | 630.305 | 612.88 | 574.92 | 95.22 |
| C02 | 630.332 | 624.29 | 645.96 | 92.46 |
| V02 | 630.336 | 623.82 | 590.97 | 92.32 |
| V03 | 630.334 | 624.29 | 522.86 | 95.66 |
