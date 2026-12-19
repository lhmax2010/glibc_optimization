# Arena limits, periodic latency and application launch on TV-D

**Retain automatic arena sizing by default.** Evaluate limit 4 selectively where a 32-bit process approaches its address ceiling. Do not roll out either fixed limit to latency-sensitive services on the strength of these tests.

## 1. Function and stability risk

**Low in the tested scope.** Arena limits are an existing glibc feature. The six application boots completed 90 measured launches and six full playbacks. The same failure sets recurred across builds, including the known media-service status after playback. No new dump appeared. Longer operation, more applications and compatibility under sustained load remain unverified.

## 2. Memory benefit

The compiled limit of one reduced median system Pss relative to the rebuilt control by 8,971 KiB idle and 6,460 KiB during playback. With assemblies excluded the differences were 4,687 and 2,901 KiB. The latter direction held in all three paired rounds. The corresponding differences at four were only 616 and 156 KiB and changed direction across rounds. The total virtual reservation proxy fell by 247,048 and 246,432 KiB at one, and by 142,288 and 138,196 KiB at four. These are cross-process totals. The benefit to any single process is smaller and workload-dependent.

In the launch study one .NET application process had a median repeat-launch Pss of 29,460 KiB in the control, 29,599 KiB with limit 1 and 29,385 KiB with limit 4. No broad per-app resident saving is established. Two launch boots per build are too few for a stable estimate.

## 3. Performance cost

In the earlier four-thread study, the limit-one throughput penalty was 72.4% for mixed allocation and 67.0% for thread churn. With unbound background workers the periodic thread exceeded 1 ms in 1,134 of 177,027 executed cycles at one versus 188 of 177,643 in the control. With unbound workers the median run p99.9 rose from 766 to 2,347 µs. At limit 4 the separate throughput changes were +0.8% and −1.8%, yet two same-CPU runs showed p99.9 above 4 ms. Limit 4 therefore needs its own tail-latency validation. Median first launch for the managed application increased by 300 ms at one and 160 ms at four.

In the earlier playback comparison, system busy CPU time per 600 s fell by 84.0 and 62.7 core-seconds at one and four. Media CPU changed by −1.8 and +1.2 seconds. Ranges overlapped. CPU time does not identify blocking time.

## 4. Implementation effort

The source edit is small. The larger work is to match performance builds, preserve runtime selection, validate scheduler behavior and provide a supported return to automatic sizing. Before rollout, test mixed thread priorities, concurrent decode and seek, browser workers, managed startup and garbage collection. Record allocator wait and hold times, scheduling delays, frame and audio deadlines and repeated launches. Agree on tail-latency limits before selecting a default.

The compiled builds are ab1 (control), ab2 (limit 1) and ab3 (limit 4). Lowercase a, b and c identify the corresponding boot rows. Performance payload layout and the [earlier memory and throughput study](../task32/README.md) provide the comparison basis. [Route A review](route_a_review.md) is a separate design decision.

For engineering review, public Tizen glibc (tizen_base d319f41) uses an ordinary private lock without priority inheritance in malloc/arena.c line 136, sysdeps/nptl/libc-lockP.h line 112 and nptl/lowlevellock.c lines 25–34. A high-priority thread may wait for a preempted holder. These runs measured elapsed time only. Priority inversion as the cause of a given outlier is unverified. The same public source uses zero internally for automatic sizing at malloc/arena.c lines 828–841 but accepts explicit values from one at elf/dl-tunables.list lines 58–62 and rejects out-of-range input at elf/dl-tunables.c lines 111–115. If unchanged in the product, setting zero in the environment cannot restore automatic sizing after a positive compiled default. Please confirm the product parser and rollback mechanism.

## Periodic allocation latency

Stock software used the existing arena tunable. Each cell contains three interleaved 60 s runs on one idle system boot. A FIFO priority 50 thread pinned to CPU 3 used absolute 1 ms releases. It allocated nine blocks from 16 to 4,096 bytes, doubling each time, touched both ends and freed them in reverse order. Three ordinary nice-10 workers continually replaced random entries in separate 1,024-slot pools with sizes from 16 to 16,384 bytes. Unbound workers inherited a four-CPU mask. The second scenario pinned all threads to CPU 3.

The timer starts on return from sleep and ends after the last free. This includes allocator work and any interruption during that interval. It excludes time spent waiting to wake. Percentiles use nearest ranks within each run. Values below are medians of three run summaries with the minimum and maximum in parentheses. Max is the run maximum. Overruns count executed cycles strictly longer than 1 ms. Background throughput counts replacements in millions per second.

