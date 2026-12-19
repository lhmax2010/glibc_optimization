# Arena limits on TV-D

[First-round report](interim.md) · [Stock controls](../task31/README.md)

[Benchmark](#stock-four-thread-benchmark) · [Memory](#system-memory) · [CPU](#playback-cpu) · [Boot checks](#boot-checks-and-five-process-screen) · [Restoration](#restoration-and-scope-of-verification) · [Paired changes](#within-round-checks) · [Process tables](#process-comparisons)

## Decision and four-part assessment

**Keep automatic sizing as the general default. Test four arenas first where 32-bit address space is tight.** One arena eliminated the secondary-heap signature and gave the lowest measured Pss, but cost roughly two thirds of benchmark throughput. Cap four retained most of the observed throughput while reducing address reservations. It needs a latency check under thread churn.

### 1. Function and stability risk — low for this change

The limit uses an existing glibc control. All nine compiled boots and the restored boot reached video EOS. The three service checks passed in their expected phases, failure sets repeated across builds, and the monitored dump directories stayed empty. No crash or functional regression was observed in this scope. Other applications, long uptimes, repeated launches and compatibility under sustained load remain unverified.

### 2. Memory benefit and certainty

Compared with the rebuilt automatic control, the one-arena build lowered system Pss by 8,971 KiB idle and 6,460 KiB playing. Excluding assemblies leaves 4,687 and 2,901 KiB. Both Pss measures were lower in all three rounds in both scenes. The playback advantage excluding assemblies ranged from 1,820 to 5,147 KiB across rounds. This is a repeatable observation in a small sample on one device. It does not establish a product-wide saving.

The largest effect is in **virtual address reservations**. Cap one removed the measured suffixes. Cap four reduced them by 142,288 KiB idle and 138,196 KiB playing. Address space belongs to each process. For example, these system sums do not imply that any single process gained 138,196 KiB of headroom. Excluding assemblies, the cap-four Pss advantage was only 616 and 156 KiB and changed sign by round.

The named main heap grew under cap one by 16,552 KiB idle and 39,280 KiB playing. Even after combining heap and anonymous Pss per sweep, the totals rose by 4,265 and 7,285 KiB. In playback, G052 added 20,768 KiB of named heap and lost 17,680 KiB of anonymous Pss while its total median Pss remained 35,587 KiB. The difference between the system trend and heap trend requires contributions outside that pair of categories. Exact causation is unverified.

The rebuilt control was 1,832 KiB above historical stock at idle and 2,098 KiB above it during playback. After excluding assemblies it was 1,647.5 and 71.5 KiB lower. The restored boot was within the historical system Pss ranges in both scenes. Use ab1 for treatment comparisons. The historical controls cannot isolate recompilation from ordinary drift.

### 3. Performance cost

Cap one reduced median four-thread throughput by 72.4% for mixed and 67.0% for thread-churn. Its p99 reached 85.1 and 94.8 microseconds, respectively. Cap four changed throughput by +0.8% and −1.8%. Its churn p99 rose 23.6%, from 8,432 to 10,420 ns. These short stock-runtime trials test the setting separately from the compiled system measurements.

Per 600 s of playback, median system busy CPU time fell by 84.0 core-seconds for one and 62.7 for four relative to ab1. Media CPU changed by −1.8 and +1.2 seconds. The ranges overlap and the system changes vary by round. Sampling, background work and waiting can all affect CPU time. A lower busy counter alone cannot establish higher throughput or better frame delivery.

### 4. Implementation effort

Changing a default is a small source edit. Matching the performance payload, checking runtime selection, defining a supported return to automatic sizing and testing concurrent clients dominate deployment work. A cap of four needs the same validation as one. Start with address-constrained clients and measure allocator lock waits, frame and audio deadlines, high-percentile launch latency, browser and managed workloads.

## Benefits and costs by setting

Memory columns show idle / playback changes in KiB against ab1. CPU is playback core-seconds per 600 s against ab1. Benchmark changes use the stock automatic run for the corresponding profile. The two experiments answer complementary questions.

| Default | Δ Pss | Δ Pss excluding assemblies | Δ reserved VA | Δ mixed / churn ops/s | Δ mixed / churn p99 | Δ system / media CPU |
| --- | --- | --- | --- | --- | --- | --- |
| ab1 · automatic | reference | reference | reference | reference | reference | reference |
| ab2 · one | −8,971 / −6,460 | −4,687 / −2,901 | −247,048 / −246,432 | −72.4% / −67.0% | +981.2% / +1,023.8% | −84.0 / −1.8 |
| ab3 · four | −2,624 / −3,664 | −616 / −156 | −142,288 / −138,196 | +0.8% / −1.8% | −2.2% / +23.6% | −62.7 / +1.2 |

## Stock four-thread benchmark

TV-D ran the stock performance runtime as root with AT_SECURE = 0 in all 18 trials. Each trial began with sync and a cache drop of 3. The smallest pre-run MemAvailable was 1,125,172 KiB against a 614,400 KiB floor. Kernel checks detected no OOM or LMK kill during the trials. The executable and XML files were removed before installation.

The ARMv7 build used GCC 14.2 at -O2 and the earliest archived repository v1.1 source, commit 8224138 from 14 August 2026. Source SHA-256 was `5ff833f9c451c1fd1213d1c77c24b9e2ee39aadf92d029f960c4cff1ae6e2466` and executable SHA-256 was `ac5a703690244a04905a9de9ebbb3454c66cc68efa6bd4fb821d931775f34c56`. Exact source identity with July is unverified. The recorded Batch 2.5 Part A command matches four threads, seed 20260708, 5 s warm-up, 30 s measurement and 10 s idle. Auto unsets GLIBC_TUNABLES. Numeric settings select glibc.malloc.arena_max. Run order uses M for mixed and T for thread-churn.

Mauto → T1 → M4 → Tauto → M1 → T4 → M4 → Tauto → M1 → T4 → Mauto → T1 → M1 → T4 → Mauto → T1 → M4 → Tauto

Medians across runs. Throughput changes use each platform and workload's own automatic control. Latencies are ns. Peak is VmHWM, active is median measurement RSS and end is idle RSS, all KiB. Arenas come from measurement-phase malloc_info. July values use [Batch 2.5 Part A](../../../data/derived/batch25/run_summary.tsv). A dash means unavailable in that summary. July had no cap-one cell. Hardware and operating conditions differ, so compare within-platform changes.

| Platform | Profile | Cap | n | Ops/s | Change | p50 | p99 | Peak | Active | End | Arenas |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TV-D | mixed | auto | 3 | 835,373 | +0.0% | 856 | 7,868 | 35,640 | 34,368 | 34,384 | 5 |
| TV-D | mixed | 1 | 3 | 230,354 | -72.4% | 971 | 85,069 | 32,896 | 32,128 | 32,148 | 1 |
| TV-D | mixed | 4 | 3 | 842,077 | +0.8% | 872 | 7,692 | 34,940 | 34,192 | 34,208 | 4 |
| RPi4 | mixed | auto | 3 | 2,008,889 | +0.0% | 257 | 1,219 | — | 115,076 | 115,112 | — |
| RPi4 | mixed | 2 | 3 | 1,087,238 | -45.9% | 423 | 17,580 | — | 109,188 | 109,200 | — |
| RPi4 | mixed | 3 | 3 | 1,567,804 | -22.0% | 279 | 6,766 | — | 110,936 | 110,948 | — |
| RPi4 | mixed | 4 | 3 | 2,029,159 | +1.0% | 246 | 1,188 | — | 113,448 | 113,460 | — |
| TV-D | thread-churn | auto | 3 | 618,565 | +0.0% | 751 | 8,432 | 35,664 | 33,704 | 33,720 | 5 |
| TV-D | thread-churn | 1 | 3 | 203,861 | -67.0% | 838 | 94,757 | 32,792 | 19,460 | 19,480 | 1 |
| TV-D | thread-churn | 4 | 3 | 607,155 | -1.8% | 744 | 10,420 | 35,916 | 34,000 | 34,016 | 4 |
| RPi4 | thread-churn | auto | 5 | 1,783,898 | +0.0% | 253 | 1,645 | — | 72,708 | 72,740 | — |
| RPi4 | thread-churn | 2 | 5 | 993,352 | -44.3% | 366 | 20,493 | — | 94,528 | 94,536 | — |
| RPi4 | thread-churn | 3 | 5 | 1,427,317 | -20.0% | 278 | 15,541 | — | 90,992 | 91,000 | — |
| RPi4 | thread-churn | 4 | 5 | 1,677,436 | -6.0% | 251 | 2,840 | — | 83,968 | 83,976 | — |

| TV-D profile | Cap | Ops/s, median (range) | p99 ns, median (range) | Arenas, median (range) |
| --- | --- | --- | --- | --- |
| mixed | auto | 835,373 (787,254–843,203) | 7,868 (7,837–7,874) | 5 (5–5) |
| mixed | 1 | 230,354 (226,585–235,028) | 85,069 (81,434–86,777) | 1 (1–1) |
| mixed | 4 | 842,077 (801,954–877,093) | 7,692 (7,564–7,708) | 4 (4–4) |
| thread-churn | auto | 618,565 (566,832–632,361) | 8,432 (8,401–8,451) | 5 (5–5) |
| thread-churn | 1 | 203,861 (202,772–205,987) | 94,757 (90,311–101,984) | 1 (1–1) |
| thread-churn | 4 | 607,155 (601,679–648,299) | 10,420 (8,504–11,403) | 4 (4–4) |

Arithmetic means reproduce the July mixed figures. Recomputing the means gives −45.7%, −21.9%, +1.0% for caps two, three and four. The mean-based TV-D changes for one and four are −71.9% and +2.2% in mixed and −66.3% and +2.2% in churn. The churn result for four crosses zero with the choice of statistic. A throughput improvement at four is unverified.

## Design and identity controls

The boot suffixes a, b and c denote ab1 (rebuilt automatic control), ab2 (cap one) and ab3 (cap four). The round prefix identifies an independent boot. The tested order was abc, cab, bca. Adjacent equal builds get distinct boots without an RPM transaction. Every boot repeats the same idle and playback schedule. There is no interaction estimate for a particular boot order.

The delivery passed 42 checksum entries and identified all three releases. Only the two installed subpackages change. A retained root shell with a stock rescue runtime covers each switch. A new UID 5001 shell lists the root immediately after each transaction and again after staging. The versioned target receives the build's performance payload and the active entry retains the original relative symlink text. Target SHA-256 and ELF build ID must match the delivery record. Ownership, modes, labels and a fresh process mapping are checked. After reboot PID 1 and two resident services must map the target device and inode. This controls the [variant mismatch](../task31/README.md) in earlier trials. A build ID identifies a payload. The screen below tests the expected effect. Individual process limits remain unverified.

The Task 31 collector records three idle sweeps around uptime 480, 530 and 580 seconds and three more at +60, +300 and +600 seconds from hardware decoder STREAMON. All 60 memory sweeps ran sync and wrote 3 to `drop_caches` before sampling. Playback uses the same 1080p clip and ordinary launch identity. The media PID must match the MFC event and reach sink EOS at 630.3 ± 2 seconds. Memory sampling uses root. A PID contributes only when its start time is stable and the mapping read completes. Each sweep reads processes in sequence.

## System memory

Each boot row uses three sweeps in one scene. Figures are medians, in KiB except counts. Pss includes all stable address spaces seen during the sweep. Excl subtracts assembly file Pss. H+A sums the named heap and anonymous Pss within each sweep before taking the median. Independently rounded or aggregated columns need not add up.

The [Task 31](../task31/README.md) heuristic counts an anonymous private writable VMA aligned to 1 MiB followed immediately by an anonymous no-access reservation in the same 1 MiB block. RSS, pair Pss and private dirty (PD) cover both VMAs. VA counts just the inaccessible suffix. Span includes both parts. VA sums process address space. It measures no physical RAM. A pair is a candidate secondary heap. One arena can own multiple heaps, other allocators can produce a similar shape and a fully committed heap can escape detection.

The historical stock group pools four [Task 29](../task29/README.md) boots B01–B04, [Task 30](../task30/README.md) V01 and Task 31 C01, C02 and V02. The restoration check is separate. The ab1 to stock contrast includes build, packaging, installation and time effects.

### Idle

| Boot | Build | Pss | Excl | Asm | H+A | Heap | Anon | Pairs | RSS | Pair Pss | PD | VA | Span |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B01 | Stock | 396,236 | 390,176 | 6,060 | 60,804 | 32,400 | 28,404 | 260 | 9,256 | 9,080 | 8,636 | 220,300 | 264,376 |
| B02 | Stock | 401,525 | 393,390 | 8,135 | 64,021 | 34,228 | 29,793 | 284 | 10,344 | 9,941 | 9,084 | 238,664 | 290,816 |
| B03 | Stock | 395,773 | 392,761 | 3,012 | 63,404 | 34,180 | 29,224 | 283 | 8,220 | 7,908 | 7,260 | 241,952 | 289,792 |
| B04 | Stock | 402,998 | 395,466 | 7,532 | 63,625 | 34,472 | 29,153 | 276 | 9,756 | 9,409 | 8,756 | 234,360 | 282,624 |
| V01 | Stock | 400,486 | 392,536 | 7,950 | 62,108 | 33,884 | 28,224 | 275 | 8,216 | 8,132 | 7,468 | 232,904 | 281,600 |
| C01 | Stock | 400,682 | 393,462 | 7,220 | 60,880 | 32,560 | 28,320 | 283 | 9,704 | 9,660 | 9,080 | 239,576 | 287,800 |
| C02 | Stock | 396,316 | 393,336 | 2,980 | 63,732 | 34,324 | 29,408 | 298 | 11,116 | 10,920 | 10,360 | 251,920 | 303,672 |
| V02 | Stock | 396,044 | 388,724 | 7,320 | 60,596 | 32,204 | 28,392 | 280 | 9,232 | 9,036 | 8,300 | 237,652 | 286,720 |
| r1a | ab1 | 400,233 | 391,401 | 8,832 | 61,468 | 33,172 | 28,144 | 290 | 8,676 | 8,608 | 7,828 | 247,048 | 295,948 |
| r1b | ab2 | 391,262 | 387,070 | 4,192 | 68,109 | 52,776 | 15,326 | 0 | 0 | 0 | 0 | 0 | 0 |
| r1c | ab3 | 401,530 | 395,022 | 6,508 | 62,300 | 35,612 | 26,688 | 126 | 5,880 | 5,788 | 5,328 | 104,760 | 129,024 |
| r2c | ab3 | 397,609 | 390,785 | 6,824 | 59,448 | 35,236 | 24,212 | 131 | 4,920 | 4,904 | 4,540 | 106,636 | 131,708 |
| r2a | ab1 | 403,946 | 395,474 | 8,472 | 64,900 | 35,632 | 29,268 | 291 | 8,496 | 8,412 | 7,736 | 248,372 | 297,984 |
| r2b | ab2 | 390,517 | 383,689 | 6,828 | 66,941 | 50,496 | 16,445 | 0 | 0 | 0 | 0 | 0 | 0 |
| r3b | ab2 | 393,382 | 386,714 | 6,668 | 65,237 | 50,772 | 14,438 | 0 | 0 | 0 | 0 | 0 | 0 |
| r3c | ab3 | 393,779 | 390,743 | 3,036 | 60,152 | 37,532 | 22,620 | 124 | 4,400 | 4,368 | 4,032 | 104,348 | 126,976 |
| r3a | ab1 | 395,189 | 387,281 | 7,908 | 62,676 | 34,220 | 28,456 | 288 | 8,320 | 8,136 | 7,300 | 244,960 | 294,912 |
| drift | Drift | 402,600 | 394,884 | 7,716 | 64,097 | 34,488 | 29,609 | 289 | 8,460 | 8,109 | 7,464 | 245,836 | 295,936 |

| Boot median (range) | ab1 | ab2 | ab3 | Drift | Stock |
| --- | --- | --- | --- | --- | --- |
| Pss | 400,233 (395,189–403,946) | 391,262 (390,517–393,382) | 397,609 (393,779–401,530) | 402,600 (402,600–402,600) | 398,401 (395,773–402,998) |
| Excl | 391,401 (387,281–395,474) | 386,714 (383,689–387,070) | 390,785 (390,743–395,022) | 394,884 (394,884–394,884) | 393,048.5 (388,724–395,466) |
| Asm | 8,472 (7,908–8,832) | 6,668 (4,192–6,828) | 6,508 (3,036–6,824) | 7,716 (7,716–7,716) | 7,270 (2,980–8,135) |
| H+A | 62,676 (61,468–64,900) | 66,941 (65,237–68,109) | 60,152 (59,448–62,300) | 64,097 (64,097–64,097) | 62,756 (60,596–64,021) |
| Heap | 34,220 (33,172–35,632) | 50,772 (50,496–52,776) | 35,612 (35,236–37,532) | 34,488 (34,488–34,488) | 34,032 (32,204–34,472) |
| Anon | 28,456 (28,144–29,268) | 15,326 (14,438–16,445) | 24,212 (22,620–26,688) | 29,609 (29,609–29,609) | 28,778.5 (28,224–29,793) |
| Pairs | 290 (288–291) | 0 (0–0) | 126 (124–131) | 289 (289–289) | 281.5 (260–298) |
| RSS | 8,496 (8,320–8,676) | 0 (0–0) | 4,920 (4,400–5,880) | 8,460 (8,460–8,460) | 9,480 (8,216–11,116) |
| Pair Pss | 8,412 (8,136–8,608) | 0 (0–0) | 4,904 (4,368–5,788) | 8,109 (8,109–8,109) | 9,244.5 (7,908–10,920) |
| PD | 7,736 (7,300–7,828) | 0 (0–0) | 4,540 (4,032–5,328) | 7,464 (7,464–7,464) | 8,696 (7,260–10,360) |
| VA | 247,048 (244,960–248,372) | 0 (0–0) | 104,760 (104,348–106,636) | 245,836 (245,836–245,836) | 238,158 (220,300–251,920) |
| Span | 295,948 (294,912–297,984) | 0 (0–0) | 129,024 (126,976–131,708) | 295,936 (295,936–295,936) | 287,260 (264,376–303,672) |

| Difference | Pss | Excl | Asm | H+A | Heap | Anon | Pairs | RSS | Pair Pss | PD | VA | Span |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ab2 − ab1 | -8,971 | -4,687 | -1,804 | +4,265 | +16,552 | -13,130 | -290 | -8,496 | -8,412 | -7,736 | -247,048 | -295,948 |
| ab3 − ab1 | -2,624 | -616 | -1,964 | -2,524 | +1,392 | -4,244 | -164 | -3,576 | -3,508 | -3,196 | -142,288 | -166,924 |
| ab2 − ab3 | -6,347 | -4,071 | +160 | +6,789 | +15,160 | -8,886 | -126 | -4,920 | -4,904 | -4,540 | -104,760 | -129,024 |
| ab1 − Stock | +1,832 | -1,647.5 | +1,202 | -80 | +188 | -322.5 | +8.5 | -984 | -832.5 | -960 | +8,890 | +8,688 |

### Playback

| Boot | Build | Pss | Excl | Asm | H+A | Heap | Anon | Pairs | RSS | Pair Pss | PD | VA | Span |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B01 | Stock | 452,730 | 446,670 | 6,060 | 104,560 | 69,916 | 34,708 | 262 | 10,756 | 10,580 | 10,128 | 221,444 | 266,424 |
| B02 | Stock | 455,318 | 447,183 | 8,135 | 103,157 | 51,756 | 51,401 | 297 | 24,128 | 23,725 | 22,792 | 237,356 | 304,128 |
| B03 | Stock | 450,090 | 447,078 | 3,012 | 104,256 | 51,712 | 52,544 | 303 | 24,444 | 24,140 | 23,352 | 244,608 | 310,272 |
| B04 | Stock | 456,865 | 449,333 | 7,532 | 103,397 | 51,988 | 51,401 | 293 | 24,380 | 24,033 | 23,356 | 235,084 | 300,032 |
| V01 | Stock | 454,778 | 446,828 | 7,950 | 104,000 | 51,456 | 52,536 | 294 | 25,492 | 25,408 | 24,628 | 232,936 | 301,056 |
| C01 | Stock | 455,931 | 448,711 | 7,220 | 101,760 | 51,212 | 50,636 | 300 | 25,772 | 25,728 | 25,080 | 239,344 | 305,208 |
| C02 | Stock | 451,247 | 448,267 | 2,980 | 102,984 | 52,380 | 50,564 | 308 | 21,760 | 21,564 | 20,784 | 251,556 | 313,912 |
| V02 | Stock | 452,633 | 445,313 | 7,320 | 102,536 | 51,200 | 51,336 | 294 | 24,260 | 24,064 | 23,256 | 236,940 | 301,056 |
| r1a | ab1 | 455,852 | 447,020 | 8,832 | 102,208 | 51,588 | 50,564 | 308 | 24,480 | 24,412 | 23,460 | 248,888 | 314,380 |
| r1b | ab2 | 449,392 | 445,200 | 4,192 | 111,117 | 91,508 | 19,649 | 0 | 0 | 0 | 0 | 0 | 0 |
| r1c | ab3 | 455,703 | 449,195 | 6,508 | 101,900 | 53,380 | 48,576 | 142 | 16,388 | 16,304 | 15,780 | 108,896 | 145,404 |
| r2c | ab3 | 452,188 | 445,364 | 6,824 | 99,260 | 53,132 | 46,172 | 150 | 19,760 | 19,744 | 19,372 | 108,236 | 151,164 |
| r2a | ab1 | 457,113 | 448,641 | 8,472 | 105,000 | 52,612 | 52,344 | 306 | 24,492 | 24,408 | 23,616 | 246,432 | 313,344 |
| r2b | ab2 | 450,986 | 444,158 | 6,828 | 111,845 | 90,800 | 21,045 | 0 | 0 | 0 | 0 | 0 | 0 |
| r3b | ab2 | 448,580 | 441,912 | 6,668 | 110,233 | 91,104 | 19,129 | 0 | 0 | 0 | 0 | 0 | 0 |
| r3c | ab3 | 449,939 | 446,903 | 3,036 | 100,928 | 56,160 | 44,740 | 138 | 16,100 | 16,068 | 15,648 | 105,148 | 141,312 |
| r3a | ab1 | 454,967 | 447,059 | 7,908 | 103,832 | 51,824 | 52,008 | 300 | 22,496 | 22,320 | 21,308 | 242,604 | 307,200 |
| drift | Drift | 456,652 | 448,936 | 7,716 | 104,265 | 51,868 | 52,397 | 303 | 22,776 | 22,425 | 21,592 | 244,748 | 310,272 |

| Boot median (range) | ab1 | ab2 | ab3 | Drift | Stock |
| --- | --- | --- | --- | --- | --- |
| Pss | 455,852 (454,967–457,113) | 449,392 (448,580–450,986) | 452,188 (449,939–455,703) | 456,652 (456,652–456,652) | 453,754 (450,090–456,865) |
| Excl | 447,059 (447,020–448,641) | 444,158 (441,912–445,200) | 446,903 (445,364–449,195) | 448,936 (448,936–448,936) | 447,130.5 (445,313–449,333) |
| Asm | 8,472 (7,908–8,832) | 6,668 (4,192–6,828) | 6,508 (3,036–6,824) | 7,716 (7,716–7,716) | 7,270 (2,980–8,135) |
| H+A | 103,832 (102,208–105,000) | 111,117 (110,233–111,845) | 100,928 (99,260–101,900) | 104,265 (104,265–104,265) | 103,277 (101,760–104,560) |
| Heap | 51,824 (51,588–52,612) | 91,104 (90,800–91,508) | 53,380 (53,132–56,160) | 51,868 (51,868–51,868) | 51,734 (51,200–69,916) |
| Anon | 52,008 (50,564–52,344) | 19,649 (19,129–21,045) | 46,172 (44,740–48,576) | 52,397 (52,397–52,397) | 51,368.5 (34,708–52,544) |
| Pairs | 306 (300–308) | 0 (0–0) | 142 (138–150) | 303 (303–303) | 295.5 (262–308) |
| RSS | 24,480 (22,496–24,492) | 0 (0–0) | 16,388 (16,100–19,760) | 22,776 (22,776–22,776) | 24,320 (10,756–25,772) |
| Pair Pss | 24,408 (22,320–24,412) | 0 (0–0) | 16,304 (16,068–19,744) | 22,425 (22,425–22,425) | 24,048.5 (10,580–25,728) |
| PD | 23,460 (21,308–23,616) | 0 (0–0) | 15,780 (15,648–19,372) | 21,592 (21,592–21,592) | 23,304 (10,128–25,080) |
| VA | 246,432 (242,604–248,888) | 0 (0–0) | 108,236 (105,148–108,896) | 244,748 (244,748–244,748) | 237,148 (221,444–251,556) |
| Span | 313,344 (307,200–314,380) | 0 (0–0) | 145,404 (141,312–151,164) | 310,272 (310,272–310,272) | 302,592 (266,424–313,912) |

| Difference | Pss | Excl | Asm | H+A | Heap | Anon | Pairs | RSS | Pair Pss | PD | VA | Span |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ab2 − ab1 | -6,460 | -2,901 | -1,804 | +7,285 | +39,280 | -32,359 | -306 | -24,480 | -24,408 | -23,460 | -246,432 | -313,344 |
| ab3 − ab1 | -3,664 | -156 | -1,964 | -2,904 | +1,556 | -5,836 | -164 | -8,092 | -8,104 | -7,680 | -138,196 | -167,940 |
| ab2 − ab3 | -2,796 | -2,745 | +160 | +10,189 | +37,724 | -26,523 | -142 | -16,388 | -16,304 | -15,780 | -108,236 | -145,404 |
| ab1 − Stock | +2,098 | -71.5 | +1,202 | +555 | +90 | +639.5 | +10.5 | +160 | +359.5 | +156 | +9,284 | +10,752 |

## Playback CPU

The observation window starts at the first observation after MFC STREAMON and ends at the last comparable sample before EOS. A PID and start-time check pairs media counters. Busy is summed core time from /proc/stat excluding idle and I/O wait. Media is process user plus system time. The conversion uses the measured 250 ticks/s. From, to and EOS are seconds relative to STREAMON. The last two columns scale observed CPU seconds to 600 wall seconds. The window includes sampling work. These counters cannot measure lock waits or frame deadlines.

Only C01, C02 and V02 have comparable historical CPU counters. Earlier stocks are excluded from CPU estimates.

| Boot | From | To | EOS | Busy | Media | Busy / 600 | Media / 600 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| r1a | 4.2 | 629.1 | 630.3 | 670.1 | 91.9 | 643.4 | 88.3 |
| r1b | 5.5 | 629.1 | 630.3 | 521.3 | 87.3 | 501.6 | 84 |
| r1c | 5.4 | 629.1 | 630.3 | 523.4 | 88.5 | 503.5 | 85.1 |
| r2c | 5.3 | 629.1 | 630.3 | 660.1 | 90.5 | 634.9 | 87 |
| r2a | 4.3 | 629.1 | 630.3 | 558.9 | 89.4 | 536.7 | 85.8 |
| r2b | 4.5 | 629.1 | 630.3 | 545.4 | 99.2 | 523.9 | 95.2 |
| r3b | 15.6 | 629.1 | 630.3 | 593.7 | 85.1 | 580.6 | 83.2 |
| r3c | 5.3 | 629.1 | 630.3 | 566.7 | 91.8 | 545.1 | 88.3 |
| r3a | 5.2 | 629.1 | 630.3 | 632 | 87.4 | 607.8 | 84 |
| drift | 4.8 | 629.1 | 630.3 | 522.9 | 95.7 | 502.5 | 91.9 |
| C01 | 16.2 | 629.1 | 630.3 | 574.9 | 95.2 | 562.8 | 93.2 |
| C02 | 4.8 | 629.1 | 630.3 | 646 | 92.5 | 620.8 | 88.9 |
| V02 | 5.3 | 629.1 | 630.3 | 591 | 92.3 | 568.4 | 88.8 |

| Median (range) | Busy | Media | Busy / 600 | Media / 600 |
| --- | --- | --- | --- | --- |
| ab1 | 632 (558.9–670.1) | 89.4 (87.4–91.9) | 607.8 (536.7–643.4) | 85.8 (84–88.3) |
| ab2 | 545.4 (521.3–593.7) | 87.3 (85.1–99.2) | 523.9 (501.6–580.6) | 84 (83.2–95.2) |
| ab3 | 566.7 (523.4–660.1) | 90.5 (88.5–91.8) | 545.1 (503.5–634.9) | 87 (85.1–88.3) |
| Drift | 522.9 (522.9–522.9) | 95.7 (95.7–95.7) | 502.5 (502.5–502.5) | 91.9 (91.9–91.9) |
| Stock | 591 (574.9–646) | 92.5 (92.3–95.2) | 568.4 (562.8–620.8) | 88.9 (88.8–93.2) |

| Difference | Busy | Media | Busy / 600 | Media / 600 |
| --- | --- | --- | --- | --- |
| ab2 − ab1 | -86.6 | -2 | -84 | -1.8 |
| ab3 − ab1 | -65.3 | +1.1 | -62.7 | +1.2 |
| ab2 − ab3 | -21.3 | -3.2 | -21.2 | -3 |
| ab1 − Stock | +41.1 | -3.1 | +39.4 | -3 |

## Boot checks and five-process screen

At boot and after playback the two resident checks must be running. The on-demand service joins them during playback. Failure sets are lists of stable aliases at boot, during playback and after closure. Dump counts refer to the monitored directories. Times give sweep starts in seconds since boot for idle and since MFC STREAMON for playback. Coverage is the range of stable nonempty process records per sweep.

| Boot | Idle 1 | Idle 2 | Idle 3 | +60 | +300 | +600 | Coverage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| r1a | 481.5 | 530.8 | 581.0 | 60.3 | 300.3 | 600.4 | 105–107 |
| r1b | 481.6 | 530.9 | 580.9 | 60.3 | 300.3 | 600.3 | 106–108 |
| r1c | 481.5 | 530.9 | 580.7 | 60.3 | 300.3 | 600.4 | 105–107 |
| r2c | 481.6 | 531.1 | 580.8 | 60.3 | 300.3 | 600.3 | 106–108 |
| r2a | 481.5 | 530.8 | 581.0 | 60.3 | 300.3 | 600.4 | 106–108 |
| r2b | 481.6 | 530.8 | 580.9 | 60.3 | 300.3 | 600.3 | 105–107 |
| r3b | 481.5 | 530.7 | 580.7 | 60.3 | 300.3 | 600.3 | 105–107 |
| r3c | 481.6 | 530.9 | 581.0 | 60.3 | 300.3 | 600.4 | 106–108 |
| r3a | 481.6 | 530.8 | 580.8 | 60.3 | 300.3 | 600.4 | 105–107 |
| drift | 481.5 | 530.8 | 580.8 | 60.3 | 300.3 | 600.3 | 106–108 |

| Boot | Running / 3 | Failed at boot | Playing | Closed | Dumps before/after |
| --- | --- | --- | --- | --- | --- |
| r1a | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |
| r1b | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |
| r1c | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |
| r2c | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |
| r2a | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |
| r2b | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |
| r3b | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |
| r3c | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |
| r3a | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |
| drift | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |

The screen reports the highest single-PID pair count over six sweeps for each required Task 31 alias and two other leading groups per boot. A dash means absent. Ties use ascending alias. The exception scan covers all recorded PIDs.

| Boot | G003 | G052 | G100 | Other 1 | Other 2 |
| --- | --- | --- | --- | --- | --- |
| r1a | 7 | 20 | 3 | G036 · 6 | G040 · 6 |
| r1b | 0 | 0 | 0 | G001 · 0 | G002 · 0 |
| r1c | 3 | 13 | 2 | G033 · 3 | G034 · 3 |
| r2c | 4 | 18 | 2 | G034 · 4 | G057 · 3 |
| r2a | 7 | 20 | 3 | G034 · 6 | G094 · 6 |
| r2b | 0 | 0 | 0 | G001 · 0 | G002 · 0 |
| r3b | 0 | 0 | 0 | G001 · 0 | G002 · 0 |
| r3c | 3 | 14 | 2 | G025 · 3 | G034 · 3 |
| r3a | 6 | 17 | 3 | G094 · 7 | G034 · 6 |
| drift | 6 | 18 | 3 | G059 · 7 | G012 · 6 |

| Boot | Above nominal threshold | Max pairs | PID observations |
| --- | --- | --- | --- |
| r1c | G052 | 13 | 3 |
| r2c | G003 | 4 | 3 |
| r2c | G034 | 4 | 6 |
| r2c | G052 | 18 | 3 |
| r3c | G052 | 14 | 3 |

### Interpreting the above-threshold observations

All 18 ab2 sweeps had zero pairs. G052 exceeded three on every ab3 playback boot. G003 and G034 also crossed the threshold on r2c. The screen flags **heaps**, whereas the control bounds **arenas**. In public Tizen glibc (tizen_base d319f41), malloc/malloc.c lines 2614–2627 attach a new heap to the existing arena when growth needs another allocation. Lines 5927–5941 walk that chain. Multiple heaps in one arena can therefore explain excess pairs. Other allocation mechanisms, overrides and false matches are unverified. Application-level malloc_info with heap counts per arena would distinguish these explanations. The stock benchmark's direct arena count applies only to that benchmark.

Across 5,749 stable process observations on compiled builds, no exact MALLOC_ARENA_MAX=1 environment entry was observed. All 19,173 recognized libc segment headers across the nine boots and restored boot named the versioned target. For each boot, the check used the overlay mount device and target inode from maps, then checked the mapped file's backing device, inode and digest through map_files. A mount device number can differ from a stat result on the underlying file.

## Restoration and scope of verification

Seven package transactions covered nine measured boots. The original database versions were restored with a database-only downgrade. The original A01 hard link was moved back and verified. The single extra D01 attribute matched the expected value, was removed once and was verified absent. The temporary helper was removed. The empty RPM lock matched its recorded inode, no RPM process or open descriptor was found, and its deletion was verified.

The rollback removed 432 confirmed additions from the upper layer. After reboot the two installed package versions were back at 1.119. The 314-entry check matched the pre-installation digests or link text, file types, modes, owners, labels and visible attributes. All 39 previously absent paths remained absent. The 510-entry scoped inventory and the full 87-entry monitored upper tree matched the installation snapshot before rescue cleanup. Removing the rescue directory and its two files left exactly the expected 84 entries. Both RPM verification commands returned 1 before and after the trial, with byte-identical output for each package. Existing image differences remain.

The restored stock run passed the same checks. The clip, benchmark, backup and rescue files were removed. Root mode was turned off, UID 5001 verified, only TV-D disconnected and both project locks released. The session used 255.3 minutes of the 420-minute window. **The USB drive can be removed.**

## Within-round checks

The main tables subtract the medians of each build’s boot summaries. The following sensitivity check pairs the three builds within each round first. Each cell shows round 1 / 2 / 3, followed by the median and range of those differences. The historical control has no matching rounds. Time of day and order within a round can still matter.

### Idle · paired changes

| Measure | ab2 − ab1 | ab3 − ab1 | ab2 − ab3 |
| --- | --- | --- | --- |
| Pss | -8,971 / -13,429 / -1,807 → -8,971 (-13,429 to -1,807) | +1,297 / -6,337 / -1,410 → -1,410 (-6,337–1,297) | -10,268 / -7,092 / -397 → -7,092 (-10,268 to -397) |
| Excl | -4,331 / -11,785 / -567 → -4,331 (-11,785 to -567) | +3,621 / -4,689 / +3,462 → 3,462 (-4,689–3,621) | -7,952 / -7,096 / -4,029 → -7,096 (-7,952 to -4,029) |
| H+A | +6,641 / +2,041 / +2,561 → 2,561 (2,041–6,641) | +832 / -5,452 / -2,524 → -2,524 (-5,452–832) | +5,809 / +7,493 / +5,085 → 5,809 (5,085–7,493) |
| Assemblies | -4,640 / -1,644 / -1,240 → -1,644 (-4,640 to -1,240) | -2,324 / -1,648 / -4,872 → -2,324 (-4,872 to -1,648) | -2,316 / +4 / +3,632 → 4 (-2,316–3,632) |
| Heap | +19,604 / +14,864 / +16,552 → 16,552 (14,864–19,604) | +2,440 / -396 / +3,312 → 2,440 (-396–3,312) | +17,164 / +15,260 / +13,240 → 15,260 (13,240–17,164) |
| Anon | -12,818 / -12,823 / -14,018 → -12,823 (-14,018 to -12,818) | -1,456 / -5,056 / -5,836 → -5,056 (-5,836 to -1,456) | -11,362 / -7,767 / -8,182 → -8,182 (-11,362 to -7,767) |
| Pairs | -290 / -291 / -288 → -290 (-291 to -288) | -164 / -160 / -164 → -164 (-164 to -160) | -126 / -131 / -124 → -126 (-131 to -124) |
| Pair RSS | -8,676 / -8,496 / -8,320 → -8,496 (-8,676 to -8,320) | -2,796 / -3,576 / -3,920 → -3,576 (-3,920 to -2,796) | -5,880 / -4,920 / -4,400 → -4,920 (-5,880 to -4,400) |
| Pair Pss | -8,608 / -8,412 / -8,136 → -8,412 (-8,608 to -8,136) | -2,820 / -3,508 / -3,768 → -3,508 (-3,768 to -2,820) | -5,788 / -4,904 / -4,368 → -4,904 (-5,788 to -4,368) |
| Pair PD | -7,828 / -7,736 / -7,300 → -7,736 (-7,828 to -7,300) | -2,500 / -3,196 / -3,268 → -3,196 (-3,268 to -2,500) | -5,328 / -4,540 / -4,032 → -4,540 (-5,328 to -4,032) |
| VA | -247,048 / -248,372 / -244,960 → -247,048 (-248,372 to -244,960) | -142,288 / -141,736 / -140,612 → -141,736 (-142,288 to -140,612) | -104,760 / -106,636 / -104,348 → -104,760 (-106,636 to -104,348) |
| Span | -295,948 / -297,984 / -294,912 → -295,948 (-297,984 to -294,912) | -166,924 / -166,276 / -167,936 → -166,924 (-167,936 to -166,276) | -129,024 / -131,708 / -126,976 → -129,024 (-131,708 to -126,976) |

### Playback · paired changes

| Measure | ab2 − ab1 | ab3 − ab1 | ab2 − ab3 |
| --- | --- | --- | --- |
| Pss | -6,460 / -6,127 / -6,387 → -6,387 (-6,460 to -6,127) | -149 / -4,925 / -5,028 → -4,925 (-5,028 to -149) | -6,311 / -1,202 / -1,359 → -1,359 (-6,311 to -1,202) |
| Excl | -1,820 / -4,483 / -5,147 → -4,483 (-5,147 to -1,820) | +2,175 / -3,277 / -156 → -156 (-3,277–2,175) | -3,995 / -1,206 / -4,991 → -3,995 (-4,991 to -1,206) |
| H+A | +8,909 / +6,845 / +6,401 → 6,845 (6,401–8,909) | -308 / -5,740 / -2,904 → -2,904 (-5,740 to -308) | +9,217 / +12,585 / +9,305 → 9,305 (9,217–12,585) |
| Assemblies | -4,640 / -1,644 / -1,240 → -1,644 (-4,640 to -1,240) | -2,324 / -1,648 / -4,872 → -2,324 (-4,872 to -1,648) | -2,316 / +4 / +3,632 → 4 (-2,316–3,632) |
| Heap | +39,920 / +38,188 / +39,280 → 39,280 (38,188–39,920) | +1,792 / +520 / +4,336 → 1,792 (520–4,336) | +38,128 / +37,668 / +34,944 → 37,668 (34,944–38,128) |
| Anon | -30,915 / -31,299 / -32,879 → -31,299 (-32,879 to -30,915) | -1,988 / -6,172 / -7,268 → -6,172 (-7,268 to -1,988) | -28,927 / -25,127 / -25,611 → -25,611 (-28,927 to -25,127) |
| Pairs | -308 / -306 / -300 → -306 (-308 to -300) | -166 / -156 / -162 → -162 (-166 to -156) | -142 / -150 / -138 → -142 (-150 to -138) |
| Pair RSS | -24,480 / -24,492 / -22,496 → -24,480 (-24,492 to -22,496) | -8,092 / -4,732 / -6,396 → -6,396 (-8,092 to -4,732) | -16,388 / -19,760 / -16,100 → -16,388 (-19,760 to -16,100) |
| Pair Pss | -24,412 / -24,408 / -22,320 → -24,408 (-24,412 to -22,320) | -8,108 / -4,664 / -6,252 → -6,252 (-8,108 to -4,664) | -16,304 / -19,744 / -16,068 → -16,304 (-19,744 to -16,068) |
| Pair PD | -23,460 / -23,616 / -21,308 → -23,460 (-23,616 to -21,308) | -7,680 / -4,244 / -5,660 → -5,660 (-7,680 to -4,244) | -15,780 / -19,372 / -15,648 → -15,780 (-19,372 to -15,648) |
| VA | -248,888 / -246,432 / -242,604 → -246,432 (-248,888 to -242,604) | -139,992 / -138,196 / -137,456 → -138,196 (-139,992 to -137,456) | -108,896 / -108,236 / -105,148 → -108,236 (-108,896 to -105,148) |
| Span | -314,380 / -313,344 / -307,200 → -313,344 (-314,380 to -307,200) | -168,976 / -162,180 / -165,888 → -165,888 (-168,976 to -162,180) | -145,404 / -151,164 / -141,312 → -145,404 (-151,164 to -141,312) |

### Playback CPU · paired changes

| Measure | ab2 − ab1 | ab3 − ab1 | ab2 − ab3 |
| --- | --- | --- | --- |
| Busy | -148.8 / -13.5 / -38.3 → -38.3 (-148.8 to -13.5) | -146.6 / +101.2 / -65.3 → -65.3 (-146.6–101.2) | -2.1 / -114.7 / +27 → -2.1 (-114.7–27) |
| Media | -4.6 / +9.8 / -2.3 → -2.3 (-4.6–9.8) | -3.5 / +1.1 / +4.4 → 1.1 (-3.5–4.4) | -1.2 / +8.7 / -6.7 → -1.2 (-6.7–8.7) |
| Busy / 600 | -141.8 / -12.8 / -27.2 → -27.2 (-141.8 to -12.8) | -139.9 / +98.3 / -62.7 → -62.7 (-139.9–98.3) | -1.9 / -111.1 / +35.5 → -1.9 (-111.1–35.5) |
| Media / 600 | -4.3 / +9.4 / -0.8 → -0.8 (-4.3–9.4) | -3.2 / +1.2 / +4.3 → 1.2 (-3.2–4.3) | -1.1 / +8.2 / -5.1 → -1.1 (-5.1–8.2) |

## Process comparisons

Each alias groups the same name and executable as in Task 31, with N aliases for new pairs. Concurrent instances are summed per sweep. Inclusion requires at least two sweeps per scene on every boot of both groups. Changes compare medians across boots. Positive heap deltas identify larger named heaps. Rows show up to 20 increases and 20 decreases separately, sorted by absolute Pss change within each direction. Process churn and independent medians prevent summing these rows to reconstruct the system delta.

### ab2 − ab1 · idle

103 matched groups. The main heap grew in 71. Largest increases in KiB include G003 (+5,804), G107 (+1,700), G093 (+1,012), G032 (+788), G072 (+592).

| Alias | ab2 Pss | ab1 Pss | Δ Pss | Δ heap | Δ anon | Δ asm | Δ pairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G097 | 3,710 | 3,134 | +576 | +12 | +40 | 0 | -3 |
| G022 | 2,206 | 1,957 | +249 | +424 | -204 | 0 | -3 |
| G025 | 3,953 | 3,805 | +148 | +300 | -120 | 0 | -5 |
| G107 | 45,795 | 45,672 | +123 | +1,700 | -428 | 0 | -3 |
| G101 | 4,162 | 4,052 | +110 | +128 | 0 | 0 | -2 |
| G026 | 2,438 | 2,339 | +99 | +148 | -40 | 0 | -3 |
| G041 | 11,822 | 11,739 | +83 | +232 | -116 | 0 | -3 |
| G009 | 1,768 | 1,696 | +72 | +68 | -36 | 0 | -5 |
| G020 | 8,218 | 8,154 | +64 | +112 | -40 | 0 | -3 |
| G051 | 2,448 | 2,398 | +50 | +64 | 0 | 0 | -2 |
| G071 | 1,168 | 1,136 | +32 | +220 | -188 | 0 | -1 |
| G064 | 2,786 | 2,756 | +30 | +72 | -28 | 0 | -5 |
| G005 | 4,116 | 4,089 | +27 | +52 | -24 | 0 | -4 |
| G021 | 666 | 641 | +25 | +56 | -8 | 0 | -2 |
| G024 | 1,552 | 1,528 | +24 | +36 | 0 | 0 | -2 |
| G067 | 1,042 | 1,025 | +17 | +48 | -8 | 0 | -5 |
| G001 | 799 | 783 | +16 | +24 | 0 | 0 | -2 |
| G016 | 5,156 | 5,140 | +16 | +28 | -12 | 0 | -4 |
| G043 | 1,954 | 1,942 | +12 | +44 | -32 | 0 | -2 |
| G045 | 324 | 312 | +12 | +20 | -8 | 0 | -4 |
| G003 | 40,489 | 45,721 | -5,232 | +5,804 | -4,476 | 0 | -7 |
| G040 | 14,115 | 17,233 | -3,118 | +584 | -1,916 | 0 | -5 |
| G034 | 22,393 | 24,180 | -1,787 | +8 | -507 | -1,804 | -9 |
| G093 | 14,765 | 15,875 | -1,110 | +1,012 | -860 | 0 | -4 |
| G015 | 5,991 | 7,039 | -1,048 | +108 | -184 | 0 | -4 |
| G069 | 1,974 | 2,857 | -883 | +88 | -280 | 0 | -3 |
| G032 | 3,379 | 3,999 | -620 | +788 | -1,408 | 0 | -1 |
| G060 | 2,445 | 2,655 | -210 | 0 | 0 | 0 | -3 |
| G072 | 4,274 | 4,433 | -159 | +592 | -60 | 0 | -2 |
| G057 | 1,368 | 1,518 | -150 | +300 | -452 | 0 | -5 |
| G079 | 3,814 | 3,962 | -148 | +64 | -52 | 0 | -4 |
| G091 | 8,261 | 8,408 | -147 | +204 | -132 | 0 | 0 |
| G056 | 2,516 | 2,646 | -130 | +140 | -136 | 0 | -3 |
| G013 | 8,426 | 8,539 | -113 | +300 | -140 | 0 | 0 |
| G068 | 1,892 | 1,985 | -93 | +220 | -196 | 0 | -4 |
| G010 | 5,167 | 5,245 | -78 | +156 | -100 | 0 | -4 |
| G030 | 4,284 | 4,344 | -60 | +60 | -44 | 0 | -3 |
| G062 | 1,248 | 1,304 | -56 | -36 | 0 | 0 | -2 |
| G066 | 1,682 | 1,738 | -56 | +36 | -76 | 0 | -4 |
| G078 | 3,123 | 3,167 | -44 | +76 | -112 | 0 | -4 |

### ab2 − ab1 · playback

103 matched groups. The main heap grew in 74. Largest increases in KiB include G052 (+20,768), G003 (+5,760), G107 (+1,700), G093 (+1,408), G040 (+1,232).

| Alias | ab2 Pss | ab1 Pss | Δ Pss | Δ heap | Δ anon | Δ asm | Δ pairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G100 | 25,229 | 22,657 | +2,572 | +272 | -124 | 0 | -3 |
| G097 | 3,704 | 3,132 | +572 | +12 | +40 | 0 | -3 |
| G022 | 2,770 | 2,502 | +268 | +560 | -292 | 0 | -3 |
| G035 | 4,015 | 3,837 | +178 | +200 | -8 | 0 | -3 |
| G107 | 45,573 | 45,451 | +122 | +1,700 | -428 | 0 | -3 |
| G101 | 3,936 | 3,827 | +109 | +128 | 0 | 0 | -2 |
| G026 | 2,436 | 2,336 | +100 | +148 | -40 | 0 | -3 |
| G020 | 8,211 | 8,147 | +64 | +112 | -40 | 0 | -3 |
| G027 | 5,354 | 5,300 | +54 | +100 | -48 | 0 | -5 |
| G051 | 2,444 | 2,393 | +51 | +64 | 0 | 0 | -2 |
| G071 | 1,164 | 1,128 | +36 | +224 | -188 | 0 | -1 |
| G005 | 4,093 | 4,067 | +26 | +52 | -24 | 0 | -4 |
| G024 | 1,549 | 1,525 | +24 | +36 | 0 | 0 | -2 |
| G001 | 796 | 780 | +16 | +24 | 0 | 0 | -2 |
| G064 | 2,810 | 2,794 | +16 | +80 | -56 | 0 | -5 |
| G006 | 3,522 | 3,508 | +14 | +92 | -60 | 0 | -5 |
| G021 | 726 | 714 | +12 | +48 | -12 | 0 | -2 |
| G043 | 1,965 | 1,953 | +12 | +44 | -32 | 0 | -2 |
| G016 | 5,431 | 5,422 | +9 | +60 | -24 | 0 | -4 |
| G075 | 7,059 | 7,050 | +9 | +56 | -44 | 0 | -3 |
| G003 | 38,769 | 41,336 | -2,567 | +5,760 | -4,488 | 0 | -7 |
| G040 | 15,143 | 17,660 | -2,517 | +1,232 | -1,944 | 0 | -5 |
| G034 | 22,256 | 24,043 | -1,787 | +8 | -507 | -1,804 | -9 |
| G069 | 1,953 | 2,902 | -949 | +88 | -344 | 0 | -3 |
| G093 | 15,303 | 16,184 | -881 | +1,408 | -1,088 | 0 | -4 |
| G015 | 7,207 | 7,979 | -772 | +116 | -172 | 0 | -4 |
| G032 | 3,391 | 4,003 | -612 | +796 | -1,408 | 0 | -1 |
| G060 | 2,428 | 2,639 | -211 | 0 | 0 | 0 | -3 |
| G091 | 8,292 | 8,489 | -197 | +260 | -156 | 0 | 0 |
| G072 | 4,275 | 4,436 | -161 | +596 | -64 | 0 | -2 |
| G057 | 1,367 | 1,518 | -151 | +300 | -452 | 0 | -5 |
| G079 | 3,818 | 3,966 | -148 | +64 | -52 | 0 | -4 |
| G056 | 2,734 | 2,858 | -124 | +140 | -136 | 0 | -3 |
| G013 | 8,477 | 8,575 | -98 | +296 | -140 | 0 | 0 |
| G068 | 1,913 | 2,008 | -95 | +216 | -196 | 0 | -4 |
| G010 | 5,223 | 5,292 | -69 | +168 | -104 | 0 | -4 |
| G030 | 4,303 | 4,368 | -65 | +76 | -52 | 0 | -3 |
| G046 | 9,283 | 9,347 | -64 | -16 | -52 | 0 | -2 |
| G066 | 1,679 | 1,735 | -56 | +36 | -76 | 0 | -4 |
| G062 | 1,245 | 1,300 | -55 | -36 | 0 | 0 | -2 |

### ab3 − ab1 · idle

103 matched groups. The main heap grew in 45. Largest increases in KiB include G003 (+488), G072 (+432), G057 (+124), G093 (+60), G040 (+52).

| Alias | ab3 Pss | ab1 Pss | Δ Pss | Δ heap | Δ anon | Δ asm | Δ pairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G041 | 12,014 | 11,739 | +275 | +4 | +92 | 0 | -1 |
| G079 | 4,178 | 3,962 | +216 | 0 | +44 | 0 | -3 |
| G093 | 16,058 | 15,875 | +183 | +60 | -440 | 0 | -4 |
| G025 | 3,894 | 3,805 | +89 | +36 | +24 | 0 | -3 |
| G009 | 1,782 | 1,696 | +86 | +40 | +4 | 0 | -4 |
| G101 | 4,137 | 4,052 | +85 | +8 | +72 | 0 | -2 |
| G069 | 2,906 | 2,857 | +49 | -4 | -208 | 0 | -2 |
| G064 | 2,788 | 2,756 | +32 | +24 | -32 | 0 | -4 |
| G016 | 5,168 | 5,140 | +28 | +12 | -4 | 0 | -3 |
| G026 | 2,359 | 2,339 | +20 | -8 | -40 | 0 | -2 |
| G072 | 4,451 | 4,433 | +18 | +432 | +24 | 0 | -1 |
| G005 | 4,106 | 4,089 | +17 | +4 | -28 | 0 | -4 |
| G105 | 1,342 | 1,326 | +16 | +12 | -4 | 0 | -1 |
| G088 | 2,845 | 2,830 | +15 | +44 | -48 | 0 | -4 |
| G006 | 3,375 | 3,362 | +13 | +16 | -24 | 0 | -5 |
| G060 | 2,667 | 2,655 | +12 | 0 | +20 | 0 | -1 |
| G020 | 8,165 | 8,154 | +11 | -4 | +20 | 0 | -2 |
| G055 | 2,145 | 2,134 | +11 | +4 | 0 | 0 | -3 |
| G019 | 884 | 874 | +10 | +4 | 0 | 0 | -1 |
| G097 | 3,144 | 3,134 | +10 | +8 | -4 | 0 | -2 |
| G040 | 15,682 | 17,233 | -1,551 | +52 | -744 | 0 | -3 |
| G015 | 5,694 | 7,039 | -1,345 | +24 | -172 | 0 | -3 |
| G034 | 23,188 | 24,180 | -992 | +12 | +384 | -1,964 | -4 |
| G056 | 2,576 | 2,646 | -70 | +20 | -136 | 0 | -3 |
| G078 | 3,108 | 3,167 | -59 | +20 | -80 | 0 | -2 |
| G013 | 8,482 | 8,539 | -57 | +24 | +40 | 0 | +1 |
| G107 | 45,615 | 45,672 | -57 | -164 | -68 | 0 | -2 |
| G010 | 5,192 | 5,245 | -53 | 0 | -8 | 0 | -3 |
| G062 | 1,252 | 1,304 | -52 | -32 | 0 | 0 | 0 |
| G083 | 4,064 | 4,115 | -51 | -20 | -88 | 0 | -3 |
| G029 | 1,959 | 2,000 | -41 | +36 | -24 | 0 | -3 |
| G036 | 17,666 | 17,701 | -35 | -84 | -56 | 0 | -4 |
| G091 | 8,374 | 8,408 | -34 | +48 | -124 | 0 | 0 |
| G085 | 4,058 | 4,090 | -32 | -32 | 0 | 0 | 0 |
| G066 | 1,709 | 1,738 | -29 | 0 | -16 | 0 | -2 |
| G092 | 3,744 | 3,770 | -26 | +8 | -40 | 0 | -3 |
| G002 | 4,150 | 4,171 | -21 | +4 | -28 | 0 | -2 |
| G103 | 3,812 | 3,833 | -21 | 0 | -40 | 0 | -1 |
| G003 | 45,701 | 45,721 | -20 | +488 | -1,924 | 0 | -4 |
| G086 | 779 | 799 | -20 | -20 | 0 | 0 | 0 |

### ab3 − ab1 · playback

103 matched groups. The main heap grew in 50. Largest increases in KiB include G003 (+484), G072 (+432), G035 (+176), G057 (+124), G093 (+80).

| Alias | ab3 Pss | ab1 Pss | Δ Pss | Δ heap | Δ anon | Δ asm | Δ pairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G041 | 12,058 | 11,834 | +224 | +16 | +84 | 0 | -1 |
| G079 | 4,182 | 3,966 | +216 | 0 | +44 | 0 | -3 |
| G035 | 3,992 | 3,837 | +155 | +176 | -8 | 0 | -1 |
| G093 | 16,299 | 16,184 | +115 | +80 | -608 | 0 | -4 |
| G101 | 3,911 | 3,827 | +84 | +8 | +72 | 0 | -2 |
| G036 | 11,243 | 11,209 | +34 | -4 | -16 | 0 | -4 |
| G064 | 2,827 | 2,794 | +33 | +20 | -32 | 0 | -4 |
| G105 | 1,461 | 1,438 | +23 | +16 | +12 | 0 | -1 |
| G026 | 2,355 | 2,336 | +19 | -8 | -40 | 0 | -2 |
| G005 | 4,082 | 4,067 | +15 | +4 | -28 | 0 | -4 |
| G009 | 1,786 | 1,772 | +14 | +40 | -28 | 0 | -4 |
| G075 | 7,063 | 7,050 | +13 | +24 | -28 | 0 | -2 |
| G016 | 5,434 | 5,422 | +12 | +16 | 0 | 0 | -3 |
| G020 | 8,159 | 8,147 | +12 | -4 | +20 | 0 | -2 |
| G060 | 2,651 | 2,639 | +12 | 0 | +20 | 0 | -1 |
| G022 | 2,512 | 2,502 | +10 | +24 | -8 | 0 | -2 |
| G019 | 882 | 873 | +9 | +4 | 0 | 0 | -1 |
| G072 | 4,445 | 4,436 | +9 | +432 | +20 | 0 | -1 |
| G006 | 3,516 | 3,508 | +8 | +44 | -40 | 0 | -5 |
| G051 | 2,401 | 2,393 | +8 | +4 | 0 | 0 | -1 |
| G040 | 16,537 | 17,660 | -1,123 | +68 | -836 | 0 | -3 |
| G015 | 6,953 | 7,979 | -1,026 | 0 | -120 | 0 | -3 |
| G034 | 23,051 | 24,043 | -992 | +12 | +384 | -1,964 | -4 |
| G069 | 2,741 | 2,902 | -161 | 0 | -272 | 0 | -2 |
| G052 | 35,475 | 35,587 | -112 | +24 | -1,172 | 0 | -5 |
| G091 | 8,381 | 8,489 | -108 | +32 | -148 | 0 | 0 |
| G056 | 2,790 | 2,858 | -68 | +20 | -136 | 0 | -3 |
| G013 | 8,518 | 8,575 | -57 | +4 | +40 | 0 | +1 |
| G107 | 45,394 | 45,451 | -57 | -164 | -68 | 0 | -2 |
| G062 | 1,249 | 1,300 | -51 | -32 | 0 | 0 | 0 |
| G083 | 4,092 | 4,143 | -51 | -20 | -88 | 0 | -3 |
| G100 | 22,614 | 22,657 | -43 | -4 | +104 | 0 | -1 |
| G029 | 2,139 | 2,175 | -36 | +36 | -24 | 0 | -3 |
| G066 | 1,705 | 1,735 | -30 | 0 | -16 | 0 | -2 |
| G078 | 3,375 | 3,405 | -30 | +36 | -64 | 0 | -2 |
| G027 | 5,275 | 5,300 | -25 | -4 | -20 | 0 | -3 |
| G092 | 4,108 | 4,131 | -23 | -8 | -40 | 0 | -3 |
| G037 | 4,076 | 4,098 | -22 | -96 | -152 | 0 | -3 |
| G103 | 3,813 | 3,835 | -22 | 0 | -44 | 0 | -1 |
| G002 | 4,127 | 4,147 | -20 | +4 | -28 | 0 | -2 |

### ab2 − ab3 · idle

103 matched groups. The main heap grew in 69. Largest increases in KiB include G003 (+5,316), G107 (+1,864), G093 (+952), G032 (+788), G040 (+532).

| Alias | ab2 Pss | ab3 Pss | Δ Pss | Δ heap | Δ anon | Δ asm | Δ pairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G097 | 3,710 | 3,144 | +566 | +4 | +44 | 0 | -1 |
| G015 | 5,991 | 5,694 | +297 | +84 | -12 | 0 | -1 |
| G022 | 2,206 | 1,961 | +245 | +416 | -204 | 0 | -1 |
| G107 | 45,795 | 45,615 | +180 | +1,864 | -360 | 0 | -1 |
| G026 | 2,438 | 2,359 | +79 | +156 | 0 | 0 | -1 |
| G025 | 3,953 | 3,894 | +59 | +264 | -144 | 0 | -2 |
| G020 | 8,218 | 8,165 | +53 | +116 | -60 | 0 | -1 |
| G083 | 4,116 | 4,064 | +52 | +196 | -60 | 0 | -1 |
| G036 | 17,710 | 17,666 | +44 | +176 | -16 | 0 | -2 |
| G051 | 2,448 | 2,406 | +42 | +60 | 0 | 0 | -1 |
| G092 | 3,780 | 3,744 | +36 | +92 | -12 | 0 | -2 |
| G071 | 1,168 | 1,133 | +35 | +220 | -180 | 0 | -2 |
| G085 | 4,090 | 4,058 | +32 | +32 | 0 | 0 | 0 |
| G021 | 666 | 638 | +28 | +60 | -12 | 0 | 0 |
| G067 | 1,042 | 1,017 | +25 | +56 | -4 | 0 | -2 |
| G101 | 4,162 | 4,137 | +25 | +120 | -72 | 0 | 0 |
| G024 | 1,552 | 1,528 | +24 | +36 | 0 | 0 | -1 |
| G063 | 2,100 | 2,077 | +23 | +48 | -4 | 0 | -1 |
| G059 | 2,957 | 2,936 | +21 | +128 | -32 | 0 | -2 |
| G075 | 6,868 | 6,848 | +20 | +44 | -12 | 0 | -1 |
| G003 | 40,489 | 45,701 | -5,212 | +5,316 | -2,552 | 0 | -3 |
| G040 | 14,115 | 15,682 | -1,567 | +532 | -1,172 | 0 | -2 |
| G093 | 14,765 | 16,058 | -1,293 | +952 | -420 | 0 | 0 |
| G069 | 1,974 | 2,906 | -932 | +92 | -72 | 0 | -1 |
| G034 | 22,393 | 23,188 | -795 | -4 | -891 | +160 | -5 |
| G032 | 3,379 | 3,999 | -620 | +788 | -1,408 | 0 | -1 |
| G079 | 3,814 | 4,178 | -364 | +64 | -96 | 0 | -1 |
| G060 | 2,445 | 2,667 | -222 | 0 | -20 | 0 | -2 |
| G041 | 11,822 | 12,014 | -192 | +228 | -208 | 0 | -2 |
| G072 | 4,274 | 4,451 | -177 | +160 | -84 | 0 | -1 |
| G057 | 1,368 | 1,504 | -136 | +176 | -312 | 0 | -3 |
| G091 | 8,261 | 8,374 | -113 | +156 | -8 | 0 | 0 |
| G068 | 1,892 | 1,981 | -89 | +220 | -184 | 0 | -1 |
| G030 | 4,284 | 4,349 | -65 | +28 | +8 | 0 | -1 |
| G056 | 2,516 | 2,576 | -60 | +120 | 0 | 0 | 0 |
| G013 | 8,426 | 8,482 | -56 | +276 | -180 | 0 | -1 |
| G061 | 2,586 | 2,637 | -51 | +12 | -64 | 0 | -2 |
| G088 | 2,809 | 2,845 | -36 | +28 | -20 | 0 | 0 |
| G018 | 1,553 | 1,581 | -28 | +276 | -104 | 0 | -2 |
| G066 | 1,682 | 1,709 | -27 | +36 | -60 | 0 | -2 |

### ab2 − ab3 · playback

103 matched groups. The main heap grew in 72. Largest increases in KiB include G052 (+20,744), G003 (+5,276), G107 (+1,864), G093 (+1,328), G040 (+1,164).

| Alias | ab2 Pss | ab3 Pss | Δ Pss | Δ heap | Δ anon | Δ asm | Δ pairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G100 | 25,229 | 22,614 | +2,615 | +276 | -228 | 0 | -2 |
| G097 | 3,704 | 3,136 | +568 | +4 | +48 | 0 | -1 |
| G022 | 2,770 | 2,512 | +258 | +536 | -284 | 0 | -1 |
| G015 | 7,207 | 6,953 | +254 | +116 | -52 | 0 | -1 |
| G107 | 45,573 | 45,394 | +179 | +1,864 | -360 | 0 | -1 |
| G052 | 35,587 | 35,475 | +112 | +20,744 | -16,508 | 0 | -14 |
| G026 | 2,436 | 2,355 | +81 | +156 | 0 | 0 | -1 |
| G027 | 5,354 | 5,275 | +79 | +104 | -28 | 0 | -2 |
| G020 | 8,211 | 8,159 | +52 | +116 | -60 | 0 | -1 |
| G083 | 4,144 | 4,092 | +52 | +196 | -60 | 0 | -1 |
| G051 | 2,444 | 2,401 | +43 | +60 | 0 | 0 | -1 |
| G071 | 1,164 | 1,123 | +41 | +224 | -180 | 0 | -2 |
| G101 | 3,936 | 3,911 | +25 | +120 | -72 | 0 | 0 |
| G024 | 1,549 | 1,525 | +24 | +36 | 0 | 0 | -1 |
| G035 | 4,015 | 3,992 | +23 | +24 | 0 | 0 | -2 |
| G063 | 2,066 | 2,043 | +23 | +48 | -4 | 0 | -1 |
| G021 | 726 | 705 | +21 | +60 | -12 | 0 | 0 |
| G059 | 2,955 | 2,934 | +21 | +128 | -32 | 0 | -2 |
| G001 | 796 | 780 | +16 | +28 | 0 | 0 | -1 |
| G043 | 1,965 | 1,952 | +13 | +44 | -32 | 0 | -2 |
| G003 | 38,769 | 41,322 | -2,553 | +5,276 | -2,560 | 0 | -3 |
| G040 | 15,143 | 16,537 | -1,394 | +1,164 | -1,108 | 0 | -2 |
| G093 | 15,303 | 16,299 | -996 | +1,328 | -480 | 0 | 0 |
| G034 | 22,256 | 23,051 | -795 | -4 | -891 | +160 | -5 |
| G069 | 1,953 | 2,741 | -788 | +88 | -72 | 0 | -1 |
| G032 | 3,391 | 3,999 | -608 | +800 | -1,408 | 0 | -1 |
| G079 | 3,818 | 4,182 | -364 | +64 | -96 | 0 | -1 |
| G041 | 11,823 | 12,058 | -235 | +188 | -204 | 0 | -2 |
| G060 | 2,428 | 2,651 | -223 | 0 | -20 | 0 | -2 |
| G072 | 4,275 | 4,445 | -170 | +164 | -84 | 0 | -1 |
| G057 | 1,367 | 1,503 | -136 | +176 | -312 | 0 | -3 |
| G068 | 1,913 | 2,004 | -91 | +212 | -184 | 0 | -1 |
| G091 | 8,292 | 8,381 | -89 | +228 | -8 | 0 | 0 |
| G036 | 11,172 | 11,243 | -71 | +204 | -120 | 0 | -2 |
| G030 | 4,303 | 4,366 | -63 | +28 | -4 | 0 | -1 |
| G046 | 9,283 | 9,346 | -63 | -16 | -52 | 0 | -2 |
| G056 | 2,734 | 2,790 | -56 | +120 | 0 | 0 | 0 |
| G061 | 2,589 | 2,641 | -52 | +12 | -64 | 0 | -2 |
| G010 | 5,223 | 5,273 | -50 | +136 | -96 | 0 | -1 |
| G013 | 8,477 | 8,518 | -41 | +292 | -180 | 0 | -1 |

### ab1 − Stock · idle

103 matched groups. The main heap grew in 28. Largest increases in KiB include G075 (+340), G069 (+200), G107 (+190), G086 (+68), G036 (+60).

| Alias | ab1 Pss | Stock Pss | Δ Pss | Δ heap | Δ anon | Δ asm | Δ pairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G069 | 2,857 | 1,989.5 | +867.5 | +200 | -2 | 0 | 0 |
| G034 | 24,180 | 23,418.5 | +761.5 | -8 | -168 | +1,202 | +1 |
| G015 | 7,039 | 6,296.5 | +742.5 | +6 | +112 | 0 | -0.5 |
| G075 | 6,856 | 6,383.5 | +472.5 | +340 | +72 | 0 | -1 |
| G040 | 17,233 | 16,996.5 | +236.5 | +44 | -218 | 0 | 0 |
| G091 | 8,408 | 8,211 | +197 | +10 | +96 | 0 | -1 |
| G079 | 3,962 | 3,768 | +194 | 0 | +50 | 0 | +1 |
| G093 | 15,875 | 15,779.5 | +95.5 | -24 | +184 | 0 | +0.5 |
| G086 | 799 | 731 | +68 | +68 | 0 | 0 | 0 |
| G094 | 1,391 | 1,337 | +54 | +12 | +14 | 0 | 0 |
| G054 | 3,972 | 3,921.5 | +50.5 | +36 | -6 | 0 | -1 |
| G036 | 17,701 | 17,652 | +49 | +60 | +56 | 0 | +1.5 |
| G010 | 5,245 | 5,198 | +47 | +30 | +48 | 0 | +1 |
| G013 | 8,539 | 8,496.5 | +42.5 | -30 | +140 | 0 | 0 |
| G062 | 1,304 | 1,263 | +41 | +22 | 0 | 0 | 0 |
| G006 | 3,362 | 3,330.5 | +31.5 | -4 | +6 | 0 | +1.5 |
| G033 | 1,708 | 1,686.5 | +21.5 | -4 | -6 | 0 | +1 |
| G059 | 2,949 | 2,930 | +19 | +2 | -10 | 0 | 0 |
| G064 | 2,756 | 2,743 | +13 | +8 | +4 | 0 | -0.5 |
| G083 | 4,115 | 4,103.5 | +11.5 | +4 | +30 | 0 | 0 |
| G078 | 3,167 | 3,370 | -203 | -62 | +30 | 0 | 0 |
| G041 | 11,739 | 11,918.5 | -179.5 | -2 | -46 | 0 | +1 |
| G009 | 1,696 | 1,792.5 | -96.5 | -30 | -32 | 0 | 0 |
| G089 | 611 | 635 | -24 | 0 | -12 | 0 | 0 |
| G107 | 45,672 | 45,693.5 | -21.5 | +190 | -306 | 0 | 0 |
| G003 | 45,721 | 45,739.5 | -18.5 | +18 | +54 | 0 | +1 |
| G072 | 4,433 | 4,450 | -17 | +60 | 0 | 0 | 0 |
| G088 | 2,830 | 2,846 | -16 | -14 | -2 | 0 | +1 |
| G019 | 874 | 889 | -15 | 0 | -8 | 0 | 0 |
| G105 | 1,326 | 1,339 | -13 | -12 | 0 | 0 | 0 |
| G058 | 169 | 180 | -11 | -4 | 0 | 0 | 0 |
| G030 | 4,344 | 4,354 | -10 | -4 | +38 | 0 | 0 |
| G022 | 1,957 | 1,966.5 | -9.5 | +6 | +4 | 0 | +1 |
| G025 | 3,805 | 3,813 | -8 | -22 | +4 | 0 | +0.5 |
| G097 | 3,134 | 3,142 | -8 | -6 | 0 | 0 | 0 |
| G101 | 4,052 | 4,059 | -7 | -8 | -4 | 0 | +0.5 |
| G016 | 5,140 | 5,146 | -6 | -4 | 0 | 0 | 0 |
| G023 | 3,982 | 3,988 | -6 | 0 | -6 | 0 | 0 |
| G032 | 3,999 | 4,005 | -6 | -4 | 0 | 0 | 0 |
| G053 | 1,203 | 1,209 | -6 | 0 | -4 | 0 | +1 |

### ab1 − Stock · playback

103 matched groups. The main heap grew in 30. Largest increases in KiB include G069 (+198), G107 (+190), G075 (+118), G086 (+68), G072 (+60).

| Alias | ab1 Pss | Stock Pss | Δ Pss | Δ heap | Δ anon | Δ asm | Δ pairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G069 | 2,902 | 1,972.5 | +929.5 | +198 | +62 | 0 | 0 |
| G034 | 24,043 | 23,282.5 | +760.5 | -8 | -168 | +1,202 | +1 |
| G015 | 7,979 | 7,466 | +513 | +6 | +70 | 0 | -0.5 |
| G091 | 8,489 | 8,264 | +225 | 0 | +100 | 0 | -1 |
| G079 | 3,966 | 3,772 | +194 | 0 | +50 | 0 | +1 |
| G075 | 7,050 | 6,878 | +172 | +118 | +28 | 0 | -1 |
| G052 | 35,587 | 35,495 | +92 | -8 | +796 | 0 | +1 |
| G086 | 799 | 731 | +68 | +68 | 0 | 0 | 0 |
| G062 | 1,300 | 1,260 | +40 | +22 | 0 | 0 | 0 |
| G046 | 9,347 | 9,308.5 | +38.5 | +38 | 0 | 0 | 0 |
| G100 | 22,657 | 22,622 | +35 | +10 | -6 | 0 | 0 |
| G040 | 17,660 | 17,629.5 | +30.5 | -14 | -162 | 0 | 0 |
| G033 | 1,862 | 1,838 | +24 | +4 | -4 | 0 | +1 |
| G013 | 8,575 | 8,552.5 | +22.5 | -28 | +138 | 0 | 0 |
| G093 | 16,184 | 16,162.5 | +21.5 | -24 | +280 | 0 | +0.5 |
| G055 | 2,407 | 2,387 | +20 | +14 | 0 | 0 | 0 |
| G059 | 2,947 | 2,927 | +20 | +2 | -10 | 0 | 0 |
| G085 | 4,230 | 4,214 | +16 | +16 | 0 | 0 | 0 |
| G036 | 11,209 | 11,194 | +15 | +2 | +22 | 0 | +1.5 |
| G054 | 4,153 | 4,140 | +13 | 0 | -6 | 0 | -1 |
| G078 | 3,405 | 3,607.5 | -202.5 | -48 | +12 | 0 | 0 |
| G041 | 11,834 | 11,954 | -120 | +12 | -46 | 0 | +1 |
| G009 | 1,772 | 1,802 | -30 | -30 | -6 | 0 | 0 |
| G089 | 610 | 634 | -24 | 0 | -12 | 0 | 0 |
| G022 | 2,502 | 2,525 | -23 | -4 | -2 | 0 | +1 |
| G029 | 2,175 | 2,195 | -20 | -8 | +4 | 0 | +1 |
| G107 | 45,451 | 45,471 | -20 | +190 | -306 | 0 | 0 |
| G035 | 3,837 | 3,855 | -18 | -16 | -12 | 0 | -0.5 |
| G072 | 4,436 | 4,452.5 | -16.5 | +60 | +4 | 0 | 0 |
| G010 | 5,292 | 5,306 | -14 | -20 | +50 | 0 | +1 |
| G019 | 873 | 887 | -14 | 0 | -8 | 0 | 0 |
| G016 | 5,422 | 5,435 | -13 | -8 | -2 | 0 | 0 |
| G105 | 1,438 | 1,450.5 | -12.5 | -10 | -10 | 0 | 0 |
| G058 | 169 | 180 | -11 | -4 | 0 | 0 | 0 |
| G092 | 4,131 | 4,138 | -7 | +6 | -6 | 0 | 0 |
| G053 | 1,209 | 1,215 | -6 | 0 | -4 | 0 | +1 |
| G006 | 3,508 | 3,512 | -4 | -10 | +26 | 0 | +1.5 |
| G032 | 4,003 | 4,007 | -4 | 0 | 0 | 0 | 0 |
| G070 | 809 | 813 | -4 | 0 | -2 | 0 | 0 |
| G097 | 3,132 | 3,136 | -4 | -6 | 0 | 0 | 0 |
