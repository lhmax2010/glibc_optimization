# TV-D disabled-runtime Pss, image metadata and same-label RELRO draft

**Most of the observed increase was clean file residency in P001.** In every matched pair, P001's assembly mappings accounted for an extra **5,974 KiB** of system Pss. This explains 72.5% of the idle median gap and 79.7% of the playback median gap. The direct loader and libc file mappings had essentially flat or slightly lower Pss. The reason the assembly pages became resident is **unverified**.

The TV-D image differs from the original packages. Whether the files came from the same compilation is **unverified** pending the original package build IDs. The same-label loader draft compiled for ARM. Its behavior and isolation on TV-D are **unverified**. No runtime, configuration or policy was installed or changed.

## A. Accounting for the disabled increase

The only memory inputs were the 12 [Task 27 sweeps](../task27/README.md#memory-measurements). Stock and disabled each have one measured boot. Idle offsets were approximately 482, 531 and 581 seconds since boot. Playback offsets were 60, 300 and 600 seconds after decoder start. Each original sweep followed a sync and cache drop. Task 28 did no new memory sampling.

### What changed

| Observation | Idle | Playback | Interpretation |
| --- | ---: | ---: | --- |
| System Pss difference, KiB | +8,238 | +7,495 | Difference of scenario medians |
| P001 total difference, KiB | +6,377 | +6,377 | Two processes sharing a recorded name in every sweep |
| Assembly file contribution inside P001, KiB | +5,974 | +5,974 | Included in P001 above |
| System median difference after excluding assembly mappings, KiB | +2,264 | +1,521 | Assembly Pss was constant within each build |
| Loader file Pss difference, KiB | 0 | 0 | More executable Rss was shared clean |
| Libc file Pss difference, KiB | −13 | −7 | Lower executable residency |

The assembly mappings had the same 45 paths, 307 VMAs and 95,984 KiB of mapped space in every sweep. Their path, permission, file offset and length multisets matched. Total Rss rose by 7,708 KiB, exactly the sum of 3,448 KiB more Shared_Clean and 4,260 KiB more inferred Private_Clean. Shared_Dirty stayed at 128 KiB and Private_Dirty stayed at zero. M0003, M0004 and M0005 alone account for 4,276 KiB of the 5,974 KiB Pss difference. The trace establishes a residency difference in the same mapping layout. It does not establish byte identity, which process first touched a page or why.

The loader's median executable Rss increased by 644 KiB at idle and 648 KiB during playback, entirely in Shared_Clean. Loader Private_Dirty increased by 8 and 4 KiB respectively. The libc executable Rss fell by 1,240 KiB in both scenarios. Its Private_Dirty median did not change. The larger candidate LOAD segments in section B therefore cannot explain the system increase through the measured loader and libc **file mappings**. Indirect effects on anonymous pages, allocation and startup order remain possible.

### Method and limits

The analysis split **632,876 VMAs** by PID and mapping. It retained successful reads with a stable process start time and matched every Task 27 system Pss total exactly. The number of nonempty reads at idle was 108 / 107 / 106 in both builds. During playback it was 107 / 108 / 107 on stock and 107 / 107 / 107 when disabled. The system totals cover these readable VMAs.

The two mapped libc filenames were normalized to R02. R01 and R02 are split by observed mapping permissions, so read-only rows can include RELRO. Anonymous continuations remain in the anonymous bucket. Other glibc DSOs use the captured package path list. Other shared libraries are grouped by mapped filename. Assembly files are a separate subset of other file mappings identified by the DLL suffix. Stack covers both main and named thread stacks. Heap uses the explicit heap marker. Anonymous covers pathless and explicitly anonymous mappings. Other covers the remaining files, special mappings and devices.

Task 27 omitted Private_Clean. We derived it per VMA as Rss minus Shared_Clean, Shared_Dirty and Private_Dirty. All residuals were nonnegative. This is an accounting inference and an independent reading is **unverified**. The original Pss counters have integer KiB precision. See the [kernel smaps accounting description](https://docs.kernel.org/filesystems/proc.html).

Names come from the recorded process status field and can be truncated. Rows aggregate same-name instances within each sweep. The rankings use the 102 idle and 103 playback names present throughout both builds in the corresponding scenario. P037 appeared at the first two idle offsets on both builds and P098 at the first only. Their matched differences were +25 / +28 KiB and +25 KiB respectively. They remain in the system totals. The only between-build name or multiplicity mismatch at a matched offset was P104, a stock-only 80 KiB process at playback +300 s. Different readable process sets cannot account for the positive multi-MiB gap. Different work by same-name processes remains unverified.

All memory values below are KiB. Off means the installed candidate with sharing disabled. Each Δ subtracts the stock median from the disabled median unless explicitly paired. The first two process rankings show the largest 20 signed increases independently for each scenario. P and M aliases are local to this report. The file tables order paths by mean paired change and display scenario medians. A name may have no mapping in a given class, which contributes zero to that class. Medians need not add. The paired rows reconcile exactly through Other. P001 is a separate subset and must not be added.

### System Pss by mapping class

| Mapping | Idle stock | Idle off | Δ | Play stock | Play off | Δ |
| --- | --- | --- | --- | --- | --- | --- |
| Loader r-xp | 107 | 107 | 0 | 107 | 107 | 0 |
| Loader r--p | 848 | 848 | 0 | 848 | 848 | 0 |
| Loader rw-p | 324 | 324 | 0 | 344 | 344 | 0 |
| Libc r-xp | 958 | 947 | -11 | 956 | 949 | -7 |
| Libc r--p | 848 | 848 | 0 | 848 | 848 | 0 |
| Libc rw-p | 316 | 316 | 0 | 344 | 344 | 0 |
| Other glibc DSOs | 2,024 | 2,032 | +8 | 2,097 | 2,107 | +10 |
| Other DSOs | 262,716 | 262,527 | -189 | 277,408 | 277,127 | -281 |
| Heap | 33,696 | 35,276 | +1,580 | 51,164 | 52,312 | +1,148 |
| Anonymous | 27,548 | 29,588 | +2,040 | 50,372 | 50,988 | +616 |
| Stack | 14,912 | 13,885 | -1,027 | 21,236 | 21,397 | +161 |
| Assembly files | 1,548 | 7,522 | +5,974 | 1,548 | 7,522 | +5,974 |
| Other | 50,224 | 50,089 | -135 | 43,082 | 42,941 | -141 |
| All | 396,071 | 404,309 | +8,238 | 450,343 | 457,838 | +7,495 |

### Reconciliation at matched times

| Paired Pss delta | Idle 1 / 2 / 3 | Playback +60 / +300 / +600 |
| --- | --- | --- |
| All | +8,485 / +8,238 / +8,335 | +7,252 / +7,726 / +7,495 |
| Assembly files | +5,974 / +5,974 / +5,974 | +5,974 / +5,974 / +5,974 |
| Heap | +1,604 / +1,580 / +1,544 | +1,148 / +1,140 / +1,148 |
| Anonymous | +2,072 / +2,040 / +2,208 | +476 / +1,008 / +464 |
| Stack | -899 / -1,027 / -1,047 | +77 / +61 / +337 |
| Loader | 0 / 0 / 0 | 0 / -13 / 0 |
| Libc | -9 / -13 / -11 | -7 / -22 / -6 |
| Other glibc DSOs | +8 / +8 / +8 | +10 / +10 / +10 |
| Other DSOs | -126 / -189 / -200 | -293 / -275 / -295 |
| Other | -139 / -135 / -141 | -133 / -157 / -137 |
| P001 including assembly files | +6,377 / +6,377 / +6,376 | +6,376 / +6,377 / +6,377 |

### File-backed runtime mappings

Each cell gives stock / disabled / difference of medians in KiB. Rss and its components count a shared page in every mapping. Pss apportions the page. Private_Clean is derived. Each subtotal was calculated before taking medians.

| Scenario | File or VMA | Rss | Pss | Shared_Clean | Private_Clean | Private_Dirty | Shared_Dirty |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Idle | Loader | 18,008 / 18,652 / +644 | 1,279 / 1,279 / 0 | 16,828 / 17,472 / +644 | 148 / 140 / -8 | 1,016 / 1,024 / +8 | 16 / 16 / 0 |
| Idle | Loader r-xp | 16,828 / 17,472 / +644 | 107 / 107 / 0 | 16,828 / 17,472 / +644 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| Idle | Loader r--p | 856 / 856 / 0 | 848 / 848 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 840 / 840 / 0 | 16 / 16 / 0 |
| Idle | Loader rw-p | 324 / 324 / 0 | 324 / 324 / 0 | 0 / 0 / 0 | 148 / 140 / -8 | 176 / 184 / +8 | 0 / 0 / 0 |
| Idle | Libc | 71,564 / 70,324 / -1,240 | 2,124 / 2,111 / -13 | 70,332 / 69,096 / -1,236 | 80 / 76 / -4 | 1,136 / 1,136 / 0 | 16 / 16 / 0 |
| Idle | Libc r-xp | 70,392 / 69,152 / -1,240 | 958 / 947 / -11 | 70,332 / 69,096 / -1,236 | 60 / 56 / -4 | 0 / 0 / 0 | 0 / 0 / 0 |
| Idle | Libc r--p | 856 / 856 / 0 | 848 / 848 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 840 / 840 / 0 | 16 / 16 / 0 |
| Idle | Libc rw-p | 316 / 316 / 0 | 316 / 316 / 0 | 0 / 0 / 0 | 20 / 20 / 0 | 296 / 296 / 0 | 0 / 0 / 0 |
| Idle | Assembly files | 2,600 / 10,308 / +7,708 | 1,548 / 7,522 / +5,974 | 1,976 / 5,424 / +3,448 | 496 / 4,756 / +4,260 | 0 / 0 / 0 | 128 / 128 / 0 |
| Playback | Loader | 18,028 / 18,676 / +648 | 1,299 / 1,299 / 0 | 16,828 / 17,476 / +648 | 120 / 116 / -4 | 1,064 / 1,068 / +4 | 16 / 16 / 0 |
| Playback | Loader r-xp | 16,828 / 17,476 / +648 | 107 / 107 / 0 | 16,828 / 17,476 / +648 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| Playback | Loader r--p | 856 / 856 / 0 | 848 / 848 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 840 / 840 / 0 | 16 / 16 / 0 |
| Playback | Loader rw-p | 344 / 344 / 0 | 344 / 344 / 0 | 0 / 0 / 0 | 120 / 116 / -4 | 224 / 228 / +4 | 0 / 0 / 0 |
| Playback | Libc | 71,740 / 70,500 / -1,240 | 2,148 / 2,141 / -7 | 70,480 / 69,244 / -1,236 | 80 / 76 / -4 | 1,164 / 1,164 / 0 | 16 / 16 / 0 |
| Playback | Libc r-xp | 70,540 / 69,300 / -1,240 | 956 / 949 / -7 | 70,480 / 69,244 / -1,236 | 60 / 56 / -4 | 0 / 0 / 0 | 0 / 0 / 0 |
| Playback | Libc r--p | 856 / 856 / 0 | 848 / 848 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 840 / 840 / 0 | 16 / 16 / 0 |
| Playback | Libc rw-p | 344 / 344 / 0 | 344 / 344 / 0 | 0 / 0 / 0 | 20 / 20 / 0 | 324 / 324 / 0 | 0 / 0 / 0 |
| Playback | Assembly files | 2,600 / 10,308 / +7,708 | 1,548 / 7,522 / +5,974 | 1,976 / 5,424 / +3,448 | 496 / 4,756 / +4,260 | 0 / 0 / 0 | 128 / 128 / 0 |

### Unmatched process observations

| Offset | Alias | Stock count | Off count | Stock Pss | Off Pss | Δ |
| --- | --- | --- | --- | --- | --- | --- |
| play300 | P104 | 1 | 0 | 80 | 0 | -80 |

### Process increases

| Idle | Stock | Off | Δ | Playback | Stock | Off | Δ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P001 | 17,579 | 23,956 | +6,377 | P001 | 17,446 | 23,823 | +6,377 |
| P002 | 2,024 | 2,946 | +922 | P002 | 2,004 | 2,921 | +917 |
| P004 | 3,173 | 3,793 | +620 | P004 | 3,404 | 3,925 | +521 |
| P005 | 17,768 | 18,311 | +543 | P006 | 17,316 | 17,759 | +443 |
| P006 | 16,890 | 17,393 | +503 | P011 | 41,416 | 41,568 | +152 |
| P011 | 45,794 | 45,980 | +186 | P012 | 3,822 | 3,936 | +114 |
| P012 | 4,047 | 4,162 | +115 | P015 | 3,505 | 3,592 | +87 |
| P013 | 3,767 | 3,871 | +104 | P016 | 5,279 | 5,358 | +79 |
| P014 | 15,908 | 15,996 | +88 | P018 | 2,631 | 2,702 | +71 |
| P015 | 3,323 | 3,398 | +75 | P020 | 1,247 | 1,308 | +61 |
| P016 | 5,231 | 5,306 | +75 | P021 | 9,305 | 9,365 | +60 |
| P018 | 2,647 | 2,719 | +72 | P022 | 2,171 | 2,226 | +55 |
| P020 | 1,250 | 1,310 | +60 | P023 | 1,287 | 1,339 | +52 |
| P022 | 1,991 | 2,050 | +59 | P026 | 4,143 | 4,189 | +46 |
| P025 | 1,672 | 1,719 | +47 | P027 | 1,625 | 1,665 | +40 |
| P026 | 3,945 | 3,990 | +45 | P029 | 1,695 | 1,734 | +39 |
| P029 | 1,697 | 1,735 | +38 | P025 | 1,831 | 1,866 | +35 |
| P027 | 1,584 | 1,620 | +36 | P030 | 1,432 | 1,467 | +35 |
| P031 | 4,364 | 4,395 | +31 | P035 | 2,625 | 2,652 | +27 |
| P034 | 5,137 | 5,165 | +28 | P038 | 3,834 | 3,859 | +25 |

### Process × mapping class increases

| Idle | Stock | Off | Δ | Playback | Stock | Off | Δ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P001 · Assembly files | 1,548 | 7,522 | +5,974 | P001 · Assembly files | 1,548 | 7,522 | +5,974 |
| P006 · Anonymous | 1,496 | 2,352 | +856 | P017 · Stack | 4,840 | 5,840 | +1,000 |
| P002 · Other DSOs | 1,286 | 1,889 | +603 | P006 · Anonymous | 1,596 | 2,480 | +884 |
| P010 · Stack | 1,744 | 2,337 | +593 | P002 · Other DSOs | 1,263 | 1,865 | +602 |
| P011 · Heap | 8,812 | 9,336 | +524 | P010 · Stack | 1,744 | 2,337 | +593 |
| P014 · Anonymous | 860 | 1,340 | +480 | P011 · Heap | 8,812 | 9,296 | +484 |
| P005 · Heap | 1,276 | 1,660 | +384 | P001 · Anonymous | 3,012 | 3,384 | +372 |
| P001 · Anonymous | 3,012 | 3,384 | +372 | P033 · Anonymous | 92 | 448 | +356 |
| P033 · Anonymous | 88 | 440 | +352 | P014 · Anonymous | 1,476 | 1,784 | +308 |
| P004 · Heap | 180 | 516 | +336 | P004 · Heap | 240 | 544 | +304 |
| P016 · Anonymous | 136 | 332 | +196 | P063 · Stack | 156 | 416 | +260 |
| P004 · Other DSOs | 1,983 | 2,174 | +191 | P016 · Anonymous | 136 | 332 | +196 |
| P056 · Anonymous | 32 | 220 | +188 | P056 · Anonymous | 32 | 220 | +188 |
| P002 · Heap | 76 | 260 | +184 | P002 · Heap | 76 | 260 | +184 |
| P042 · Stack | 44 | 176 | +132 | P004 · Other DSOs | 2,022 | 2,206 | +184 |
| P013 · Heap | 424 | 520 | +96 | P042 · Stack | 44 | 176 | +132 |
| P006 · Heap | 192 | 276 | +84 | P006 · Heap | 264 | 372 | +108 |
| P012 · Anonymous | 44 | 128 | +84 | P026 · Heap | 264 | 360 | +96 |
| P005 · Other DSOs | 6,625 | 6,701 | +76 | P012 · Anonymous | 44 | 128 | +84 |
| P005 · Stack | 140 | 212 | +72 | P003 · Anonymous | 716 | 792 | +76 |

### Largest changes in either direction

These alternative rankings use absolute differences between medians. Parentheses retain the signed change in KiB. P017 illustrates why individual category changes should be read alongside the process total. Its playback stack increase coincided with a larger anonymous decrease.

| Rank | Idle process | Playback process | Idle process × class | Playback process × class |
| ---: | --- | --- | --- | --- |
| 1 | P001 (+6,377) | P001 (+6,377) | P001 · Assembly files (+5,974) | P001 · Assembly files (+5,974) |
| 2 | P002 (+922) | P002 (+917) | P006 · Anonymous (+856) | P017 · Anonymous (-1,156) |
| 3 | P003 (-631) | P003 (-565) | P010 · Anonymous (-804) | P017 · Stack (+1,000) |
| 4 | P004 (+620) | P004 (+521) | P002 · Other DSOs (+603) | P006 · Anonymous (+884) |
| 5 | P005 (+543) | P006 (+443) | P010 · Stack (+593) | P010 · Anonymous (-804) |
| 6 | P006 (+503) | P007 (-379) | P011 · Heap (+524) | P002 · Other DSOs (+602) |
| 7 | P007 (-379) | P009 (-251) | P014 · Anonymous (+480) | P010 · Stack (+593) |
| 8 | P008 (-302) | P008 (-214) | P003 · Other DSOs (-457) | P011 · Heap (+484) |
| 9 | P009 (-253) | P010 (-192) | P005 · Heap (+384) | P006 · Stack (-472) |
| 10 | P010 (-191) | P011 (+152) | P011 · Stack (-384) | P003 · Other DSOs (-450) |
| 11 | P011 (+186) | P012 (+114) | P001 · Anonymous (+372) | P001 · Anonymous (+372) |
| 12 | P012 (+115) | P015 (+87) | P006 · Stack (-356) | P014 · Heap (-364) |
| 13 | P013 (+104) | P016 (+79) | P033 · Anonymous (+352) | P033 · Anonymous (+356) |
| 14 | P014 (+88) | P017 (-73) | P004 · Heap (+336) | P011 · Stack (-352) |
| 15 | P015 (+75) | P018 (+71) | P014 · Heap (-308) | P014 · Anonymous (+308) |
| 16 | P016 (+75) | P019 (-71) | P003 · Stack (-240) | P004 · Heap (+304) |
| 17 | P018 (+72) | P020 (+61) | P007 · Other DSOs (-240) | P063 · Stack (+260) |
| 18 | P020 (+60) | P021 (+60) | P033 · Stack (-232) | P063 · Anonymous (-248) |
| 19 | P022 (+59) | P022 (+55) | P009 · Other DSOs (-210) | P007 · Other DSOs (-240) |
| 20 | P024 (-49) | P023 (+52) | P016 · Anonymous (+196) | P033 · Stack (-220) |

### Assembly files with the largest mean paired increases

| Idle | Stock | Off | Δ | Playback | Stock | Off | Δ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M0003 | 1,272 | 3,304 | +2,032 | M0003 | 1,272 | 3,304 | +2,032 |
| M0004 | 0 | 1,324 | +1,324 | M0004 | 0 | 1,324 | +1,324 |
| M0005 | 0 | 920 | +920 | M0005 | 0 | 920 | +920 |
| M0006 | 0 | 364 | +364 | M0006 | 0 | 364 | +364 |
| M0007 | 0 | 212 | +212 | M0007 | 0 | 212 | +212 |
| M0008 | 92 | 288 | +196 | M0008 | 92 | 288 | +196 |

### Other shared object paths with the largest mean paired increases

| Idle | Stock | Off | Δ | Playback | Stock | Off | Δ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M0027 | 3,279 | 3,296 | +17 | M0026 | 1,307 | 1,324 | +17 |
| M0592 | 556 | 556 | 0 | M0034 | 128 | 140 | +12 |
| M0026 | 1,290 | 1,307 | +17 | M0040 | 452 | 464 | +12 |
| M0028 | 297 | 313 | +16 | M0045 | 2,577 | 2,586 | +9 |
| M0034 | 128 | 140 | +12 | M0027 | 3,343 | 3,351 | +8 |
| M0040 | 428 | 440 | +12 | M0048 | 215 | 223 | +8 |

### Attribution and next measurements

| Question | Evidence and status | Next measurement |
| --- | --- | --- |
| Where is the largest increase? | Verified in P001 assembly mappings at all six offsets. The top three files explain most of it. | Capture per-PID smaps and smaps_rollup together, including Private_Clean, referenced pages, full executable identities and parentage. |
| Is this an allocator regression? | Unverified. Heap and anonymous Pss rose, while idle thread stack and other library contributions fell. A VMA name does not identify an allocator call site. | Compare synchronized process milestones and allocator counters from an approved instrumented build, separating P001 instances. |
| Did the disabled build change startup activity? | Unverified. Build, boot, prior activity and sampling order are confounded. P002 is also involved in collection. | Alternate several independent boots per build, hold launch and sampling order fixed, and record faults, start times and per-file residency before the first idle sweep. Include a repeated stock control. |
| Did the larger binaries cause the difference? | Direct file Pss did not grow materially. An indirect effect and the cost of either hash format are unverified. | Compare a toolchain-matched unpatched rebuild with a disabled patched rebuild after identical image processing. |

## B. Image and package evidence

The TV-D session matched both Task 24 identifiers before inspection. The five live file digests and program headers matched Task 27 stock. The device reported a GNU build ID for each PT_NOTE check. The private record holds the exact values. Only metadata was read on the device. The host received no executable files. The current ELF headers, dynamic tables and GNU notes came from TV-D. Candidate program headers came exclusively from the disabled Task 27 captures. The original RPM sizes come from the [Task 25 comparison](../task25/README.md) and Task 27 original file metadata. R01 is the loader, R02 is the active libc target and R05–R07 retain the Task 25 aliases.

All five image files are smaller than the matching original package payloads. All five are ELF32 little-endian ARM ET_DYN with 52-byte ELF headers and 32-byte program header entries. All advertise GNU hash and none advertises SysV hash. Both R01 and R02 have larger executable LOAD segments in the candidate, while their GNU_RELRO extents stayed at 8,192 bytes. A larger DYNAMIC span alone does not identify an added tag.

**Compilation identity is unverified for all five objects.** The original 1.119 RPM GNU build IDs are **pending from Native Server**. Obtain the five IDs from the unmodified original package members and compare each with the privately recorded image ID. The candidate is a separate patched build. Its program headers do not provide the original RPM note contents. Neither a specific stripping or rewriting stage nor a different source build can be established from these size differences.

| Object | Original RPM bytes | TV-D bytes | Image − RPM | Candidate bytes |
| --- | --- | --- | --- | --- |
| R01 | 212,672 | 179,468 | -33,204 | 226,804 |
| R02 | 1,853,180 | 1,429,552 | -423,628 | 1,869,620 |
| R05 | 387,012 | 312,676 | -74,336 | Unverified |
| R06 | 19,084 | 13,664 | -5,420 | Unverified |
| R07 | 18,608 | 13,664 | -4,944 | Unverified |

### TV-D ELF headers

| Object | Entry | PH offset | PH count | SH offset | SH count | Flags | ID bytes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | 0x174a8 | 52 | 7 | 178,708 | 19 | 0x5000200 | 20 |
| R02 | 0x1f8bc | 52 | 10 | 1,427,272 | 57 | 0x5000200 | 20 |
| R05 | 0x0 | 52 | 7 | 311,596 | 27 | 0x5000200 | 20 |
| R06 | 0x0 | 52 | 7 | 12,584 | 27 | 0x5000200 | 20 |
| R07 | 0x0 | 52 | 7 | 12,584 | 27 | 0x5000200 | 20 |

### TV-D dynamic tags

String table, symbol entry, REL and PLT relocation sizes are bytes. NEEDED counts entries. The last two columns indicate DT_GNU_HASH and DT_HASH. Zero in an optional numeric field includes absent tags.

| Object | NEEDED | STRSZ | SYMENT | RELSZ | PLTRELSZ | RELCOUNT | FLAGS | FLAGS_1 | GNU | SysV |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | 0 | 715 | 16 | 184 | 0 | 20 | 0x8 | 0x1 | yes | no |
| R02 | 1 | 36474 | 16 | 9232 | 168 | 1073 | 0x18 | 0x1 | yes | no |
| R05 | 2 | 7166 | 16 | 152 | 128 | 7 | 0x18 | 0x1 | yes | no |
| R06 | 1 | 316 | 16 | 104 | 56 | 7 | 0x8 | 0x1 | yes | no |
| R07 | 1 | 240 | 16 | 104 | 56 | 7 | 0x8 | 0x1 | yes | no |

### Program headers

Values are bytes. The flag pair gives image / candidate. Differences subtract image from candidate. LOAD numbers follow program header order. Other header types can overlap LOAD segments and must not be added to them.

| Object | Type | Flags | File image | File candidate | Δ file | Memory image | Memory candidate | Δ memory |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | EXIDX | R / R | 2,216 | 2,400 | +184 | 2,216 | 2,400 | +184 |
| R01 | LOAD 1 | RX / RX | 165,788 | 177,512 | +11,724 | 165,788 | 177,512 | +11,724 |
| R01 | LOAD 2 | RW / RW | 10,548 | 10,616 | +68 | 10,804 | 15,084 | +4,280 |
| R01 | DYNAMIC | RW / RW | 160 | 168 | +8 | 160 | 168 | +8 |
| R01 | NOTE | R / R | 36 | 36 | 0 | 36 | 36 | 0 |
| R01 | GNU_STACK | RW / RW | 0 | 0 | 0 | 0 | 0 | 0 |
| R01 | GNU_RELRO | R / R | 8,192 | 8,192 | 0 | 8,192 | 8,192 | 0 |
| R02 | EXIDX | R / R | 22,432 | 22,432 | 0 | 22,432 | 22,432 | 0 |
| R02 | PHDR | R / R | 320 | 320 | 0 | 320 | 320 | 0 |
| R02 | INTERP | R / R | 19 | 19 | 0 | 19 | 19 | 0 |
| R02 | LOAD 1 | RX / RX | 1,410,496 | 1,428,320 | +17,824 | 1,410,496 | 1,428,320 | +17,824 |
| R02 | LOAD 2 | RW / RW | 11,336 | 11,336 | 0 | 28,876 | 28,900 | +24 |
| R02 | DYNAMIC | RW / RW | 232 | 240 | +8 | 232 | 240 | +8 |
| R02 | NOTE | R / R | 68 | 68 | 0 | 68 | 68 | 0 |
| R02 | TLS | R / R | 8 | 8 | 0 | 84 | 84 | 0 |
| R02 | GNU_STACK | RW / RW | 0 | 0 | 0 | 0 | 0 | 0 |
| R02 | GNU_RELRO | R / R | 8,192 | 8,192 | 0 | 8,192 | 8,192 | 0 |
| R05 | EXIDX | R / R | 2,544 | 2,544 | 0 | 2,544 | 2,544 | 0 |
| R05 | LOAD 1 | RX / RX | 306,968 | 314,736 | +7,768 | 306,968 | 314,736 | +7,768 |
| R05 | LOAD 2 | RW / RW | 4,104 | 4,104 | 0 | 4,112 | 4,112 | 0 |
| R05 | DYNAMIC | RW / RW | 272 | 280 | +8 | 272 | 280 | +8 |
| R05 | NOTE | R / R | 68 | 68 | 0 | 68 | 68 | 0 |
| R05 | GNU_STACK | RW / RW | 0 | 0 | 0 | 0 | 0 | 0 |
| R05 | GNU_RELRO | R / R | 4,096 | 4,096 | 0 | 4,096 | 4,096 | 0 |
| R06 | EXIDX | R / R | 208 | 208 | 0 | 208 | 208 | 0 |
| R06 | LOAD 1 | RX / RX | 6,756 | 7,008 | +252 | 6,756 | 7,008 | +252 |
| R06 | LOAD 2 | RW / RW | 4,100 | 4,100 | 0 | 4,104 | 4,104 | 0 |
| R06 | DYNAMIC | RW / RW | 264 | 272 | +8 | 264 | 272 | +8 |
| R06 | NOTE | R / R | 68 | 68 | 0 | 68 | 68 | 0 |
| R06 | GNU_STACK | RW / RW | 0 | 0 | 0 | 0 | 0 | 0 |
| R06 | GNU_RELRO | R / R | 4,096 | 4,096 | 0 | 4,096 | 4,096 | 0 |
| R07 | EXIDX | R / R | 208 | 208 | 0 | 208 | 208 | 0 |
| R07 | LOAD 1 | RX / RX | 6,164 | 6,324 | +160 | 6,164 | 6,324 | +160 |
| R07 | LOAD 2 | RW / RW | 4,100 | 4,100 | 0 | 4,104 | 4,104 | 0 |
| R07 | DYNAMIC | RW / RW | 264 | 272 | +8 | 264 | 272 | +8 |
| R07 | NOTE | R / R | 68 | 68 | 0 | 68 | 68 | 0 |
| R07 | GNU_STACK | RW / RW | 0 | 0 | 0 | 0 | 0 | 0 |
| R07 | GNU_RELRO | R / R | 4,096 | 4,096 | 0 | 4,096 | 4,096 | 0 |

### D01 after rollback

The same additional attribute survived on D01. The attribute name was `security.SMACK64PROCNAME` and the value was `rpm` (hex `72 70 6d`). It appeared on **0 of 10** other directories with confirmed RPM ownership. The convenience sample contained five other directories from the two runtime packages and five directories owned by other packages. This attribute was uncommon in the sample. Its system-wide prevalence, origin and enforcement effect are **unverified**. No attribute was modified.

## C. Same-label cache without new Smack rules

### Existing design

[Patch 0008](../../../patches/shared_relro/0008-arm-dedicated-smack-cache-labels.patch#L1-L75) expects a dedicated object label formed from a prefix and a domain key. The [Task 18 controller](../task18/evidence/policy_trial.py#L100-L109) constructs one `rwxat` rule per subject and its cache object. The [boot provisioner](../task18/evidence/provision_policy.sh#L15-L33) labels and marks each directory for transmutation, adds those rules and publishes the parent. The rule grants read, write, traversal, append and transmutation rights. Transmutation lets files inherit the directory label when the creating subject has the corresponding permission. [Task 27](../task27/README.md#p3-policy-review) found no matching dedicated label in the loaded policy.

### Draft 0010

[The draft](../../../patches/shared_relro/0010-arm-same-label-cache.patch) follows 0001–0009 without changing the [existing series](../../../patches/shared_relro/product/series). It relies on the kernel's [ordinary same-label access and file creation rules](https://docs.kernel.org/admin-guide/LSM/Smack.html). A normal creator supplies its own label to a fresh file. A dedicated transmuting object is unnecessary for that case. Subject restrictions, special labels, discretionary permissions and local kernel behavior still require verification.

| Check | 0008 with product defaults | 0010 draft |
| --- | --- | --- |
| Admission | Secure execution excluded. Matching real, effective and saved UID and GID required. Zero permitted, effective and inheritable capability sets. Capability-free root eligible. | Retains those checks and excludes UID 0 to follow the [non-root D1 definition](../task23/domain_capmask_bounds.md). Uses the calling thread's current Smack label. |
| Parent and key | Root-owned parent mode 0711. Key includes UID, GID and subject label. | Same key and parent checks. No automatic domain creation. |
| Domain directory | Matching UID and GID, mode 0700, dedicated label and transmutation required. | Same owner and mode. Exact ordinary subject label and absent transmute attribute required. Missing label, unsupported lookup or ambiguous errors reject the cache. |
| Record and image | Regular file with owner UID, mode 0400, expected size and directory label. | Also checks GID. The file label must match the subject-labelled directory. Existing identity, content comparison, fallback and read-only protections remain. |
| Activation | Only administrator-selected SONAMEs. Absent selection leaves the ordinary loader path. | Unchanged. No new rule or policy write. |

### Boot preparation for a future trial

1. An existing trusted root boot unit would run after the volatile runtime filesystem and Smack policy are ready and before selected consumers start. Keep selection absent until the domain list and negative access tests are approved. The offline fragment assumes a fresh parent. It refuses an existing path through exclusive directory creation.
2. Supply a reviewed numeric non-root UID, GID, ordinary label and canonical directory key. The key is eight lowercase hexadecimal digits for UID, eight for GID, a hyphen and the lowercase hex bytes of the label. Use only validated keys. The private fragment relies on the trusted caller to validate the arguments. It contains only directory creation, ownership, mode and label operations.
3. Create the root-owned parent at mode 0700. Apply the existing floor label for traversal. Create each child while the parent is private, label it with the subject label, assign the domain owner and set mode 0700. Do not request transmutation. Publish by changing the parent to 0711 only after all children are ready. Repeat provisioning each boot. The draft covers one domain. Multiple approved children would be prepared before the single final mode change.
4. Require proof that the floor-labelled parent is searchable, that a newly created domain lacks a transmute attribute, and that the kernel reports its absence as ENODATA. A parent that forces transmutation, a blocked thread-label read or a missing required label leaves that domain ineligible. No policy changes are proposed.

### Isolation limits and acceptance

A same-label directory reuses every existing grant to that label. Another subject with the same UID and a permissive pre-existing Smack rule might read or traverse it. A distinct domain key only selects a path. Loader admission cannot prevent direct filesystem access by another process. A process with the same UID and label but nonzero capabilities is ineligible for the loader and could still have file access. The owner can potentially change file permissions after publication. Page equality at comparison time does not establish lifetime immutability. See also the [Task 23 review requirements](../task23/product_port_plan.md#build-and-acceptance-on-the-product-source-server).

**Keep this draft disabled on TV-D.** Before enabling any domain, test same-domain sharing and fallback, cross-label access with the same UID, cross-UID access, credential changes, secure execution, capability-bearing subjects, direct reads and writes, and the lifetime of existing mappings. Check for address disclosure and mutation by every writer outside the intended trust group. Omit any domain that cannot meet those conditions under existing policy. Equivalent isolation to 0008 is **unverified**.

### Host build receipt

All ten patches passed ordered application checks on a fresh export of **public Tizen glibc (tizen_base d319f41)**. The host used the reference GBS sysroot, its generated configuration and ARM GCC 14.2.0 with ARMv7-A softfp options. The test regenerated the tunable header after applying product defaults. It compiled seven translation units into ELF32 little-endian ARM EABI5 objects, including the shared RELRO code, load, close, finalization, relocation, tunables and runtime linker entry code. The object symbol table included the sharing functions. Linking, RPM creation, target execution and policy compatibility remain **unverified**. The preparation fragment was never executed.

The read-only TV-D session took approximately 12 seconds. The controller verified UID 5001 after disabling root and confirmed targeted disconnect. No reboot occurred.
