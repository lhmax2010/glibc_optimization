# Task 41 · Delayed initialization and late RELRO sharing

**The six measured boots support H1.** X03 exited with status 1 in all three delayed controls (Dd), while sharing was off. It exited with status 0 in all three late-enable boots (N2). In every Dd boot the exit preceded Q01 completion. In every N2 boot X03 had already exited successfully before Q02 started. The observed failure therefore occurred without a grant, a selection file or cache use. The extra manager invocation occurred in both arms.

The experiment separates the two observed patterns. It does not identify the precise failed operation inside X03 or exclude a contribution from other early work in the earlier E2 trials. Dd included the scan and a delay, and the order was fixed. The inference applies to these three alternating pairs on this device. It does not estimate a general failure rate.

## S0 · Entry and control

The registered serial and model matched after every connection. At entry the stock image still had F3 from the previous playback, including the on-demand unit. Its state was recorded without a reset or manual restart. One stock reboot returned F2. The bulk manager query completed. The two original subpackages, both runtime digests, the relative link to the versioned performance variant, 314 entries, 39 absent paths and both package verification outputs matched the retained baseline.

All 26 delivery checks passed. The report matched the prior candidate, including the nine-patch sequence, configuration marker and empty section differences for the three objects. Only the two installed subpackages were upgraded. The original A01 hard link, a separate spare, the rescue runtime and a retained shell preceded installation. A fresh ordinary shell passed. The relative link, performance target, digest, build identity and metadata passed. PID 1 and two resident services mapped the expected runtime after reboot. The candidate control had no trial unit, selection or grant.

## S1 · Preparation

The early screen reconfirmed Y01, U17, Y05, U01 and Y03. Both trial units ran the same root-owned 0700 script as one-shots and remained active after exit. Q01 disabled default dependencies and ordered itself before initialization and the five services. Q02 ran after initialization. The trial added no explicit requirement or reverse requirement. No container condition was used. Reload checks found no ordering cycle.

| Unit | Wanted by | Declared ordering | Observed implicit requirements |
|---|---|---|---|
| Q01 | Initialization | Before initialization and five services | Service slice |
| Q02 | Multi-user | After initialization | Initialization and service slice |

The manager also supplied Q02 ordering after basic startup and before multi-user and shutdown. N2 avoids delaying the initialization target for cache setup. Q01 and the late path can still consume startup time. All Q01 intervals exceeding 3 s appear in the timing table.

Each early invocation consumed the root-owned 0600 state once. Dd scanned labels and slept for the balance of a 14 s target. N2 handed a root-only 0600 token to Q02 under volatile storage. Late preparation consumed the token, scanned labels, verified the single runtime grant and published the directory before the selection. The non-host invocation logged its guard exit without consuming the host state. Neither token remained after a measured boot.

The manual Dd rehearsal used the authorized short target and took 1.01 s including the delay. The manual N2 late rehearsal took 0.42 s. Its graph and directory checks passed. The root parent changed from 0700 during staging to 0711 at publication with the floor label. The domain directory was 0700, domain-owned, labeled C01 with transmute. The root-owned selection was 0644 and named L1253 and L1252 only. The rehearsal selection and cache were removed before reboot.

The PM supplied the vendor-source decision and [the previous trial](../task36/README.md) supplied isolation evidence. No new label acquisition tests were run. The scheduled label scans found no excluded label. The loaded policy matched 6,987 baseline rows in Dd. N2 and the late rehearsal each added only the approved L01 → C01 grant with permissions `rwxat`, bringing the count to 6,988 with zero removals. Persistent policy file digests matched throughout.

| Boot | Early read / gone | Late read / gone | Stable read / gone | Selection published at s |
|---|---|---|---|---|
| Dd-1 | 308 / 4 | — | 322 / 0 | — |
| N2-1 | — | 341 / 1 | 325 / 1 | 34.02 |
| Dd-2 | 309 / 1 | — | 324 / 0 | — |
| N2-2 | — | 343 / 1 | 326 / 0 | 34.35 |
| Dd-3 | 315 / 2 | — | 328 / 0 | — |
| N2-3 | — | 343 / 1 | 322 / 0 | 33.80 |

