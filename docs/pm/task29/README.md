# TV-D stock boot variability and the next RELRO comparison

**Stock boots reproduced the high assembly residency observed with sharing disabled.** P001 assembly Pss varied by 5,123 KiB across four new stock boots and by 6,587 KiB when the earlier stock boot was included. The earlier disabled measurement was 7,522 KiB, just 10 KiB below one new stock observation. The assembly difference alone is insufficient evidence of a candidate effect.

**The system comparison is still open.** The earlier disabled boot exceeded the highest observed stock system Pss by 1,311 KiB at idle and 973 KiB during playback. Without assembly mappings the corresponding excesses were 1,321 and 983 KiB. One disabled boot cannot establish a regression, equivalence or a causal effect. No enabled measurement was taken.

## Design and comparability

B01–B04 are consecutive completed measurements on the original 2.40-1.119 runtime. H01 and H02 are the [Task 27](../task27/README.md#memory-measurements) stock and disabled observations, reclassified by [Task 28](../task28/README.md). H02 is never included in stock statistics. **New** means B01–B04 and **pooled** adds H01 as a sensitivity analysis.

Each measured boot began with a reboot and a distinct verified boot ID. On every connection the controller first checked both registered TV-D identifiers. Package version and the two runtime digests matched the Task 27 stock reference before the trial, on every measured boot and at handoff. No packages, settings or policy were changed.

The ordinary user staged the same verified Task 21 clip in a writable persistent directory and launched and closed playback. Task 27 had used a privileged media location. An exploratory boot ended before sampling because the ordinary user could see the focus PID but could not read its process name. The controller removed the clip, verified cleanup and moved that read to the authorized process-inspection phase. This boot contributes no observations. All four scored boots used the same media path and privilege sequence.

Every sweep followed a successful `sync` and `echo 3 > /proc/sys/vm/drop_caches`. The command log confirms 24 adjacent drop-and-sweep pairs. Idle times are seconds since boot. Playback times are seconds since the media PID's MFC STREAMON. Each playback reached video sink EOS for that same PID within 630.3 ± 2 seconds. The controller sampled all six offsets before ending each run.

| Boot | Scene | Start offsets (s) | Readable smaps | Rollups with Private_Clean | P001 instances |
| --- | --- | --- | --- | --- | --- |
| B01 | Idle | 481.36 / 530.74 / 580.58 | 108 / 108 / 106 | 108 / 108 / 106 | 2 / 2 / 2 |
| B01 | Playback | 60.20 / 300.22 / 600.17 | 107 / 107 / 107 | 107 / 107 / 107 | 2 / 2 / 2 |
| B02 | Idle | 481.51 / 530.57 / 580.58 | 107 / 106 / 105 | 107 / 106 / 105 | 2 / 2 / 2 |
| B02 | Playback | 60.17 / 300.15 / 600.25 | 106 / 106 / 106 | 106 / 106 / 106 | 2 / 2 / 2 |
| B03 | Idle | 481.38 / 530.56 / 580.56 | 108 / 108 / 106 | 108 / 108 / 106 | 2 / 2 / 2 |
| B03 | Playback | 60.22 / 300.22 / 600.17 | 107 / 107 / 107 | 107 / 107 / 107 | 2 / 2 / 2 |
| B04 | Idle | 481.44 / 530.60 / 580.57 | 108 / 107 / 106 | 108 / 107 / 106 | 2 / 2 / 2 |
| B04 | Playback | 60.16 / 300.17 / 600.18 | 107 / 107 / 107 | 107 / 107 / 107 | 2 / 2 / 2 |

The collector visited 7,879 PID entries and matched 7,809 process start times across the reads. The system metric sums the original per-VMA Pss field for 2,564 stable nonempty smaps observations. Each had a rollup with Private_Clean. Empty or unstable records are excluded from memory totals. These are observations across sweeps, not distinct processes. An independent raw sum reproduced every system total.

The extra rollup is read before each PID's smaps. Its aggregate Pss exceeded the VMA sum by 4,938–5,447 KiB depending on the sweep. Integer KiB accounting and time between reads are possible contributors. Their individual effects are unverified. Mixing those two metrics would change the baseline, so only VMA sums enter comparisons with Task 27. Other differences from the earlier collector include the added identity and capability reads and direct Private_Clean measurements.

## Boot-level observations

All memory numbers are KiB. The unit of replication is one boot. Each cell is the median of the three within-scene measurements for that boot. System less assemblies subtracts the assembly subtotal within each sweep before taking the median.

| Scene | Boot | System | Assemblies | Heap | Anonymous | Stack | System less assemblies |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Idle | B01 | 396,236 | 6,060 | 32,400 | 28,404 | 12,832 | 390,176 |
| Idle | B02 | 401,525 | 8,135 | 34,228 | 29,793 | 11,600 | 393,390 |
| Idle | B03 | 395,773 | 3,012 | 34,180 | 29,224 | 12,032 | 392,761 |
| Idle | B04 | 402,998 | 7,532 | 34,472 | 29,153 | 12,716 | 395,466 |
| Idle | H01 | 396,071 | 1,548 | 33,696 | 27,548 | 14,912 | 394,523 |
| Idle | H02 | 404,309 | 7,522 | 35,276 | 29,588 | 13,885 | 396,787 |
| Playback | B01 | 452,730 | 6,060 | 69,916 | 34,708 | 17,424 | 446,670 |
| Playback | B02 | 455,318 | 8,135 | 51,756 | 51,401 | 18,768 | 447,183 |
| Playback | B03 | 450,090 | 3,012 | 51,712 | 52,544 | 17,756 | 447,078 |
| Playback | B04 | 456,865 | 7,532 | 51,988 | 51,401 | 19,292 | 449,333 |
| Playback | H01 | 450,343 | 1,548 | 51,164 | 50,372 | 21,236 | 448,795 |
| Playback | H02 | 457,838 | 7,522 | 52,312 | 50,988 | 21,397 | 450,316 |

### Assembly residency

The Task 28 aliases are retained. Both P001 instances mapped the same executable path. One was the parent of the other. The start field is measured in kernel clock ticks since boot. The mapping set covered the 45 reference assemblies in every sweep. Each instance's total assembly Pss remained constant within a boot across idle and playback. The child alone ranged from 2,278 to 6,822 KiB. For the two instances together, the four new boots span 5.00 MiB, short of the historical 5,974 KiB gap. Including H01 gives a 6.43 MiB span. This wider range relies on one earlier low observation.

| Boot | P001 role | Start ticks | Files mapped | Pss min–max |
| --- | --- | --- | --- | --- |
| B01 | Parent | 1833 | 18 | 712–712 |
| B01 | Child | 2309 | 45 | 5,348–5,348 |
| B02 | Parent | 1887 | 18 | 1,317–1,317 |
| B02 | Child | 2376 | 45 | 6,818–6,818 |
| B03 | Parent | 1972 | 18 | 734–734 |
| B03 | Child | 2385 | 45 | 2,278–2,278 |
| B04 | Parent | 1791 | 18 | 710–710 |
| B04 | Child | 2217 | 45 | 6,822–6,822 |

The following per-file values sum the instances within a sweep and take the median of six sweeps. The private ledger also records Rss, Pss, Shared_Clean and Private_Clean for each PID, file and offset, with explicit presence flags. All covers the full 45-file set.

| Boot | All | M0003 | M0004 | M0005 | M0006 | M0007 | M0008 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B01 | 6,060 | 2,876 | 1,088 | 664 | 364 | 180 | 96 |
| B02 | 8,135 | 3,327 | 1,748 | 1,296 | 364 | 244 | 96 |
| B03 | 3,012 | 2,068 | 4 | 4 | 336 | 0 | 92 |
| B04 | 7,532 | 3,192 | 1,540 | 1,112 | 364 | 232 | 96 |

| Boot | Rss | Pss | Shared_Clean | Private_Clean | Shared_Dirty | Private_Dirty |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| B01 | 7,500 | 6,060 | 2,752 | 4,620 | 128 | 0 |
| B02 | 10,576 | 8,135 | 4,748 | 5,700 | 128 | 0 |
| B03 | 4,376 | 3,012 | 2,600 | 1,648 | 128 | 0 |
| B04 | 8,984 | 7,532 | 2,776 | 6,080 | 128 | 0 |

Total assembly Rss varied entirely in the clean counters. Which startup activity first populated the pages remains unverified. These counters count shared pages once per mapping. Pss is the proportional metric.

### Heap and anonymous mappings

The four new idle heap and anonymous ranges were 2,072 and 1,389 KiB wide. Playback ranges were much wider and moved in opposite directions. B01 is particularly informative. For S01 (P017 in Task 28), playback heap Pss was 20,816 KiB on B01 and 2,244–2,252 KiB on B02–B04. Its anonymous Pss was 2,024 KiB on B01 and 17,360–19,224 KiB on the others. The records do not identify allocation call sites or demonstrate that an allocation migrated between mapping types.

Adding heap and anonymous Pss **within each sweep** before computing the playback median gives 104,560, 103,157, 104,256 and 103,397 KiB on B01–B04. The 1,403 KiB span is far smaller than either individual span. H02 was 103,300 KiB, within that combined range. At idle the combined stock medians ranged from 60,804 to 64,021 KiB and H02 was 64,864 KiB. Report this combined measure alongside the components in the next trial.

| Scene | Pss category | New stock width | Pooled stock width | H02 − H01 |
| --- | --- | --- | --- | --- |
| Idle | System | 7,225 | 7,225 | 8,238 |
| Idle | Heap | 2,072 | 2,072 | 1,580 |
| Idle | Anonymous | 1,389 | 2,245 | 2,040 |
| Idle | Assembly files | 5,123 | 6,587 | 5,974 |
| Idle | Excluding assemblies | 5,290 | 5,290 | 2,264 |
| Playback | System | 6,775 | 6,775 | 7,495 |
| Playback | Heap | 18,204 | 18,752 | 1,148 |
| Playback | Anonymous | 17,836 | 17,836 | 616 |
| Playback | Assembly files | 5,123 | 6,587 | 5,974 |
| Playback | Excluding assemblies | 2,663 | 2,663 | 1,521 |

## Between-boot distributions

Each SD is the sample standard deviation of boot medians with denominator n − 1. A width is maximum minus minimum. Inside includes equality. Above and below report the distance to the nearest observed endpoint. The min–max intervals are descriptive, not confidence intervals. Category medians do not necessarily sum to the system median. The mapping classifier and loader and libc permission splits follow [Task 28](../task28/README.md#method-and-limits).

### Idle

| Pss category | New median | New min–max | New SD | Pooled median | Pooled min–max | Pooled SD | H02 | H02 vs new | H02 vs pooled |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| System | 398,880.5 | 395,773–402,998 | 3,667.1 | 396,236 | 395,773–402,998 | 3,458.4 | 404,309 | Above by 1,311 | Above by 1,311 |
| Loader r-xp | 107.5 | 106–108 | 1.0 | 107 | 106–108 | 0.8 | 107 | Inside | Inside |
| Loader r--p | 852 | 840–856 | 7.7 | 848 | 840–856 | 6.7 | 848 | Inside | Inside |
| Loader rw-p | 328 | 324–328 | 2.0 | 328 | 324–328 | 2.2 | 324 | Inside | Inside |
| Libc r-xp | 958.5 | 958–959 | 0.6 | 958 | 958–959 | 0.5 | 947 | Below by 11 | Below by 11 |
| Libc r--p | 852 | 840–856 | 7.7 | 848 | 840–856 | 6.7 | 848 | Inside | Inside |
| Libc rw-p | 322 | 316–324 | 3.8 | 320 | 316–324 | 4.0 | 316 | Inside | Inside |
| Other glibc DSOs | 2,000 | 1,992–2,048 | 25.8 | 2,004 | 1,992–2,048 | 23.2 | 2,032 | Inside | Inside |
| Other DSOs | 261,897 | 261,530–263,448 | 891.5 | 262,209 | 261,530–263,448 | 806.7 | 262,527 | Inside | Inside |
| Heap | 34,204 | 32,400–34,472 | 955.3 | 34,180 | 32,400–34,472 | 829.1 | 35,276 | Above by 804 | Above by 804 |
| Anonymous | 29,188.5 | 28,404–29,793 | 570.2 | 29,153 | 27,548–29,793 | 867.7 | 29,588 | Inside | Inside |
| Stack | 12,374 | 11,600–12,832 | 582.5 | 12,716 | 11,600–14,912 | 1,274.4 | 13,885 | Above by 1,053 | Inside |
| Assembly files | 6,796 | 3,012–8,135 | 2,287.7 | 6,060 | 1,548–8,135 | 2,867.9 | 7,522 | Inside | Inside |
| Other | 50,188.5 | 49,584–50,311 | 328.2 | 50,209 | 49,584–50,311 | 292.7 | 50,089 | Inside | Inside |
| Excluding assemblies | 393,075.5 | 390,176–395,466 | 2,179.8 | 393,390 | 390,176–395,466 | 2,014.9 | 396,787 | Above by 1,321 | Above by 1,321 |

### Playback

| Pss category | New median | New min–max | New SD | Pooled median | Pooled min–max | Pooled SD | H02 | H02 vs new | H02 vs pooled |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| System | 454,024 | 450,090–456,865 | 2,977.6 | 452,730 | 450,090–456,865 | 2,995.3 | 457,838 | Above by 973 | Above by 973 |
| Loader r-xp | 107 | 106–107 | 0.5 | 107 | 106–107 | 0.4 | 107 | Inside | Inside |
| Loader r--p | 848 | 840–848 | 4.0 | 848 | 840–848 | 3.6 | 848 | Inside | Inside |
| Loader rw-p | 344 | 344–348 | 2.0 | 344 | 344–348 | 1.8 | 344 | Inside | Inside |
| Libc r-xp | 958.5 | 957–960 | 1.3 | 958 | 956–960 | 1.6 | 949 | Below by 8 | Below by 7 |
| Libc r--p | 848 | 840–848 | 4.0 | 848 | 840–848 | 3.6 | 848 | Inside | Inside |
| Libc rw-p | 348 | 344–352 | 3.3 | 348 | 344–352 | 3.3 | 344 | Inside | Inside |
| Other glibc DSOs | 2,075 | 2,065–2,121 | 25.2 | 2,077 | 2,065–2,121 | 22.6 | 2,107 | Inside | Inside |
| Other DSOs | 276,604 | 276,360–278,035 | 775.5 | 276,761 | 276,360–278,035 | 708.9 | 277,127 | Inside | Inside |
| Heap | 51,872 | 51,712–69,916 | 9,049.5 | 51,756 | 51,164–69,916 | 8,172.2 | 52,312 | Inside | Inside |
| Anonymous | 51,401 | 34,708–52,544 | 8,554.0 | 51,401 | 34,708–52,544 | 7,517.5 | 50,988 | Inside | Inside |
| Stack | 18,262 | 17,424–19,292 | 869.1 | 18,768 | 17,424–21,236 | 1,509.6 | 21,397 | Above by 2,105 | Above by 161 |
| Assembly files | 6,796 | 3,012–8,135 | 2,287.7 | 6,060 | 1,548–8,135 | 2,867.9 | 7,522 | Inside | Inside |
| Other | 43,004 | 42,564–43,112 | 244.0 | 43,026 | 42,564–43,112 | 223.3 | 42,941 | Inside | Inside |
| Excluding assemblies | 447,130.5 | 446,670–449,333 | 1,198.6 | 447,183 | 446,670–449,333 | 1,174.6 | 450,316 | Above by 983 | Above by 983 |

## Services and crash observations

| Boot | Observation | S01 / S02 / S03 substate | Failed set |
| --- | --- | --- | --- |
| B01 | boot | dead / running / running | F01, F02, F03, F04, F05 |
| B01 | playing | running / running / running | F01, F02, F03, F06, F04, F05 |
| B01 | postplay | failed / running / running | F01, F02, F07, F03, F06, F04, F05 |
| B02 | boot | dead / running / running | F01, F02, F03, F04, F05 |
| B02 | playing | running / running / running | F01, F02, F03, F06, F04, F05 |
| B02 | postplay | failed / running / running | F01, F02, F07, F03, F06, F04, F05 |
| B03 | boot | dead / running / running | F01, F02, F03, F04, F05 |
| B03 | playing | running / running / running | F01, F02, F03, F06, F04, F05 |
| B03 | postplay | failed / running / running | F01, F02, F07, F03, F06, F04, F05 |
| B04 | boot | dead / running / running | F01, F02, F03, F04, F05 |
| B04 | playing | running / running / running | F01, F02, F03, F06, F04, F05 |
| B04 | postplay | failed / running / running | F01, F02, F07, F03, F06, F04, F05 |

F07 is the demand-started S01. It ran during every playback and reported the previously observed post-stop failure after each ordinary close. F06 was present by playback on all four boots. S02 and S03 were running at every checkpoint. Each full failed-unit set is recorded privately.

| Boot | MFC to video EOS (s) | Visible directories | Observed dump files |
| --- | --- | --- | --- |
| B01 | 630.318 | 4 / 4 / 4 / 4 | 0 / 0 / 0 / 0 |
| B02 | 630.483 | 4 / 4 / 4 / 4 | 0 / 0 / 0 / 0 |
| B03 | 630.255 | 4 / 4 / 4 / 4 | 0 / 0 / 0 / 0 |
| B04 | 630.297 | 4 / 4 / 4 / 4 | 0 / 0 / 0 / 0 |

Directory and file counts are ordered by boot check, before playback, after playback and post-close check. The controller used the six Task 27 paths under ordinary privileges. Four were visible at all 16 checks. Zero regular files were seen there. The status of the other two locations and any crash total across all six are **unverified**. No conclusion about absence of crashes system-wide follows.

## Candidate domains

The [Task 23 D1 rule](../task23/domain_capmask_bounds.md) groups non-root effective UIDs and Smack labels with a zero effective capability mask. Recomputing from the five historical snapshots reproduced each published D1 total. The sum of the five per-domain ceilings is used only for ordering. Four of the 32 observed keys had positive savings. D05 is the first of the 28 zero-ceiling ties in lexical key order. The table shows counts per sweep, including all stable credential records. The old short name column is a consistency check and does not prove process identity across devices.

| Domain | Historical ceiling KiB | Sweeps present | Matching UID, label, zero effective mask | Also matched old short name | Observed effective GIDs (count) | Passed stricter credential screen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| D01 | 14660–14664 | 24 / 24 | 22–24 | 22 | 1 | 21–23 |
| D02 | 328 | 24 / 24 | 3 | 3 | 1 | 3 |
| D03 | 176 | 24 / 24 | 3 | 3 | 1 | 0 |
| D04 | 92 | 24 / 24 | 2 | 2 | 1 | 2 |
| D05 | 0 | 24 / 24 | 1 | 1 | 1 | 1 |

All five historical UID/label pairs with zero effective capabilities recurred. Task 23 did not record GIDs or full permitted and inheritable masks, so historical equality of those fields is **unverified**. This is also a different TV from the Task 23 reference. Each key had one effective GID on TV-D. The stricter screen checks matching real, effective and saved IDs for both UID and GID and empty permitted, effective and inheritable masks. It excluded one D01 observation per sweep and all three D03 observations per sweep due to nonempty inheritable sets.

D01, D02 and D04 are candidates for further review. D03 fails the current screen. D05 had only one matching instance and no historical benefit. A credential match does not establish secure-execution status, cache isolation or realizable sharing. No new TV-D savings estimate is inferred. The private isolation test draft covers positive sharing, fallback, different identities, credential transitions, secure execution, capability checks, direct file access and live mapping lifetime. It was **not executed**. The [Task 28 isolation requirements](../task28/README.md#isolation-limits-and-acceptance) remain open.

## Next trial size and order

**Plan 18 stock, 18 disabled and 18 enabled boots** if a 4 MiB system Pss difference is the minimum effect of interest. This is a planning estimate. No minimum was specified, so 4 MiB is a proposed threshold below the earlier 7–8 MiB gap. Smaller target effects would require more boots. Begin with six complete blocks as an internal variance check. Recalculate the needed count from blinded within-treatment variance before making an effect claim.

The planning SD is the largest of the new and pooled idle and playback system estimates, 3,667.1 KiB. The calculation uses an independent, equal-variance normal approximation with 80% power per contrast and two-sided family error 0.05 across four tests (disabled versus stock and enabled versus disabled, each at idle and playback). With a Bonferroni correction, the per-arm count is the ceiling of 2 × (2.498 + 0.842)² × (SD / target shift)². The table uses unrounded quantiles. Round up again to a multiple of six to balance all treatment orders. The small stock sample, unknown candidate variance and potential serial correlation make the achieved power **unverified**.

| Target shift KiB | Planning SD KiB | Normal approximation per arm | Balanced minimum per arm |
| --- | --- | --- | --- |
| 1,024 | 3,667.1 | 287 | 288 |
| 2,048 | 3,667.1 | 72 | 72 |
| 4,096 | 3,667.1 | 18 | 18 |
| 6,144 | 3,667.1 | 8 | 12 |

Each block contains one fresh boot per treatment. Use all six permutations three times, avoid adjacent repeats across blocks, and begin and end on stock. The private host driver handles identity, runtime verification, reboot, timing, the fixed clip, cache drops and cleanup for an externally staged slot. It never stages software or policy. Only the stock path was exercised. Schedule new authorized windows for the 54 boots and keep treatment preparation and rollback separate. Keep media path, privileges and collector version fixed across arms.

## Handoff

The complete window from initial connection through final targeted disconnect, including the exploratory attempt, was about 91 minutes 8 seconds. The controller reserved 15 minutes for cleanup before admitting each full boot. It removed its test clip, verified absence, disabled root, confirmed UID 5001, rechecked the original runtime and disconnected from TV-D. Both local locks were released.