| Workers | Setting | p50 µs | p99 µs | p99.9 µs | Max µs | Overruns | M ops/s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Unbound | Control | 30.58 (30.42–31.5) | 298.58 (45.25–334.42) | 766.42 (491.5–1,225.92) | 2,810.25 (2,402.33–9,091.08) | 35 (24–129) | 1.9 (1.88–1.92) |
| Unbound | Limit 4 | 30.17 (30.08–31.17) | 98.08 (43.58–1,031.67) | 583.83 (509.33–1,533.08) | 2,310.92 (1,860.08–3,741.67) | 6 (4–1,022) | 1.89 (1.86–1.9) |
| Unbound | Limit 1 | 34.33 (32.33–34.83) | 808.33 (707.5–818.75) | 2,346.58 (2,282.92–2,634.17) | 16,128.17 (8,739.42–19,694.5) | 372 (343–419) | 0.4 (0.39–0.41) |
| Same CPU | Control | 26.92 (26.92–27) | 44.75 (41.5–50.25) | 323.42 (319.83–444.17) | 6,155.17 (4,687.83–10,037.42) | 7 (6–8) | 0.62 (0.62–0.62) |
| Same CPU | Limit 4 | 26.92 (26.58–26.92) | 102.92 (94.83–276.25) | 4,642.25 (374.25–5,179.58) | 9,854.08 (5,093.33–10,187.75) | 185 (5–187) | 0.63 (0.62–0.63) |
| Same CPU | Limit 1 | 43 (42.67–43.17) | 131.33 (81–341.33) | 623.33 (443.75–782.67) | 6,333.83 (5,202.33–9,773.92) | 22 (21–26) | 0.78 (0.75–0.78) |

With unbound workers, the overrun totals were 188 of 177,643 executed cycles for automatic sizing, 1,032 of 176,819 for four and 1,134 of 177,027 for one. On the same CPU they were 21 of 179,685, 377 of 178,186 and 69 of 179,537 respectively. The unbound one-arena runs all exceeded 340 overruns. Four arenas had a low unbound median but one run reached 1,022. With all threads on one CPU, four arenas produced 5, 185 and 187 overruns. Retaining all runs matters. The measurements cannot attribute a given delay to a specific lock holder. Audio dropouts were outside the scope of these synthetic timings.

### Individual runs in execution order

Late includes wake-up delay and counts completions after the next scheduled release. Skipped counts releases omitted to avoid FIFO catch-up. Executed plus skipped equals 60,000 per run. The columns overlap. The wake column reports the separate p99 scheduling delay. M ops/s divides completed background replacements by the nominal 60 seconds.

| Run | Placement | Cap | Executed | Skipped | Late | Over 1 ms | Wake µs | p50 µs | p99 µs | p99.9 µs | Max µs | M ops/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | free | auto | 59,514 | 486 | 222 | 24 | 768.99 | 30.58 | 45.25 | 766.42 | 2,810.25 | 1.88 |
| 2 | same | 1 | 59,870 | 130 | 76 | 26 | 325 | 42.67 | 131.33 | 623.33 | 5,202.33 | 0.78 |
| 3 | free | 4 | 59,421 | 579 | 297 | 4 | 870.65 | 30.17 | 43.58 | 583.83 | 2,310.92 | 1.89 |
| 4 | same | auto | 59,892 | 108 | 60 | 8 | 368.9 | 26.92 | 41.5 | 319.83 | 10,037.42 | 0.62 |
| 5 | free | 1 | 59,148 | 852 | 500 | 343 | 443.5 | 34.83 | 707.5 | 2,346.58 | 16,128.17 | 0.41 |
| 6 | same | 4 | 59,858 | 142 | 99 | 5 | 581 | 26.58 | 276.25 | 374.25 | 5,093.33 | 0.62 |
| 7 | free | 4 | 57,833 | 2,167 | 1,736 | 1,022 | 438.74 | 31.17 | 1,031.67 | 1,533.08 | 3,741.67 | 1.9 |
| 8 | same | auto | 59,906 | 94 | 62 | 6 | 405.5 | 26.92 | 44.75 | 323.42 | 4,687.83 | 0.62 |
| 9 | free | 1 | 59,054 | 946 | 522 | 372 | 455.74 | 34.33 | 818.75 | 2,282.92 | 19,694.5 | 0.39 |
| 10 | same | 4 | 59,128 | 872 | 336 | 185 | 818.99 | 26.92 | 94.83 | 4,642.25 | 9,854.08 | 0.63 |
| 11 | free | auto | 58,546 | 1,454 | 844 | 129 | 1,078 | 31.5 | 334.42 | 1,225.92 | 9,091.08 | 1.92 |
| 12 | same | 1 | 59,845 | 155 | 90 | 22 | 304.49 | 43 | 341.33 | 782.67 | 9,773.92 | 0.75 |
| 13 | free | 1 | 58,825 | 1,175 | 744 | 419 | 827.83 | 32.33 | 808.33 | 2,634.17 | 8,739.42 | 0.4 |
| 14 | same | 4 | 59,200 | 800 | 213 | 187 | 453.99 | 26.92 | 102.92 | 5,179.58 | 10,187.75 | 0.63 |
| 15 | free | auto | 59,583 | 417 | 240 | 35 | 714.58 | 30.42 | 298.58 | 491.5 | 2,402.33 | 1.9 |
| 16 | same | 1 | 59,822 | 178 | 116 | 21 | 538.24 | 43.17 | 81 | 443.75 | 6,333.83 | 0.78 |
| 17 | free | 4 | 59,565 | 435 | 208 | 6 | 638.25 | 30.08 | 98.08 | 509.33 | 1,860.08 | 1.86 |
| 18 | same | auto | 59,887 | 113 | 74 | 7 | 435.15 | 27 | 50.25 | 444.17 | 6,155.17 | 0.62 |