## X03 and events around exit

The unit description identifies X03 as a deadlock detection module initializer. It is a simple service with default dependencies disabled. The manager reported only the service slice in its ordering and requirement fields. The table uses monotonic seconds after boot. The last three columns count distinct other service main starts, identify which of the five targets started, and list other units with an exit-code failure in a ±2 s window around X03 exit. F2.n denotes a member of F2.

| Boot | X03 start–exit | Duration | Status | PID lines | Other starts | Target starts | Other exit failures |
|---|---|---|---|---|---|---|---|
| Dd-1 | 17.562–18.098 | 0.536 | 1 | 1 | 3 | None | F2.2 |
| N2-1 | 7.421–12.561 | 5.140 | 0 | 2 | 14 | Y01, U17, Y05, U01, Y03 | F2.2 |
| Dd-2 | 20.116–21.633 | 1.517 | 1 | 1 | 31 | Y01, U17, Y05, U01, Y03 | F2.2 |
| N2-2 | 10.277–16.687 | 6.410 | 0 | 1 | 11 | None | None |
| Dd-3 | 14.941–16.195 | 1.254 | 1 | 1 | 5 | None | F2.2 |
| N2-3 | 7.693–17.359 | 9.666 | 0 | 1 | 34 | Y01, U17, Y05, U01, Y03 | None |

The private evidence includes the original PID-filtered platform lines, capped at 40 per query, and manager events. The journal returned no entries. All six PID captures show dispatch of the initializer. One also shows a fork timing message. They do not identify a failed operation. Separate windows use the manager exit timestamp and the platform log’s own exit message. Combining those clocks would shift the event boundary. Counts above use the manager property snapshot, which cannot recover units that were already unloaded.

## Boot timing

All times use seconds from boot. Q01 and Q02 use the manager’s main-process timestamps. P01 uses uptime at script entry and completion, so command dispatch and interpreter startup can increase the unit interval. Intervals above 3 s are retained. Dd requested a total of 14 s from P01 entry. Scheduler delay and the time to invoke sleep can extend the observed interval.

| Boot | Q01 | Elapsed | P01 early | Elapsed | Q02 | Elapsed | P01 late | Elapsed |
|---|---|---|---|---|---|---|---|---|
| Dd-1 | 10.150–26.126 | 15.976 | 11.200–26.120 | 14.920 | 38.497–38.541 | 0.044 | 38.500–38.530 | 0.030 |
| N2-1 | 6.958–12.557 | 5.599 | 7.860–9.500 | 1.640 | 33.338–34.031 | 0.693 | 33.360–34.020 | 0.660 |
| Dd-2 | 7.452–22.802 | 15.350 | 8.690–22.800 | 14.110 | 36.213–36.473 | 0.260 | 36.430–36.460 | 0.030 |
| N2-2 | 10.257–12.506 | 2.249 | 11.180–12.270 | 1.090 | 33.293–34.361 | 1.068 | 33.400–34.350 | 0.950 |
| Dd-3 | 9.268–25.399 | 16.131 | 11.380–25.390 | 14.010 | 37.493–37.547 | 0.055 | 37.510–37.540 | 0.030 |
| N2-3 | 7.629–14.718 | 7.089 | 10.730–14.710 | 3.980 | 32.527–33.805 | 1.278 | 32.550–33.800 | 1.250 |

| Boot | Security | Generators | Z02 start | Initialization active | Manager finish |
|---|---|---|---|---|---|
| Dd-1 | 4.634–4.639 | 4.718–4.837 | 4.700 | 26.128 | 113.654 |
| N2-1 | 4.649–4.654 | 4.771–4.843 | 4.804 | 13.320 | 117.040 |
| Dd-2 | 3.251–3.261 | 3.890–3.966 | 3.832 | 22.804 | 111.469 |
| N2-2 | 5.229–5.235 | 5.389–5.436 | 5.336 | 12.696 | 113.344 |
| Dd-3 | 5.392–5.397 | 5.563–5.651 | 5.468 | 25.401 | 112.312 |
| N2-3 | 5.140–5.145 | 5.226–5.290 | 5.296 | 14.724 | 114.743 |

