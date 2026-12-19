# TV-D arena limits · first round

**One boot per build. Boot-to-boot variation of 3–7 MiB prevents a conclusion about system Pss.** Virtual address reservations and candidate subheap counts are preliminary indicators. Three sweeps of the same boot are repeated observations. This interim record predates the remaining rounds and restoration checks.

## Stock four-thread benchmark

TV-D ran the stock performance runtime as root with AT_SECURE = 0 in all 18 trials. Each trial began with sync and a cache drop of 3. The smallest pre-run MemAvailable was 1,125,172 KiB against a 614,400 KiB floor. Kernel checks detected no OOM or LMK kill during the trials. The executable and XML files were removed before installation.

The ARMv7 build used GCC 14.2 at -O2 and the repository v1.1 source at 8224138. Source SHA-256 was `5ff833f9c451c1fd1213d1c77c24b9e2ee39aadf92d029f960c4cff1ae6e2466` and executable SHA-256 was `ac5a703690244a04905a9de9ebbb3454c66cc68efa6bd4fb821d931775f34c56`. Exact source identity with July is unverified. The recorded Batch 2.5 Part A command matches four threads, seed 20260708, 5 s warm-up, 30 s measurement and 10 s idle. Auto unsets GLIBC_TUNABLES. Numeric settings select glibc.malloc.arena_max. Run order uses M for mixed and T for thread-churn.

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

## Design and identity controls

A, B and C denote ab1 (rebuilt automatic control), ab2 (cap one) and ab3 (cap four). The round prefix identifies an independent boot. Planned order is ABC, CAB, BCA. Adjacent equal builds get distinct boots without an RPM transaction. Every boot repeats the same idle and playback schedule. There is no interaction estimate for a particular boot order.

The delivery passed 42 checksum entries and identified all three releases. Only the two installed subpackages change. A retained root shell with a stock rescue runtime covers each switch. A new UID 5001 shell lists the root immediately after each transaction and again after staging. The versioned target receives the build's performance payload and the active entry retains the original relative symlink text. Target SHA-256 and ELF build ID must match the delivery record. Ownership, modes, labels and a fresh process mapping are checked. After reboot PID 1 and two resident services must map the target device and inode. This controls the [variant mismatch](../task31/README.md) in earlier trials. A build ID identifies a payload. The effective per-process arena limit is inferred from observations, not authenticated by the ID.

The Task 31 collector records three idle sweeps around uptime 480, 530 and 580 seconds and three more at +60, +300 and +600 seconds from hardware decoder STREAMON. Each memory sweep requires sync followed by writing 3 to drop_caches. Playback uses the same 1080p clip and ordinary launch identity. The media PID must match the MFC event and reach sink EOS at 630.3 ± 2 seconds. Memory sampling uses root. A PID contributes only when its start time is stable and the mapping read completes. Sweeps are sequential, not simultaneous snapshots.

## System memory

Each row uses three sweeps of one boot in one scene. Figures are medians, in KiB except counts. Pss includes all stable address spaces seen during the sweep. Excl subtracts assembly file Pss. H+A sums the named heap and anonymous Pss within each sweep before taking the median. Independently rounded or aggregated columns need not add up.

The [Task 31](../task31/README.md) heuristic counts an anonymous private writable VMA aligned to 1 MiB followed immediately by an anonymous no-access reservation in the same 1 MiB block. RSS, pair Pss and private dirty (PD) cover both VMAs. VA counts just the inaccessible suffix. Span includes both parts. VA is per-process address space summed across processes, not physical RAM. A pair is a candidate secondary heap. One arena can own multiple heaps, other allocators can produce a similar shape and a fully committed heap can escape detection.

### Idle

| Boot | Build | Pss | Excl | Asm | H+A | Heap | Anon | Pairs | RSS | Pair Pss | PD | VA | Span |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| r1a | ab1 | 400,233 | 391,401 | 8,832 | 61,468 | 33,172 | 28,144 | 290 | 8,676 | 8,608 | 7,828 | 247,048 | 295,948 |
| r1b | ab2 | 391,262 | 387,070 | 4,192 | 68,109 | 52,776 | 15,326 | 0 | 0 | 0 | 0 | 0 | 0 |
| r1c | ab3 | 401,530 | 395,022 | 6,508 | 62,300 | 35,612 | 26,688 | 126 | 5,880 | 5,788 | 5,328 | 104,760 | 129,024 |

| Difference | Pss | Excl | Asm | H+A | Heap | Anon | Pairs | RSS | Pair Pss | PD | VA | Span |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ab2 − ab1 | -8,971 | -4,331 | -4,640 | +6,641 | +19,604 | -12,818 | -290 | -8,676 | -8,608 | -7,828 | -247,048 | -295,948 |
| ab3 − ab1 | +1,297 | +3,621 | -2,324 | +832 | +2,440 | -1,456 | -164 | -2,796 | -2,820 | -2,500 | -142,288 | -166,924 |
| ab2 − ab3 | -10,268 | -7,952 | -2,316 | +5,809 | +17,164 | -11,362 | -126 | -5,880 | -5,788 | -5,328 | -104,760 | -129,024 |

### Playback

| Boot | Build | Pss | Excl | Asm | H+A | Heap | Anon | Pairs | RSS | Pair Pss | PD | VA | Span |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| r1a | ab1 | 455,852 | 447,020 | 8,832 | 102,208 | 51,588 | 50,564 | 308 | 24,480 | 24,412 | 23,460 | 248,888 | 314,380 |
| r1b | ab2 | 449,392 | 445,200 | 4,192 | 111,117 | 91,508 | 19,649 | 0 | 0 | 0 | 0 | 0 | 0 |
| r1c | ab3 | 455,703 | 449,195 | 6,508 | 101,900 | 53,380 | 48,576 | 142 | 16,388 | 16,304 | 15,780 | 108,896 | 145,404 |