[Benchmark source](../../../tools/rt_alloc_latency/rt_alloc_latency.c) built for ARMv7 with GCC 14.2, C11, -O2 and pthreads. Source SHA-256 `55f4f3f0b101493a729b6528ae557a6480c1a0183b16fabe17b375f9c915bd96`. Executable SHA-256 `864576eafa6fc78c3f0904eea73320553249928ec44c30287c2f7478140b0096`. The process rejected secure execution and checked FIFO priority and worker scheduling. The lowest pre-run MemAvailable was 1,130,808 KiB against a 614,400 KiB floor. The kernel runtime and period remained 950,000 and 1,000,000 µs. No OOM or LMK kill or two-minute transport outage was detected. The executable and its temporary directory were removed before any package switch.

## Application launch

Six independent boots, two per build, followed the order control, limit 1, limit 4, limit 4, limit 1, control. On each boot the system idled to 480 s. The Web, .NET and native applications each ran five times in that order. Each launch followed a stopped-state check and a 10 s wait. The timer runs on the device from immediately before the launch request until the first platform focus observation matching the returned PID. Polling sleeps 40 ms between queries. The interval also includes query execution, launcher processing and 10 ms uptime quantization. Focus does not prove that content is fully rendered.

Each observation records the application PID's Pss in KiB and a secondary-heap proxy about five seconds after focus, following sync and a cache drop. The proxy counts adjacent private writable and inaccessible anonymous mappings spanning at most 1 MiB from a 1 MiB boundary. One arena may have multiple such heaps. Other allocators can match. Pss excludes separate renderer or service processes. Subsequent launches follow termination and process exit, with prior cache drops. They do not represent unrestricted warm-cache use.

First means one observation per boot. Repeat pools four launches per boot. Each cell shows the median and range. The repeats share two boots. Changes are relative to the matching control median.