Main start / active time for the five target services

| Boot | Y01 | U17 | Y05 | U01 | Y03 |
|---|---|---|---|---|---|
| Dd-1 | 26.221 / 26.221 | 26.234 / 26.234 | 26.269 / 26.270 | 26.277 / 26.277 | 26.261 / 26.261 |
| N2-1 | 12.657 / 12.657 | 12.665 / 12.671 | 12.705 / 12.705 | 12.709 / 12.709 | 12.744 / 12.745 |
| Dd-2 | 22.901 / 22.901 | 22.906 / 22.906 | 22.973 / 22.973 | 23.000 / 23.000 | 22.937 / 22.967 |
| N2-2 | 13.598 / 13.598 | 13.605 / 13.605 | 13.657 / 13.657 | 13.843 / 13.844 | 13.636 / 13.636 |
| Dd-3 | 25.491 / 25.497 | 25.506 / 25.506 | 25.538 / 25.542 | 25.552 / 25.552 | 25.530 / 25.530 |
| N2-3 | 16.041 / 16.041 | 16.077 / 16.078 | 16.456 / 16.459 | 16.476 / 16.476 | 16.281 / 16.282 |

| Clock in seconds | Dd median [range] | N2 median [range] | N2 − Dd |
|---|---|---|---|
| Q01 elapsed | 15.976 [15.350–16.131] | 5.599 [2.249–7.089] | -10.377 |
| Q02 elapsed | 0.055 [0.044–0.260] | 1.068 [0.693–1.278] | +1.013 |
| Initialization active | 25.401 [22.804–26.128] | 13.320 [12.696–14.724] | -12.081 |
| Manager finish | 112.312 [111.469–113.654] | 114.743 [113.344–117.040] | +2.431 |
| Y01 active | 25.497 [22.901–26.221] | 13.598 [12.657–16.041] | -11.899 |
| U17 active | 25.506 [22.906–26.234] | 13.605 [12.671–16.078] | -11.901 |
| Y05 active | 25.542 [22.973–26.270] | 13.657 [12.705–16.459] | -11.884 |
| U01 active | 25.552 [23.000–26.277] | 13.844 [12.709–16.476] | -11.708 |
| Y03 active | 25.530 [22.967–26.261] | 13.636 [12.745–16.282] | -11.895 |

On Dd all five targets started 1.27–9.36 s after X03 exited. On N2-2 and N2-3 all five started before X03 exited. On N2-1 all five started 0.10–0.18 s after its successful exit. Successful initialization therefore did not always require those five main processes to have started. The exact dependency or deadline remains unverified. Q01 exceeded 3 s on every Dd boot and on N2-1 and N2-3. These intervals include time outside P01.

## Which manager invoked P01?

Each stable census found two running systemd executables. M01 was PID 1 in the initialization scope. M02 was its direct child in the user-session scope, running under the domain account. Both had identical PID, mount, user, network and UTS namespace inodes and no container marker under their respective roots. Neither parent chain included Z02. The private census records the PIDs, ancestors, cgroups, start ticks, marker checks and namespace inodes.

The early log also identifies M03, a distinct manager that launched an early child in another PID and mount namespace. The fork message names the same local child PID as the guard record. M03 was already absent at inspection. Its complete parent chain, container marker and relationship to Z02 remain **unverified**. M02 must not be attributed the second Q01 invocation on the basis of a later process count.

| Boot | M02 start | M03 fork on log clock | Child PID in namespace | PID / mount vs M01 | P01 exit reason | M03 at inspection |
|---|---|---|---|---|---|---|
| Dd-1 | 12.556 | 17.856 | 8 | Different / different | Namespace guard | Absent |
| N2-1 | 12.720 | 19.138 | 8 | Different / different | Namespace guard | Absent |
| Dd-2 | 9.652 | 15.168 | 8 | Different / different | Namespace guard | Absent |
| N2-2 | 11.864 | 22.405 | 8 | Different / different | Namespace guard | Absent |
| Dd-3 | 11.656 | 17.790 | 8 | Different / different | Namespace guard | Absent |
| N2-3 | 13.272 | 19.118 | 8 | Different / different | Namespace guard | Absent |