| Difference | Pss | Excl | Asm | H+A | Heap | Anon | Pairs | RSS | Pair Pss | PD | VA | Span |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ab2 − ab1 | -6,460 | -1,820 | -4,640 | +8,909 | +39,920 | -30,915 | -308 | -24,480 | -24,412 | -23,460 | -248,888 | -314,380 |
| ab3 − ab1 | -149 | +2,175 | -2,324 | -308 | +1,792 | -1,988 | -166 | -8,092 | -8,108 | -7,680 | -139,992 | -168,976 |
| ab2 − ab3 | -6,311 | -3,995 | -2,316 | +9,217 | +38,128 | -28,927 | -142 | -16,388 | -16,304 | -15,780 | -108,896 | -145,404 |

## Playback CPU

The common window starts at the first observation after MFC STREAMON and ends at the last comparable sample before EOS. A PID and start-time check pairs media counters. Busy is summed core time from /proc/stat excluding idle and I/O wait. Media is process user plus system time. The conversion uses 250 ticks/s. From, to and EOS are seconds relative to STREAMON. The last two columns scale observed CPU seconds to 600 wall seconds. The window includes sampling work. These counters cannot measure lock waits or frame deadlines.

| Boot | From | To | EOS | Busy | Media | Busy / 600 | Media / 600 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| r1a | 4.2 | 629.1 | 630.3 | 670.1 | 91.9 | 643.4 | 88.3 |
| r1b | 5.5 | 629.1 | 630.3 | 521.3 | 87.3 | 501.6 | 84 |
| r1c | 5.4 | 629.1 | 630.3 | 523.4 | 88.5 | 503.5 | 85.1 |

| Median (range) | Busy | Media | Busy / 600 | Media / 600 |
| --- | --- | --- | --- | --- |
| ab1 | 670.1 (670.1–670.1) | 91.9 (91.9–91.9) | 643.4 (643.4–643.4) | 88.3 (88.3–88.3) |
| ab2 | 521.3 (521.3–521.3) | 87.3 (87.3–87.3) | 501.6 (501.6–501.6) | 84 (84–84) |
| ab3 | 523.4 (523.4–523.4) | 88.5 (88.5–88.5) | 503.5 (503.5–503.5) | 85.1 (85.1–85.1) |

| Difference | Busy | Media | Busy / 600 | Media / 600 |
| --- | --- | --- | --- | --- |
| ab2 − ab1 | -148.8 | -4.6 | -141.8 | -4.3 |
| ab3 − ab1 | -146.6 | -3.5 | -139.9 | -3.2 |
| ab2 − ab3 | -2.1 | -1.2 | -1.9 | -1.1 |

## Boot checks and five-process screen

At boot and after playback the two resident checks must be running. The on-demand service joins them during playback. Failure sets are lists of stable aliases at boot, during playback and after closure. Dump counts refer to the monitored directories. Times give sweep starts in seconds since boot for idle and since MFC STREAMON for playback. Coverage is the range of stable nonempty process records per sweep.

| Boot | Idle 1 | Idle 2 | Idle 3 | +60 | +300 | +600 | Coverage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| r1a | 481.5 | 530.8 | 581.0 | 60.3 | 300.3 | 600.4 | 105–107 |
| r1b | 481.6 | 530.9 | 580.9 | 60.3 | 300.3 | 600.3 | 106–108 |
| r1c | 481.5 | 530.9 | 580.7 | 60.3 | 300.3 | 600.4 | 105–107 |

| Boot | Running / 3 | Boot | Playing | Closed | Dumps before/after |
| --- | --- | --- | --- | --- | --- |
| r1a | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |
| r1b | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |
| r1c | 2/3/2 | F01 F02 F03 F04 F05 | F01 F02 F03 F04 F05 F06 | F01 F02 F03 F04 F05 F06 F07 | 0/0 |

The screen reports the highest single-PID pair count over six sweeps for each required Task 31 alias and two other leading groups per boot. A dash means absent. Ties use ascending alias. The exception scan covers all recorded PIDs.

| Boot | G003 | G052 | G100 | Other 1 | Other 2 |
| --- | --- | --- | --- | --- | --- |
| r1a | 7 | 20 | 3 | G036 · 6 | G040 · 6 |
| r1b | 0 | 0 | 0 | G001 · 0 | G002 · 0 |
| r1c | 3 | 13 | 2 | G033 · 3 | G034 · 3 |

| Boot | Above nominal threshold | Max pairs | PID observations |
| --- | --- | --- | --- |
| r1c | G052 | 13 | 3 |

G052 had 13 candidate pairs in each ab3 playback sweep. At +300 s these spanned 13,308 KiB with 10,044 KiB resident. These VMAs lack arena IDs. A multi-heap arena could account for the excess over three. The number of distinct secondary arenas remains unverified.

## Preliminary assessment

- **Function and stability risk — low.** This is an existing allocator setting. All three playback runs reached EOS with the same service patterns and no observed new dump.
- **Memory.** Both limits reduced the virtual reservation indicator. The main heap grew. The single-boot Pss contrast includes differences in assembly residency.
- **Performance.** Cap one lowered mixed throughput by 72.4% and raised median p99 from 7,868 to 85,069 ns. Cap four remained close to automatic sizing on mixed. These are stock benchmark settings, separate from the compiled playback runs.
- **Implementation effort.** A default-value change is small. Variant matching, validation across workloads and deployment checks remain necessary.