| App | Launch | Setting | n | Focus ms | Δ ms | Pss KiB | Pairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Web | First | Control | 2 | 1,635 (1,510–1,760) | 0 | 97,270 (97,237–97,303) | 9 (8–10) |
| Web | First | Limit 1 | 2 | 1,685 (1,550–1,820) | 50 | 97,515.5 (97,501–97,530) | 0 (0–0) |
| Web | First | Limit 4 | 2 | 1,780 (1,740–1,820) | 145 | 97,427 (97,407–97,447) | 4.5 (2–7) |
| Web | Repeat | Control | 8 | 1,300 (1,080–1,520) | 0 | 100,557 (100,359–100,783) | 8.5 (5–12) |
| Web | Repeat | Limit 1 | 8 | 1,590 (1,180–2,060) | 290 | 100,238.5 (100,019–100,410) | 0 (0–0) |
| Web | Repeat | Limit 4 | 8 | 1,355 (1,030–2,030) | 55 | 100,324 (100,180–100,523) | 6.5 (3–9) |
| .NET | First | Control | 2 | 2,420 (2,360–2,480) | 0 | 28,715.5 (28,609–28,822) | 6 (6–6) |
| .NET | First | Limit 1 | 2 | 2,720 (2,460–2,980) | 300 | 28,811.5 (28,799–28,824) | 0.5 (0–1) |
| .NET | First | Limit 4 | 2 | 2,580 (2,560–2,600) | 160 | 28,050.5 (27,369–28,732) | 2 (2–2) |
| .NET | Repeat | Control | 8 | 1,890 (1,570–2,010) | 0 | 29,460 (29,350–29,552) | 6 (5–8) |
| .NET | Repeat | Limit 1 | 8 | 1,900 (1,640–2,070) | 10 | 29,599 (29,506–29,665) | 0.5 (0–1) |
| .NET | Repeat | Limit 4 | 8 | 1,865 (1,580–2,010) | -25 | 29,385 (29,241–29,512) | 4 (2–4) |
| Native | First | Control | 2 | 1,525 (1,520–1,530) | 0 | 17,339 (17,321–17,357) | 3 (3–3) |
| Native | First | Limit 1 | 2 | 1,505 (1,440–1,570) | -20 | 17,283.5 (17,270–17,297) | 0 (0–0) |
| Native | First | Limit 4 | 2 | 1,505 (1,470–1,540) | -20 | 17,300 (17,286–17,314) | 2 (2–2) |
| Native | Repeat | Control | 8 | 1,200 (1,190–1,380) | 0 | 19,665 (19,635–19,683) | 3 (2–4) |
| Native | Repeat | Limit 1 | 8 | 1,185 (1,150–1,290) | -15 | 19,658.5 (19,614–19,707) | 0 (0–0) |
| Native | Repeat | Limit 4 | 8 | 1,180 (1,090–1,280) | -20 | 19,664 (19,635–19,681) | 1 (1–1) |

The largest median increases were +300 ms for first launch of the .NET app and +290 ms for repeat launch of the Web app at limit 1. At four, the first-launch Web and .NET medians rose 145 and 160 ms. Native median changes were within 20 ms. The two-boot ranges overlap in many cells. Small differences can be below the polling interval. The sample does not establish general launch-time equivalence or a consistent penalty across applications.

### Boot-level results

The launcher returned a PID on each measured start. After each termination, the controller checked that the app was no longer running and its previous PID and start-time pair had disappeared. The first requests fell at uptime 490.48 to 490.55 s.

The installed Web guide mapped the Web engine, the managed list mapped CoreCLR, and the native guide had a native UI manifest and mapped its application code. All three could close and return focus without intervention. A different candidate failed the focus match in a stock pilot and was excluded before the measured boots. Each triplet is focus ms / Pss KiB / candidate heap pairs. The first column after the app is the first launch on that boot.