The child reported local parent 1 and exited via the namespace guard. The independent host invocation consumed the state. Only the host late path published the two selected libraries on N2. Stable M02 start times use task start ticks at 250 Hz. The M03 column uses the platform log clock.

## S2 · Selection and comparison

Only L1253 and L1252 were selected, following the [prior ranking](../task40/README.md). E30 was out of scope. The current comparison measures what a late handoff reaches. The potential of a fully prepared early cache remains unverified.

## S3 · Three alternating pairs

Median screened two-library RELRO Private_Dirty fell by **1,360 KiB idle** and **968 KiB during playback**. The corresponding system Pss differences were −1,706 and +982 KiB. The two Pss ranges overlap in each scene. These are partial-coverage observations, with no estimate of net device savings. Cache occupancy, shared process pages and Pss overlap and cannot be added or subtracted as independent savings.

### Partial coverage and memory

Each boot value is the median of three individual sweeps in that scene. Totals were summed within a sweep before taking the median. The summary gives the median [minimum–maximum] of the three boot values for each state. The difference is N2 minus Dd, using those two medians. All memory columns use KiB except shared pages, which count 4 KiB process-page mappings and may count the same physical page in several processes.

The screen requires matching real, effective and saved domain UID and primary GID, L01 and empty inherited, permitted and effective capabilities. D01 uses the historical effective-UID, label and zero-effective-capability definition. The scan uses on-device load segments and RELRO boundaries. Remapped image contributions are added back by file offset, inode and load bias. System Pss excluding assemblies subtracts the same assembly family as the prior controls.

### Idle

| Boot | Two libraries | Shared pages | Screen dirty | D01 dirty | System dirty | Pss | Pss excl. assemblies |
|---|---|---|---|---|---|---|---|
| Dd-1 | 3896 | 0 | 23148 | 23948 | 95304 | 395907 | 392707 |
| N2-1 | 2536 | 162 | 21788 | 22588 | 93944 | 394201 | 390749 |
| Dd-2 | 3896 | 0 | 23148 | 23948 | 95316 | 394954 | 393118 |
| N2-2 | 2708 | 160 | 21960 | 22760 | 94488 | 399429 | 395877 |
| Dd-3 | 3896 | 0 | 23148 | 23948 | 95304 | 396866 | 393862 |
| N2-3 | 2536 | 162 | 21788 | 22588 | 93944 | 391474 | 388426 |

| Metric | Dd | N2 | N2 − Dd |
|---|---|---|---|
| Two libraries | 3,896 [3,896–3,896] | 2,536 [2,536–2,708] | -1,360 |
| Shared pages | 0 [0–0] | 162 [160–162] | +162 |
| Screen dirty | 23,148 [23,148–23,148] | 21,788 [21,788–21,960] | -1,360 |
| D01 dirty | 23,948 [23,948–23,948] | 22,588 [22,588–22,760] | -1,360 |
| System dirty | 95,304 [95,304–95,316] | 93,944 [93,944–94,488] | -1,360 |
| Pss | 395,907 [394,954–396,866] | 394,201 [391,474–399,429] | -1,706 |
| Pss excl. assemblies | 393,118 [392,707–393,862] | 390,749 [388,426–395,877] | -2,369 |

Coverage medians count screened mappings and hits. Outside counts excluded mappings. Early and unknown partition the screened misses on N2 according to whether process start preceded Q02 start. Column medians can differ from sums of other medians.

| Boot | Library | Screened | Hits | Outside | Early | Unknown | Dirty KiB | Shared pages |
|---|---|---|---|---|---|---|---|---|
| Dd-1 | L1253 | 16 | 0 | 42 | — | — | 2752 | 0 |
| Dd-1 | L1252 | 13 | 0 | 33 | — | — | 1144 | 0 |
| N2-1 | L1253 | 16 | 6 | 42 | 10 | 0 | 1744 | 78 |
| N2-1 | L1252 | 13 | 4 | 33 | 9 | 0 | 792 | 84 |
| Dd-2 | L1253 | 16 | 0 | 42 | — | — | 2752 | 0 |
| Dd-2 | L1252 | 13 | 0 | 33 | — | — | 1144 | 0 |
| N2-2 | L1253 | 16 | 5 | 42 | 10 | 1 | 1916 | 76 |
| N2-2 | L1252 | 13 | 4 | 33 | 9 | 0 | 792 | 84 |
| Dd-3 | L1253 | 16 | 0 | 42 | — | — | 2752 | 0 |
| Dd-3 | L1252 | 13 | 0 | 33 | — | — | 1144 | 0 |
| N2-3 | L1253 | 16 | 6 | 42 | 10 | 0 | 1744 | 78 |
| N2-3 | L1252 | 13 | 4 | 33 | 9 | 0 | 792 | 84 |

### Playback

| Boot | Two libraries | Shared pages | Screen dirty | D01 dirty | System dirty | Pss | Pss excl. assemblies |
|---|---|---|---|---|---|---|---|
| Dd-1 | 3636 | 0 | 22080 | 22880 | 98288 | 450640 | 447440 |
| N2-1 | 2668 | 73 | 21112 | 21912 | 97320 | 450094 | 446642 |
| Dd-2 | 3636 | 0 | 22080 | 22880 | 98288 | 449730 | 447894 |
| N2-2 | 2840 | 71 | 21284 | 22084 | 97864 | 453772 | 450220 |
| Dd-3 | 3636 | 0 | 22080 | 22880 | 98288 | 451646 | 448642 |
| N2-3 | 2668 | 73 | 21112 | 21912 | 97320 | 451622 | 448574 |

| Metric | Dd | N2 | N2 − Dd |
|---|---|---|---|
| Two libraries | 3,636 [3,636–3,636] | 2,668 [2,668–2,840] | -968 |
| Shared pages | 0 [0–0] | 73 [71–73] | +73 |
| Screen dirty | 22,080 [22,080–22,080] | 21,112 [21,112–21,284] | -968 |
| D01 dirty | 22,880 [22,880–22,880] | 21,912 [21,912–22,084] | -968 |
| System dirty | 98,288 [98,288–98,288] | 97,320 [97,320–97,864] | -968 |
| Pss | 450,640 [449,730–451,646] | 451,622 [450,094–453,772] | +982 |
| Pss excl. assemblies | 447,894 [447,440–448,642] | 448,574 [446,642–450,220] | +680 |

Coverage medians count screened mappings and hits. Outside counts excluded mappings. Early and unknown partition the screened misses on N2 according to whether process start preceded Q02 start. Column medians can differ from sums of other medians.

| Boot | Library | Screened | Hits | Outside | Early | Unknown | Dirty KiB | Shared pages |
|---|---|---|---|---|---|---|---|---|
| Dd-1 | L1253 | 15 | 0 | 43 | — | — | 2580 | 0 |
| Dd-1 | L1252 | 12 | 0 | 35 | — | — | 1056 | 0 |
| N2-1 | L1253 | 15 | 5 | 43 | 10 | 0 | 1876 | 10 |
| N2-1 | L1252 | 12 | 3 | 35 | 9 | 0 | 792 | 63 |
| Dd-2 | L1253 | 15 | 0 | 43 | — | — | 2580 | 0 |
| Dd-2 | L1252 | 12 | 0 | 35 | — | — | 1056 | 0 |
| N2-2 | L1253 | 15 | 4 | 43 | 10 | 1 | 2048 | 8 |
| N2-2 | L1252 | 12 | 3 | 35 | 9 | 0 | 792 | 63 |
| Dd-3 | L1253 | 15 | 0 | 43 | — | — | 2580 | 0 |
| Dd-3 | L1252 | 12 | 0 | 35 | — | — | 1056 | 0 |
| N2-3 | L1253 | 15 | 5 | 43 | 10 | 0 | 1876 | 10 |
| N2-3 | L1252 | 12 | 3 | 35 | 9 | 0 | 792 | 63 |