| Boot | App | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| r1a | Web | 1510 / 97237 / 10 | 1520 / 100581 / 6 | 1290 / 100485 / 12 | 1500 / 100783 / 9 | 1120 / 100359 / 8 |
| r1a | .NET | 2480 / 28609 / 6 | 1570 / 29369 / 5 | 1800 / 29404 / 8 | 2010 / 29350 / 6 | 1940 / 29380 / 5 |
| r1a | Native | 1530 / 17321 / 3 | 1190 / 19667 / 4 | 1380 / 19659 / 3 | 1200 / 19670 / 3 | 1200 / 19663 / 2 |
| r1b | Web | 1550 / 97530 / 0 | 1210 / 100019 / 0 | 1180 / 100247 / 0 | 1730 / 100410 / 0 | 1350 / 100230 / 0 |
| r1b | .NET | 2980 / 28799 / 1 | 1900 / 29535 / 1 | 1640 / 29622 / 1 | 1920 / 29506 / 1 | 1870 / 29610 / 1 |
| r1b | Native | 1570 / 17297 / 0 | 1180 / 19614 / 0 | 1180 / 19639 / 0 | 1150 / 19659 / 0 | 1190 / 19670 / 0 |
| r1c | Web | 1820 / 97447 / 2 | 1030 / 100344 / 6 | 1400 / 100180 / 8 | 2030 / 100275 / 7 | 1310 / 100523 / 9 |
| r1c | .NET | 2600 / 28732 / 2 | 1750 / 29433 / 4 | 2010 / 29505 / 4 | 1900 / 29512 / 4 | 2000 / 29510 / 4 |
| r1c | Native | 1470 / 17314 / 2 | 1220 / 19648 / 1 | 1280 / 19635 / 1 | 1150 / 19676 / 1 | 1170 / 19679 / 1 |
| r2c | Web | 1740 / 97407 / 7 | 2020 / 100450 / 4 | 1170 / 100210 / 3 | 1880 / 100304 / 5 | 1080 / 100356 / 8 |
| r2c | .NET | 2560 / 27369 / 2 | 1580 / 29241 / 4 | 1920 / 29287 / 2 | 1710 / 29256 / 3 | 1830 / 29337 / 3 |
| r2c | Native | 1540 / 17286 / 2 | 1170 / 19653 / 1 | 1190 / 19671 / 1 | 1090 / 19657 / 1 | 1250 / 19681 / 1 |
| r2b | Web | 1820 / 97501 / 0 | 1950 / 100163 / 0 | 2060 / 100351 / 0 | 2040 / 100085 / 0 | 1450 / 100313 / 0 |
| r2b | .NET | 2460 / 28824 / 0 | 2070 / 29641 / 0 | 1880 / 29559 / 0 | 2020 / 29588 / 0 | 1900 / 29665 / 0 |
| r2b | Native | 1440 / 17270 / 0 | 1230 / 19658 / 0 | 1170 / 19687 / 0 | 1210 / 19634 / 0 | 1290 / 19707 / 0 |
| r2a | Web | 1760 / 97303 / 8 | 1080 / 100363 / 10 | 1410 / 100631 / 8 | 1310 / 100621 / 12 | 1110 / 100533 / 5 |
| r2a | .NET | 2360 / 28822 / 6 | 1850 / 29532 / 7 | 1950 / 29516 / 6 | 1930 / 29552 / 7 | 1760 / 29539 / 6 |
| r2a | Native | 1520 / 17357 / 3 | 1200 / 19683 / 3 | 1230 / 19635 / 3 | 1210 / 19662 / 3 | 1190 / 19683 / 3 |

The .NET process retained one candidate pair in some limit-one launches. The VMA shape cannot prove a second arena or override. All 90 application map records include the versioned libc target. Exact app IDs, launch results, binary paths, process start checks and maps are recorded privately.

## Boot and recovery checks

First request times are uptime seconds. Playback duration runs from the media PID's hardware decoder STREAMON to its video sink EOS. The three failure columns count the same unit sets seen in the earlier control at those stages. The on-demand service was running during playback and entered its known failed state after closure. Both resident services stayed up at each check. Monitored dump counts are before and after playback.

| Boot | Setting | Web | Managed | Native | Duration s | At boot | Playing | Closed | Dumps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| r1a | Control | 490.53 | 591.26 | 688.59 | 630.23 | 5 | 6 | 7 | 0 / 0 |
| r1b | Limit 1 | 490.55 | 591.89 | 689.8 | 630.25 | 5 | 6 | 7 | 0 / 0 |
| r1c | Limit 4 | 490.48 | 589.96 | 687.7 | 630.34 | 5 | 6 | 7 | 0 / 0 |
| r2c | Limit 4 | 490.5 | 592.47 | 689.65 | 630.36 | 5 | 6 | 7 | 0 / 0 |
| r2b | Limit 1 | 490.5 | 591.63 | 690.67 | 630.28 | 5 | 6 | 7 | 0 / 0 |
| r2a | Control | 490.54 | 591.74 | 689.06 | 630.44 | 5 | 6 | 7 | 0 / 0 |

The delivery passed 42 checks. Five two-package transactions covered six fresh boots. Each switch retained a rescue shell, checked a fresh ordinary shell, preserved the relative link text, used the corresponding performance payload and checked build identity, owner, modes and labels. PID 1 and two resident services matched mapped device, inode and hash after each reboot. No Smack rules or policy were loaded or changed for this trial. Each timed benchmark run and each application memory sample had sync and a drop_caches value of 3 immediately before measurement.

The database-only downgrade restored 1.119. The original hard-linked auxiliary file was restored, the verified extra directory attribute removed once, and the empty RPM lock removed after inode, process and open-file checks. The rollback removed 432 verified upper additions and rebooted. All 314 file records and 39 absences matched, including the libc link, digest, mapped target and visible attributes. The two package verification outputs matched their pre-installation results, including pre-existing differences. The 510 scoped entries and 87 monitored upper entries matched before rescue cleanup. Only the three expected rescue entries disappeared afterward.

The clip, helper, backup and rescue files were removed. UID 5001 was verified after root off. The targeted connection was closed and both project locks released. Total session time was 183.8 minutes of 480. The USB drive can be removed.