### Missed mappings

A hit requires positive Shared_Clean or Shared_Dirty in the mapped image. A private image page alone does not count. Earlier process start is a timing classification, not proof of when the library loaded. A later miss can include a process started before selection publication. Its exact fallback reason is unverified. Disabled boots provide the control. The private ledger retains every process, classification and sweep.

Process aliases below identify a single PID and start tick within one N2 boot. The table takes the union across all six sweeps. The outside column counts unique excluded process instances for each library. The second table lists each excluded instance by alias.

| Boot | Library | Started before Q02 | Outside | Cause unverified |
|---|---|---|---|---|
| N2-1 | L1253 | P0066, P0067, P0068, P0071, P0078, P0079, P0080, P0081, P0082, P0085 | 44 | — |
| N2-1 | L1252 | P0066, P0067, P0068, P0071, P0078, P0080, P0081, P0082, P0085 | 35 | — |
| N2-2 | L1253 | P0187, P0188, P0189, P0190, P0199, P0200, P0201, P0202, P0203, P0206 | 44 | P0210 |
| N2-2 | L1252 | P0187, P0188, P0189, P0190, P0199, P0201, P0202, P0203, P0206 | 35 | — |
| N2-3 | L1253 | P0308, P0309, P0310, P0311, P0316, P0317, P0318, P0319, P0320, P0325 | 44 | — |
| N2-3 | L1252 | P0308, P0309, P0310, P0311, P0316, P0318, P0319, P0320, P0325 | 35 | — |

P0210 started at 35.936 s on N2-2, after Q02 finished at 34.361 s. It mapped L1252 through the cache but retained 172 KiB of private dirty L1253 and had no L1253 image mapping throughout the six sweeps. The reason is unverified. In all three N2 boots, 10 L1253 mappings and 9 L1252 mappings per scene started before Q02. These are mapping counts, with some processes common to both libraries.

| Boot | Library | Outside the screen · process aliases |
|---|---|---|
| N2-1 | L1253 | P0064, P0069, P0070, P0072, P0073, P0074, P0075, P0076, P0077, P0083, P0084, P0086, P0087, P0088, P0089, P0090, P0091, P0093, P0094, P0095, P0096, P0097, P0098, P0099, P0100, P0101, P0102, P0103, P0104, P0105, P0106, P0108, P0109, P0111, P0112, P0113, P0114, P0115, P0116, P0117, P0118, P0119, P0361, P0362 |
| N2-1 | L1252 | P0064, P0065, P0069, P0070, P0072, P0073, P0076, P0077, P0083, P0084, P0088, P0089, P0092, P0093, P0094, P0095, P0096, P0099, P0100, P0101, P0103, P0105, P0106, P0107, P0108, P0109, P0110, P0111, P0112, P0114, P0116, P0117, P0118, P0361, P0362 |
| N2-2 | L1253 | P0183, P0184, P0185, P0191, P0192, P0193, P0194, P0195, P0196, P0197, P0198, P0204, P0205, P0207, P0208, P0209, P0211, P0212, P0213, P0215, P0216, P0217, P0218, P0219, P0220, P0221, P0222, P0223, P0224, P0225, P0226, P0227, P0228, P0230, P0231, P0232, P0233, P0234, P0235, P0236, P0237, P0239, P0365, P0366 |
| N2-2 | L1252 | P0183, P0184, P0185, P0186, P0193, P0194, P0195, P0196, P0197, P0198, P0204, P0205, P0209, P0211, P0214, P0215, P0216, P0217, P0218, P0221, P0222, P0223, P0226, P0227, P0228, P0229, P0230, P0231, P0232, P0234, P0237, P0238, P0239, P0365, P0366 |
| N2-3 | L1253 | P0303, P0304, P0306, P0307, P0312, P0313, P0314, P0315, P0321, P0322, P0323, P0324, P0326, P0327, P0328, P0329, P0330, P0331, P0333, P0334, P0335, P0336, P0337, P0338, P0339, P0340, P0341, P0342, P0343, P0344, P0345, P0346, P0348, P0349, P0350, P0351, P0353, P0354, P0355, P0356, P0357, P0358, P0369, P0370 |
| N2-3 | L1252 | P0303, P0304, P0305, P0306, P0307, P0312, P0315, P0321, P0322, P0323, P0324, P0328, P0329, P0332, P0333, P0334, P0336, P0337, P0339, P0340, P0342, P0344, P0345, P0346, P0347, P0349, P0350, P0351, P0352, P0353, P0354, P0355, P0357, P0369, P0370 |

## Cache and performance

Each N2 audit saw two images and two records. For each library the file inode and digest agreed across all three audit points within a boot. Each observed mapping matched the published inode and SHA-256, and its process passed the domain and credential checks. No mapping outside the screen was observed. Short-lived accesses between checks and the exact number of producers are unverified. No loader diagnostic environment was added.

| N2 boot | Image bytes | Record bytes | Allocated KiB | Checked VMAs before idle | After idle | After playback |
|---|---|---|---|---|---|---|
| N2-1 | 266240 | 256 | 268 | 12 | 8 | 2 |
| N2-2 | 266240 | 256 | 268 | 11 | 7 | 7 |
| N2-3 | 266240 | 256 | 268 | 12 | 8 | 8 |

The CPU interval runs from detection of hardware stream start to the final CPU read near EOS. System busy core-seconds exclude idle and I/O wait. Media CPU seconds sum user and system ticks for the same process instance. X01 polling targeted a five-second period. The last two columns show the actual sampling gaps in seconds.

| Boot | Interval s | Busy core-s | Media CPU s | EOS s | X01 polls | Median gap | Max gap |
|---|---|---|---|---|---|---|---|
| Dd-1 | 621.990 | 620.968 | 90.824 | 630.251 | 129 | 5.0 | 10.76 |
| N2-1 | 622.830 | 648.668 | 87.112 | 630.369 | 129 | 5.0 | 5.06 |
| Dd-2 | 622.350 | 675.828 | 88.180 | 630.213 | 129 | 5.0 | 5.03 |
| N2-2 | 623.330 | 617.940 | 92.904 | 630.381 | 129 | 5.0 | 5.04 |
| Dd-3 | 623.850 | 568.856 | 89.304 | 630.257 | 129 | 5.0 | 5.02 |
| N2-3 | 622.790 | 604.236 | 87.188 | 630.235 | 129 | 5.0 | 5.03 |

The largest X01 polling gap was 10.76 s during Dd-1. The first playback sweep on that boot began at +64.31 s. The other 17 playback sweeps began within one second of the requested offsets. X01 state between polls is unverified.

Measured sampling starts in seconds from boot for idle and from MFC STREAMON for playback. All 36 captures have a successful sync and cache drop immediately before collection. The values describe a sweep across processes, so individual process readings occurred at different offsets.

| Boot | Idle 1 | Idle 2 | Idle 3 | +60 | +300 | +600 |
|---|---|---|---|---|---|---|
| Dd-1 | 481.67 | 531.1 | 580.92 | 64.312 | 300.322 | 600.422 |
| N2-1 | 481.81 | 531.09 | 581.21 | 60.288 | 300.358 | 600.368 |
| Dd-2 | 481.93 | 531.16 | 581.07 | 60.306 | 300.366 | 600.386 |
| N2-2 | 481.77 | 531.27 | 581.11 | 60.339 | 300.329 | 600.419 |
| Dd-3 | 481.63 | 530.9 | 581.04 | 60.28 | 300.32 | 600.34 |
| N2-3 | 481.78 | 532.92 | 580.95 | 60.366 | 300.436 | 600.396 |

The scanner retained stable, nonempty process maps for 105–108 processes out of 323–337 attempted per sweep. Sweep duration was 21.81–27.88 s.

At the first idle sweep, three processes with L1253 image mappings had start ticks within 16 ms on each N2 boot. Two also had L1252 image mappings. Closely spaced process starts do not establish simultaneous producer activity. Each library had one observed generation per boot. Boot-specific digests were compared only within the same boot.

## Health checks

F2 was the reference before and during playback. F3 added the on-demand media unit after playback. Smaller sets passed. Only X03 was exempted from the new-failure stop rule. In this table S denotes the subset F2.2, F2.5 and F2.6. The ready-to-playing column combines the ready, stable, idle, immediately before playback, playing, +60 and +300 checkpoints, all of which agreed for each boot. Post covers both checks after EOS.

| Boot | Early / F2 | Ready to playing / F2 | Post / F3 | Dumps |
|---|---|---|---|---|
| Dd-1 | S + X03 | F2 + X03 | F3 + X03 | 0 |
| N2-1 | F1 | F2 | F3 | 0 |
| Dd-2 | S + X03 | F2 + X03 | F3 + X03 | 0 |
| N2-2 | S | F2 | F3 | 0 |
| Dd-3 | S + X03 | F2 + X03 | F3 + X03 | 0 |
| N2-3 | S | F2 | F3 | 0 |

| Other checkpoint | Actual | Reference | Dumps |
|---|---|---|---|
| Stock recheck | F2 | F2 | 0 |
| Entry | F2 | F2 | 0 |
| Installed | F1 | F2 | 0 |
| Control | F2 | F2 | 0 |
| Control before | F2 | F2 | 0 |
| Control playing | F2 | F2 | 0 |
| Control post | F3 | F3 | 0 |
| Before unit installation | F3 | F3 | 0 |
| After reload | F3 | F3 | 0 |
| Rehearsal | F3 | F3 | 0 |
| Units removed | F1 | F2 | 0 |
| Stock restored | F2 | F2 | 0 |
| Final before | F2 | F2 | 0 |
| Final playing | F2 | F2 | 0 |
| Final post | F3 | F3 | 0 |
| Handoff | F3 | F3 | 0 |

Candidate control playback reached EOS after 630.294 s. Restored stock reached EOS after 630.24 s. All eight playbacks were inside 630.3 ± 2 s. X01 remained inactive at all polls. No service was restarted manually and no failed state was cleared.

## S4 · Return to stock

The selection, images, records, directories, one-use state, both unit files and both enablement links were removed. The manager reported both units missing after reload. Reboot cleared the volatile handoff, guard records and cache. All 6,987 policy rows matched and C01 was absent. Persistent policy digests matched.

The package database was restored by database-only downgrade. A01 returned to its original inode and digest. The approved directory attribute was checked, removed once and verified. The tool was removed. The rollback plan verified 436 added upper entries before removal, including four residual parent directories from trial setup. The transaction lock met the empty-file, unchanged-inode and no-open-handle checks and was removed.

After reboot the original package versions, loader and library hashes, relative link, performance target, process mappings and all 314 entries matched. The same 39 paths remained absent. Both package verification commands returned their original nonzero results with byte-identical output. The original media directory listing and 84-entry upper tree matched after disposal of the clip and rescue files.

TV-D was handed back on stock with root off, UID 5001 verified and the targeted connection closed. The shared server remained running. The session lasted 177.95 minutes. All 11 connection identity checks passed. The longest logged shell request including framing was 446 bytes. No package, library or USB payload was copied back. The USB drive can be removed.

## Assessment

| Dimension | Observed outcome and limit |
|---|---|
| Function and stability risk | Dd reproduced X03 failure in three boots. N2 had no X03 failure or new dump in three boots. A dependency or deadline inside X03 remains unverified. Keep preparation off the initialization path in the next comparison. |
| Memory benefit | The observed decreases in two-library private dirty memory were limited to partial coverage. Whole-system Pss moved in opposite directions across scenes. |
| Performance cost | Median playback busy time was 620.968 core-s on Dd and 617.940 on N2. Media CPU was 89.304 and 87.188 s. Three boots per arm and the delayed control do not establish a CPU improvement or overhead relative to ordinary startup. |
| Implementation effort | The late path needs a one-use handoff, namespace checks, volatile provisioning and coverage diagnostics. Production use still requires the separate platform and security review. |
