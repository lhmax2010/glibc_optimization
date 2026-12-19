# TV-D runtime identity, cache options and arena-limit trial

**Retain automatic arena sizing as the default pending contention and latency tests.** The strongest measured change was in virtual space. Candidate reservations fell by 147,198 KiB at idle and 141,036 KiB during playback. Candidate resident Pss fell much less, by 1,452.5 and 680.5 KiB. The named heap plus anonymous Pss increased in both scenes. The environment setting reached 64.7% of readable experimental process observations.

**Match the libc variant before the next shared RELRO comparison.** The stock runtime used the performance build. Both earlier candidate transactions changed the active path to a regular default build. The previous disabled-versus-stock differences therefore combine a variant change, image processing, build differences and boot variability. Their individual contributions remain unverified.

## 1. Runtime identity

The aliases below identify objects. R02 is the active libc entry, R02-V its versioned stock target, R02-P the performance payload and R02-D the default payload. The counts are repeated mapping-header observations across all sweeps, including multiple segments per process.

| Evidence | Entry type and actual mapping | Interpretation |
| --- | --- | --- |
| Task 25 link proof, Task 27 baseline and Task 31 direct check | Relative symbolic link with 12 bytes of link text, resolving to the versioned regular file R02-V | The saved target-text digest and the live resolution agree. |
| Task 28 notes and Task 30 delivery report | Image R02-V matches the original R02-P build ID and differs from R02-D | Same build identity as the performance variant. The active file has a different name and size. |
| Task 27 stock, six sweeps | 1,929 R02-V lines | Only the versioned target was observed. |
| Task 27 candidate, six sweeps | 1,926 R02 lines | R02 became a regular file. Active digest matched the default payload. |
| Task 30 candidate, 18 sweeps | 5,760 R02 lines | Same transition. The parallel performance file had its own inode. |
| B01–B04 and V01, 30 stock sweeps | 9,600 R02-V lines | No candidate-style active path observed. |

The stock image target measured 1,429,552 bytes. Its matching original performance payload measured 1,852,896 bytes. The default measured 1,853,180 bytes. The third candidate measured 1,869,336 and 1,869,620 bytes respectively. Each variant grew by 16,440 bytes over its own original and the two candidate IDs differ. **Patch parity is unverified.** The available public Tizen glibc (tizen_base d319f41) spec at packaging/glibc.spec lines 87–88, 314–318 and 407–408 identifies a different release and build flow. The exact candidate spec, source and patch trees, variant configure and link logs, and ELF provenance are requested privately. Growth and a loader marker alone cannot establish parity.

Require a staged performance target with the original relative link text and canonical path. Check the package payload and post-install actions, preserve the stock type, ownership, modes and labels, then check the running target digest, build ID and mapped device/inode in fresh services before and after reboot. Reject a default regular file at the link path. Record both the link and target in the rollback inventory, including their separate upper-layer entries. Verify the restored link text, target identity, file inventory, package state and live mappings again. The private plan includes transaction and recovery checks.

## 2. Shared RELRO options

No Smack rule was added or edited. The preparation script, rule and service template are unexecuted review drafts. No shared RELRO installation or enabled measurement took place.

| Route | Approval required | Estimated effort | Real TV-D saving this week? | Production outlook |
| --- | --- | --- | --- | --- |
| A. Dedicated object for D01 | PM approval of the single grant, platform review and a separate device window | 2–4 engineering days plus an estimated 230–280 device minutes, assuming ready builds and fixtures | Conditional on the build, ordering and isolation gates. No verified result yet. | Limited to a trusted producer group and reviewed object policy. |
| B. Review the D01 and D02 trust boundary | Security and platform owners must decide whether mutual influence and address disclosure are acceptable | 0.5–1 day to prepare evidence, review duration unknown | No measurement from review alone | Determines whether a combined group is permissible. No decision assumed. |
| C. Privileged publication broker | Platform, security, service and loader review | 3–6 engineer-weeks for a prototype | No | Can separate publication authority from clients if identity, immutability and startup constraints are met. |

**Route A.** The [dedicated-label patch](../../../patches/shared_relro/0008-arm-dedicated-smack-cache-labels.patch) checks the protected parent, owner-only domain directory, dedicated object label, transmutation and read-only image label. The [ordinary-label change](../../../patches/shared_relro/0010-arm-same-label-cache.patch) must be excluded. The read-only policy check after C02 found the existing D02 access to the ordinary D01 label. No entry named the proposed object among 6,987 loaded lines. The effective access query returned denial for each of read, write, search, append and transmute for D02 and D01 on the proposed label. Both could search the planned parent label. Under the [Smack access and transmutation model](https://docs.kernel.org/admin-guide/LSM/Smack.html), the grant on the ordinary label does not automatically apply to a distinct label. Transmutation controls the label assigned at creation. Access after the proposed grant remains **unverified**. Repeat the rule comparison, effective decisions, actual label checks and isolated acceptance tests after separate approval. A new denial failure stops the trial.

The draft depends on verified policy readiness and ordering before the earliest consumer. Two [Task 30](../task30/README.md) consumers started before the system initialization target. A generic late service would miss them. Platform readiness and zone-launch dependencies remain unresolved. The trial must use matched performance builds, disable the selection on any failure, remove provisioning, discard volatile rules on reboot and verify the original policy and runtime.

**Route B.** A common Unix owner and an existing directional label permission do not establish mutual trust. Cache records would expose addresses and create a shared lifetime dependency for relocated data, including pointer tables. Equality at comparison time does not establish future immutability. The private questions ask who can publish, retain handles and receive mappings across credential changes and updates. No review was sent externally.

**Route C.** After policy and runtime storage initialization, a root broker would authenticate Unix socket peers through [kernel peer credentials and security context](https://man7.org/linux/man-pages/man7/unix.7.html). Check current domain eligibility independently. A producer would submit a sealed memory file. Validate provenance, identity, size, layout and [immutability seals](https://man7.org/linux/man-pages/man2/F_ADD_SEALS.2const.html), then create an independently sealed, root-owned copy. Passing a descriptor alone does not transfer ownership. Return read-only descriptors only to admitted clients. The loader needs a bounded, nonrecursive request, verification, ordinary relocation and byte comparisons before replacement. Timeouts or mismatches retain ordinary loading. A late mapping failure must restore valid contents or fail the load. Old mappings must retain immutable bytes through generation retirement.

## 3. Arena-limit experiment

TV-D retained the stock package and both registered runtime digests. Two temporary manager drop-ins set only the one-arena environment limit. No package or policy was installed. B01–B04 are [Task 29](../task29/README.md) controls and V01 is the [Task 30](../task30/README.md) restored boot. C01 and C02 are current stock controls, M01–M03 are experimental, and V02 is a new stock boot after an independent restoration reboot. One initial control attempt lost a command completion marker before the last playback sample. The controller closed playback and excluded that entire attempt. C01 started again from a fresh boot.

Each boot used three idle sweeps and three during the same hardware-decoded clip. The ordinary account launched and closed playback. The controller ran `sync` and wrote 3 to `/proc/sys/vm/drop_caches` before every new memory sweep, including the excluded attempt. The 30 historical sweeps had successful drop records. The reducer matched PID start ticks before and after each read and retained successful nonempty smaps. Every historical system Pss, assembly-excluded Pss and heap-plus-anonymous total matched the previous reduction.

### Identification and units

A candidate pair starts with a private writable anonymous mapping aligned to 1 MiB. An immediately contiguous private no-access anonymous reservation must follow it in the same aligned block. The entire pair must fit in 1 MiB. Both mappings must have zero inode and an empty or anonymous name. A low-address stack guard followed by writable pages does not meet the ordering. Custom allocators and adjacent unrelated mappings can match. Fully committed, split, merged or differently aligned subheaps can be missed. Multiple subheaps can serve one arena. No allocator-internal count was observed.

The alignment rationale comes from public Tizen glibc (tizen_base d319f41), malloc/malloc.c lines 949–957 and malloc/arena.c lines 28–36 and 55–64. The product's exact allocator internals remain unverified. Live allocations may move into the main heap. Candidate Pss is only a gross upper reference for those identified pages.

All memory values are KiB. Pss sums integer VMA fields. Less excludes assemblies. Heap is the named heap Pss proxy. HeapAnon adds named heap and anonymous Pss within each sweep. Count is the pair count. SubRss, SubPss and SubPD sum Rss, Pss and Private_Dirty across both mappings. Reserved counts only inaccessible tails. Span counts the entire paired virtual extent. These overlapping metrics must not be added. Virtual space is summed across processes and does not represent physical memory.

Each boot contributes a median of its three sweeps per scene. The group summaries show medians and minimum–maximum ranges of boot values. Stock pools eight boots. Current stock uses C01, C02 and V02 alone. V02 − C compares V02 with the median of C01 and C02. Independent medians need not add up.

### Idle

| Boot | Pss | Less | Assemblies | HeapAnon | Heap | Count | SubRss | SubPss | SubPD | Reserved | Span |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B01 | 396,236 | 390,176 | 6,060 | 60,804 | 32,400 | 260 | 9,256 | 9,080 | 8,636 | 220,300 | 264,376 |
| B02 | 401,525 | 393,390 | 8,135 | 64,021 | 34,228 | 284 | 10,344 | 9,941 | 9,084 | 238,664 | 290,816 |
| B03 | 395,773 | 392,761 | 3,012 | 63,404 | 34,180 | 283 | 8,220 | 7,908 | 7,260 | 241,952 | 289,792 |
| B04 | 402,998 | 395,466 | 7,532 | 63,625 | 34,472 | 276 | 9,756 | 9,409 | 8,756 | 234,360 | 282,624 |
| V01 | 400,486 | 392,536 | 7,950 | 62,108 | 33,884 | 275 | 8,216 | 8,132 | 7,468 | 232,904 | 281,600 |
| C01 | 400,682 | 393,462 | 7,220 | 60,880 | 32,560 | 283 | 9,704 | 9,660 | 9,080 | 239,576 | 287,800 |
| C02 | 396,316 | 393,336 | 2,980 | 63,732 | 34,324 | 298 | 11,116 | 10,920 | 10,360 | 251,920 | 303,672 |
| M01 | 395,238 | 391,346 | 3,892 | 64,509 | 38,776 | 107 | 4,588 | 4,281 | 3,880 | 87,864 | 109,568 |
| M02 | 395,800 | 392,164 | 3,636 | 64,816 | 37,084 | 128 | 9,528 | 9,064 | 8,608 | 98,400 | 127,240 |
| M03 | 384,313 | 381,497 | 2,816 | 62,036 | 36,252 | 118 | 8,072 | 7,792 | 7,412 | 90,960 | 117,996 |
| V02 | 396,044 | 388,724 | 7,320 | 60,596 | 32,204 | 280 | 9,232 | 9,036 | 8,300 | 237,652 | 286,720 |

| Metric | Stock (8) | Limit (3) | Limit − stock | Limit − current stock | V02 − C |
| --- | --- | --- | --- | --- | --- |
| Pss | 398,401 (395,773–402,998) | 395,238 (384,313–395,800) | -3,163 | -1,078 | -2,455 |
| Less | 393,048.5 (388,724–395,466) | 391,346 (381,497–392,164) | -1,702.5 | -1,990 | -4,675 |
| Assemblies | 7,270 (2,980–8,135) | 3,636 (2,816–3,892) | -3,634 | -3,584 | +2,220 |
| HeapAnon | 62,756 (60,596–64,021) | 64,509 (62,036–64,816) | +1,753 | +3,629 | -1,710 |
| Heap | 34,032 (32,204–34,472) | 37,084 (36,252–38,776) | +3,052 | +4,524 | -1,238 |
| Count | 281.5 (260–298) | 118 (107–128) | -163.5 | -165 | -10.5 |
| SubRss | 9,480 (8,216–11,116) | 8,072 (4,588–9,528) | -1,408 | -1,632 | -1,178 |
| SubPss | 9,244.5 (7,908–10,920) | 7,792 (4,281–9,064) | -1,452.5 | -1,868 | -1,254 |
| SubPD | 8,696 (7,260–10,360) | 7,412 (3,880–8,608) | -1,284 | -1,668 | -1,420 |
| Reserved | 238,158 (220,300–251,920) | 90,960 (87,864–98,400) | -147,198 | -148,616 | -8,096 |
| Span | 287,260 (264,376–303,672) | 117,996 (109,568–127,240) | -169,264 | -169,804 | -9,016 |

### Playback

| Boot | Pss | Less | Assemblies | HeapAnon | Heap | Count | SubRss | SubPss | SubPD | Reserved | Span |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B01 | 452,730 | 446,670 | 6,060 | 104,560 | 69,916 | 262 | 10,756 | 10,580 | 10,128 | 221,444 | 266,424 |
| B02 | 455,318 | 447,183 | 8,135 | 103,157 | 51,756 | 297 | 24,128 | 23,725 | 22,792 | 237,356 | 304,128 |
| B03 | 450,090 | 447,078 | 3,012 | 104,256 | 51,712 | 303 | 24,444 | 24,140 | 23,352 | 244,608 | 310,272 |
| B04 | 456,865 | 449,333 | 7,532 | 103,397 | 51,988 | 293 | 24,380 | 24,033 | 23,356 | 235,084 | 300,032 |
| V01 | 454,778 | 446,828 | 7,950 | 104,000 | 51,456 | 294 | 25,492 | 25,408 | 24,628 | 232,936 | 301,056 |
| C01 | 455,931 | 448,711 | 7,220 | 101,760 | 51,212 | 300 | 25,772 | 25,728 | 25,080 | 239,344 | 305,208 |
| C02 | 451,247 | 448,267 | 2,980 | 102,984 | 52,380 | 308 | 21,760 | 21,564 | 20,784 | 251,556 | 313,912 |
| M01 | 449,925 | 446,033 | 3,892 | 105,845 | 56,832 | 129 | 19,052 | 18,745 | 18,180 | 93,796 | 132,096 |
| M02 | 451,293 | 447,657 | 3,636 | 107,336 | 56,112 | 153 | 26,484 | 26,020 | 25,472 | 104,360 | 152,840 |
| M03 | 445,892 | 443,076 | 2,816 | 104,432 | 55,496 | 140 | 23,648 | 23,368 | 22,844 | 96,112 | 140,524 |
| V02 | 452,633 | 445,313 | 7,320 | 102,536 | 51,200 | 294 | 24,260 | 24,064 | 23,256 | 236,940 | 301,056 |

| Metric | Stock (8) | Limit (3) | Limit − stock | Limit − current stock | V02 − C |
| --- | --- | --- | --- | --- | --- |
| Pss | 453,754 (450,090–456,865) | 449,925 (445,892–451,293) | -3,829 | -2,708 | -956 |
| Less | 447,130.5 (445,313–449,333) | 446,033 (443,076–447,657) | -1,097.5 | -2,234 | -3,176 |
| Assemblies | 7,270 (2,980–8,135) | 3,636 (2,816–3,892) | -3,634 | -3,584 | +2,220 |
| HeapAnon | 103,277 (101,760–104,560) | 105,845 (104,432–107,336) | +2,568 | +3,309 | +164 |
| Heap | 51,734 (51,200–69,916) | 56,112 (55,496–56,832) | +4,378 | +4,900 | -596 |
| Count | 295.5 (262–308) | 140 (129–153) | -155.5 | -160 | -10 |
| SubRss | 24,320 (10,756–25,772) | 23,648 (19,052–26,484) | -672 | -612 | +494 |
| SubPss | 24,048.5 (10,580–25,728) | 23,368 (18,745–26,020) | -680.5 | -696 | +418 |
| SubPD | 23,304 (10,128–25,080) | 22,844 (18,180–25,472) | -460 | -412 | +324 |
| Reserved | 237,148 (221,444–251,556) | 96,112 (93,796–104,360) | -141,036 | -143,232 | -8,510 |
| Span | 302,592 (266,424–313,912) | 140,524 (132,096–152,840) | -162,068 | -164,684 | -8,504 |

### Interpretation

The experiment reduced system Pss by 3,163 KiB idle and 3,829 KiB playing relative to the pooled stock medians. Assembly Pss alone was 3,634 KiB lower in both scenes. The assembly-excluded differences were −1,702.5 and −1,097.5 KiB. By comparison, V02 drifted −4,675 and −3,176 KiB from the two new controls after excluding assemblies. The experiment ran in one block with partial coverage. A causal physical-memory saving of this size remains unverified.

The virtual reservation ranges separated in both scenes. The corresponding candidate Pss reductions were only 1,452.5 and 680.5 KiB. Named heap Pss rose by 3,052 and 4,378 KiB. HeapAnon rose by 1,753 and 2,568 KiB. This is consistent with some redistribution. No page-by-page migration was observed. M03 had the lowest idle Pss and M01 the lowest idle candidate Pss. Neither alone describes the treatment.

## 4. Coverage and processes

An observation is one stable PID in one sweep. Repeated observations are counted separately. The device compared complete NUL-delimited entries in the [initial process environment](https://man7.org/linux/man-pages/man5/proc_pid_environ.5.html) against the requested setting. Only match status was recorded. A match cannot prove that the allocator used it or that the variable remained in the process after startup. A compiled change could reach additional processes.

The experimental boots supplied 1,239 matches and 676 absences in 1,915 observations. There were no environment read errors among the scored processes. The final three columns of the first table are cumulative pair counts across observations, split by match status. The last table lists every group with at least one absence. Its boot columns count absent observations and its last three columns summarize individual absent observations. The private ledger retains every PID, start time and pair count.

| Boot | Match | Readable | % | Absent | Errors | Pairs match | Pairs absent | Pairs error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C01 | 0 | 636 | 0 | 636 | 0 | 0 | 1,748 | 0 |
| C02 | 0 | 636 | 0 | 636 | 0 | 0 | 1,820 | 0 |
| M01 | 411 | 636 | 64.6 | 225 | 0 | 242 | 465 | 0 |
| M02 | 417 | 643 | 64.9 | 226 | 0 | 243 | 600 | 0 |
| M03 | 411 | 636 | 64.6 | 225 | 0 | 250 | 525 | 0 |
| V02 | 0 | 636 | 0 | 636 | 0 | 0 | 1,722 | 0 |

| Boot | Sweep | Match | Readable | Errors | % |
| --- | --- | --- | --- | --- | --- |
| M01 | idle1 | 70 | 107 | 0 | 65.4 |
| M01 | idle2 | 69 | 106 | 0 | 65.1 |
| M01 | idle3 | 68 | 105 | 0 | 64.8 |
| M01 | play60 | 68 | 106 | 0 | 64.2 |
| M01 | play300 | 68 | 106 | 0 | 64.2 |
| M01 | play600 | 68 | 106 | 0 | 64.2 |
| M02 | idle1 | 71 | 108 | 0 | 65.7 |
| M02 | idle2 | 70 | 107 | 0 | 65.4 |
| M02 | idle3 | 69 | 106 | 0 | 65.1 |
| M02 | play60 | 69 | 107 | 0 | 64.5 |
| M02 | play300 | 69 | 108 | 0 | 63.9 |
| M02 | play600 | 69 | 107 | 0 | 64.5 |
| M03 | idle1 | 70 | 107 | 0 | 65.4 |
| M03 | idle2 | 69 | 106 | 0 | 65.1 |
| M03 | idle3 | 68 | 105 | 0 | 64.8 |
| M03 | play60 | 68 | 106 | 0 | 64.2 |
| M03 | play300 | 68 | 106 | 0 | 64.2 |
| M03 | play600 | 68 | 106 | 0 | 64.2 |

| Group | Match | M01 | M02 | M03 | Min pairs | Max pairs | Max SubPss |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G001 | no | 6 | 6 | 6 | 2 | 4 | 8 |
| G003 | no | 6 | 6 | 6 | 3 | 10 | 4,392 |
| G011 | no | 6 | 6 | 6 | 1 | 1 | 0 |
| G017 | no | 6 | 6 | 6 | 2 | 5 | 0 |
| G018 | no | 6 | 6 | 6 | 4 | 5 | 264 |
| G021 | no | 6 | 6 | 6 | 2 | 2 | 0 |
| G022 | no | 6 | 6 | 6 | 2 | 3 | 304 |
| G024 | no | 6 | 6 | 6 | 2 | 3 | 0 |
| G026 | no | 6 | 6 | 6 | 4 | 4 | 16 |
| G029 | no | 6 | 6 | 6 | 3 | 4 | 260 |
| G030 | no | 6 | 6 | 6 | 1 | 4 | 60 |
| G032 | no | 6 | 6 | 6 | 1 | 1 | 404 |
| G034 | no | 12 | 12 | 12 | 3 | 7 | 46 |
| G036 | no | 6 | 6 | 6 | 4 | 6 | 128 |
| G038 | no | 6 | 6 | 6 | 0 | 2 | 0 |
| G040 | no | 6 | 6 | 6 | 4 | 5 | 832 |
| G044 | no | 6 | 6 | 6 | 0 | 1 | 0 |
| G046 | no | 6 | 6 | 6 | 2 | 3 | 8 |
| G047 | no | 6 | 6 | 6 | 0 | 0 | 0 |
| G048 | no | 6 | 6 | 6 | 0 | 0 | 0 |
| G051 | no | 6 | 6 | 6 | 2 | 4 | 0 |
| G054 | no | 6 | 6 | 6 | 1 | 4 | 32 |
| G057 | no | 6 | 6 | 6 | 5 | 5 | 460 |
| G058 | no | 6 | 6 | 6 | 0 | 0 | 0 |
| G071 | no | 6 | 6 | 6 | 1 | 2 | 180 |
| G076 | no | 6 | 6 | 6 | 0 | 0 | 0 |
| G077 | no | 0 | 1 | 0 | 0 | 0 | 0 |
| G079 | no | 6 | 6 | 6 | 3 | 3 | 32 |
| G082 | no | 6 | 6 | 6 | 0 | 0 | 0 |
| G083 | no | 6 | 6 | 6 | 4 | 4 | 120 |
| G085 | no | 6 | 6 | 6 | 0 | 0 | 0 |
| G087 | no | 6 | 6 | 6 | 2 | 2 | 8 |
| G091 | no | 6 | 6 | 6 | 0 | 1 | 32 |
| G098 | no | 6 | 6 | 6 | 0 | 0 | 0 |
| G100 | no | 3 | 3 | 3 | 4 | 4 | 180 |
| G101 | no | 6 | 6 | 6 | 0 | 2 | 4 |
| G107 | no | 6 | 6 | 6 | 2 | 5 | 1,100 |
| G108 | no | 6 | 6 | 6 | 0 | 0 | 0 |

G052, the media service, matched in all nine experimental playback observations yet had 18–21 candidate pairs. G100, the player, did not match. G034, the group accounting for the assembly shift, also lacked the setting. Its 4,348.5 KiB Pss reduction in each scene cannot be attributed directly to an inherited limit. This is a material limitation of the simulation.

### Historical top 20 by candidate Pss

G identifiers are local to Task 31. A group combines instances with the same process name and executable path within a sweep. An absent sweep contributes zero to a group total. Each ranked group must occur in at least two of three sweeps on every compared boot for its scene. This avoids equating a service disappearing for an entire boot with a memory saving. The historical tables use only B01–B04 and V01. They rank the median of the five within-boot medians. Per-PID metrics and the complete group list are retained privately.

### Historical idle candidates

| Group | Count | SubRss | SubPss | SubPD | Reserved | Span |
| --- | --- | --- | --- | --- | --- | --- |
| G003 | 6 | 2,940 | 2,852 | 2,852 | 1,660 | 6,144 |
| G040 | 5 | 1,048 | 1,048 | 996 | 2,980 | 5,120 |
| G107 | 3 | 904 | 717 | 716 | 2,284 | 3,072 |
| G057 | 5 | 444 | 444 | 296 | 3,668 | 5,120 |
| G037 | 4 | 416 | 416 | 360 | 3,192 | 4,096 |
| G032 | 1 | 400 | 400 | 400 | 624 | 1,024 |
| G093 | 3 | 368 | 368 | 188 | 1,784 | 3,072 |
| G069 | 3 | 276 | 276 | 276 | 2,036 | 3,072 |
| G018 | 5 | 236 | 236 | 228 | 4,428 | 5,120 |
| G068 | 3 | 196 | 196 | 196 | 2,612 | 3,072 |
| G022 | 2 | 188 | 188 | 172 | 1,152 | 2,048 |
| G041 | 3 | 160 | 160 | 160 | 2,616 | 3,072 |
| G015 | 4 | 136 | 136 | 136 | 3,404 | 4,096 |
| G025 | 4 | 112 | 112 | 48 | 3,568 | 4,096 |
| G083 | 4 | 108 | 108 | 100 | 3,548 | 4,096 |
| G056 | 3 | 104 | 104 | 104 | 2,676 | 3,072 |
| G002 | 2 | 84 | 84 | 84 | 1,784 | 2,048 |
| G072 | 2 | 84 | 84 | 68 | 1,336 | 2,048 |
| G059 | 5 | 76 | 76 | 56 | 4,460 | 5,120 |
| G080 | 4 | 72 | 72 | 68 | 3,568 | 4,096 |

### Historical playback candidates

| Group | Count | SubRss | SubPss | SubPD | Reserved | Span |
| --- | --- | --- | --- | --- | --- | --- |
| G052 | 18 | 14,020 | 14,020 | 14,020 | 2,116 | 18,432 |
| G003 | 6 | 2,980 | 2,860 | 2,860 | 1,660 | 6,144 |
| G040 | 5 | 1,112 | 1,112 | 1,036 | 2,980 | 5,120 |
| G107 | 3 | 904 | 717 | 716 | 2,284 | 3,072 |
| G093 | 3 | 572 | 572 | 440 | 1,784 | 3,072 |
| G057 | 5 | 444 | 444 | 296 | 3,668 | 5,120 |
| G037 | 4 | 416 | 416 | 360 | 3,192 | 4,096 |
| G032 | 1 | 400 | 400 | 400 | 620 | 1,024 |
| G025 | 4 | 320 | 320 | 172 | 3,568 | 4,096 |
| G022 | 2 | 280 | 280 | 268 | 1,152 | 2,048 |
| G069 | 3 | 276 | 276 | 276 | 2,036 | 3,072 |
| G018 | 5 | 240 | 240 | 232 | 4,428 | 5,120 |
| G068 | 3 | 196 | 196 | 196 | 2,612 | 3,072 |
| G041 | 3 | 164 | 164 | 164 | 2,616 | 3,072 |
| G015 | 4 | 140 | 140 | 140 | 3,404 | 4,096 |
| G083 | 4 | 108 | 108 | 100 | 3,548 | 4,096 |
| G036 | 5 | 104 | 104 | 104 | 4,340 | 5,120 |
| G056 | 3 | 92 | 92 | 92 | 2,676 | 3,072 |
| G105 | 3 | 88 | 88 | 84 | 2,676 | 3,072 |
| G002 | 2 | 84 | 84 | 84 | 1,784 | 2,048 |

## 5. Largest process-group changes

The following rankings compare the eight stock and three experimental boots using the same group and presence rules. They show up to 20 changes in each direction. Δ means limit minus stock. The heap column shows the named mapping and cannot identify all main-arena allocations. Group medians do not sum to the system median.

### Idle

103 groups qualified for comparison. 53 had a larger named heap. The five largest heap increases (KiB) were G093 (+900), G072 (+644), G013 (+306), G068 (+220), G041 (+182).

**Increases**

| Group | Stock | Limit | Δ Pss | Δ Heap | Δ Anonymous | Δ SubPss | Δ Count |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G069 | 1,989.5 | 2,728 | +738.5 | +4 | +2 | 0 | 0 |
| G091 | 8,211 | 8,778 | +567 | -26 | +256 | -10 | -1 |
| G015 | 6,296.5 | 6,760 | +463.5 | +82 | -84 | -106 | -4.5 |
| G079 | 3,768 | 3,982 | +214 | 0 | +62 | 0 | 0 |
| G086 | 731 | 791 | +60 | +60 | 0 | 0 | 0 |
| G006 | 3,330.5 | 3,367 | +36.5 | +36 | -18 | -16 | -3.5 |
| G062 | 1,263 | 1,299 | +36 | +18 | 0 | 0 | -2 |
| G107 | 45,693.5 | 45,729 | +35.5 | -22 | +438 | +427.5 | +2 |
| G030 | 4,354 | 4,382 | +28 | -8 | +10 | +10 | -1 |
| G005 | 4,086.5 | 4,111 | +24.5 | +44 | -12 | -16 | -3 |
| G092 | 3,770.5 | 3,795 | +24.5 | +102 | -54 | -52 | -5 |
| G016 | 5,146 | 5,164 | +18 | +32 | -12 | -12 | -4 |
| G010 | 5,198 | 5,214 | +16 | +6 | 0 | -18 | 0 |
| G063 | 2,085 | 2,100 | +15 | +44 | -20 | -16 | -4 |
| G043 | 1,941.5 | 1,954 | +12.5 | +44 | -32 | -16 | -2 |
| G059 | 2,930 | 2,941 | +11 | +134 | -106 | -76 | -5 |
| G051 | 2,391 | 2,400 | +9 | +4 | 0 | 0 | +1 |
| G064 | 2,743 | 2,751 | +8 | +88 | -72 | -28 | -5.5 |
| G026 | 2,333.5 | 2,341 | +7.5 | -4 | -4 | -4 | 0 |
| G057 | 1,513.5 | 1,520 | +6.5 | 0 | +6 | +6 | 0 |

**Decreases**

| Group | Stock | Limit | Δ Pss | Δ Heap | Δ Anonymous | Δ SubPss | Δ Count |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G034 | 23,418.5 | 19,070 | -4,348.5 | -8 | -776 | -8 | +1 |
| G093 | 15,779.5 | 14,692 | -1,087.5 | +900 | -680 | -336 | -3.5 |
| G075 | 6,383.5 | 5,928 | -455.5 | -296 | -96 | -20 | -4 |
| G041 | 11,918.5 | 11,568 | -350.5 | +182 | -190 | -148 | -2 |
| G085 | 4,084 | 3,738 | -346 | -314 | -20 | 0 | 0 |
| G078 | 3,370 | 3,121 | -249 | +6 | -86 | -46 | -4 |
| G072 | 4,450 | 4,274 | -176 | +644 | -60 | -26 | -2 |
| G056 | 2,640 | 2,520 | -120 | +148 | -172 | -106 | -3 |
| G040 | 16,996.5 | 16,893 | -103.5 | -8 | +262 | -564 | -1 |
| G068 | 1,977 | 1,886 | -91 | +220 | -202 | -200 | -4 |
| G066 | 1,733.5 | 1,678 | -55.5 | +40 | -72 | -60 | -4 |
| G023 | 3,932 | 3,885 | -47 | +100 | -50 | -50 | -2 |
| G003 | 45,739.5 | 45,693 | -46.5 | +138 | +74 | +892 | +2 |
| G088 | 2,846 | 2,801 | -45 | +50 | -70 | -60 | -3 |
| G002 | 4,172.5 | 4,134 | -38.5 | +156 | -56 | -56 | -2 |
| G020 | 8,151 | 8,113 | -38 | +78 | -48 | -44 | -3 |
| G061 | 2,626.5 | 2,590 | -36.5 | +20 | -48 | -48 | -3 |
| G036 | 17,652 | 17,622 | -30 | +4 | -8 | -2 | +0.5 |
| G095 | 1,705.5 | 1,678 | -27.5 | +48 | -74 | -74 | -6 |
| G103 | 3,828.5 | 3,801 | -27.5 | +68 | -66 | -52 | -3.5 |

### Playback

103 groups qualified for comparison. 54 had a larger named heap. The five largest heap increases (KiB) were G093 (+1,404), G072 (+656), G013 (+296), G041 (+224), G068 (+212).

**Increases**

| Group | Stock | Limit | Δ Pss | Δ Heap | Δ Anonymous | Δ SubPss | Δ Count |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G069 | 1,972.5 | 2,712 | +739.5 | +2 | +62 | +4 | 0 |
| G091 | 8,264 | 8,871 | +607 | +4 | +244 | -22 | -1 |
| G015 | 7,466 | 7,763 | +297 | +94 | -118 | -118 | -4.5 |
| G079 | 3,772 | 3,986 | +214 | 0 | +62 | 0 | 0 |
| G035 | 3,855 | 4,011 | +156 | +180 | -20 | -4 | -3.5 |
| G052 | 35,495 | 35,575 | +80 | -4 | +860 | +798 | +1 |
| G086 | 731 | 791 | +60 | +60 | 0 | 0 | 0 |
| G107 | 45,471 | 45,508 | +37 | -22 | +438 | +427.5 | +2 |
| G062 | 1,260 | 1,295 | +35 | +18 | 0 | 0 | -2 |
| G046 | 9,308.5 | 9,338 | +29.5 | +30 | 0 | 0 | 0 |
| G005 | 4,063 | 4,090 | +27 | +44 | -12 | -16 | -3 |
| G030 | 4,369.5 | 4,393 | +23.5 | -14 | +10 | +10 | -1 |
| G055 | 2,387 | 2,403 | +16 | +46 | -24 | -24 | -5 |
| G063 | 2,053 | 2,067 | +14 | +44 | -20 | -16 | -4 |
| G043 | 1,952 | 1,965 | +13 | +44 | -32 | -16 | -2 |
| G059 | 2,927 | 2,939 | +12 | +134 | -106 | -76 | -5 |
| G102 | 1,689.5 | 1,700 | +10.5 | +52 | -36 | -6 | -3 |
| G100 | 22,622 | 22,632 | +10 | -10 | +42 | +86 | +1 |
| G051 | 2,386.5 | 2,396 | +9.5 | +4 | 0 | 0 | +1 |
| G006 | 3,512 | 3,520 | +8 | +86 | -38 | -38 | -3.5 |

**Decreases**

| Group | Stock | Limit | Δ Pss | Δ Heap | Δ Anonymous | Δ SubPss | Δ Count |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G034 | 23,282.5 | 18,934 | -4,348.5 | -8 | -776 | -8 | +1 |
| G093 | 16,162.5 | 15,343 | -819.5 | +1,404 | -808 | -506 | -3.5 |
| G041 | 11,954 | 11,586 | -368 | +224 | -182 | -136 | -2 |
| G078 | 3,607.5 | 3,365 | -242.5 | +28 | -84 | -60 | -4 |
| G072 | 4,452.5 | 4,279 | -173.5 | +656 | -60 | -26 | -2 |
| G075 | 6,878 | 6,734 | -144 | -50 | -72 | -28 | -4 |
| G056 | 2,848 | 2,734 | -114 | +144 | -162 | -102 | -3 |
| G040 | 17,629.5 | 17,520 | -109.5 | -26 | +214 | -510 | -1 |
| G068 | 2,006 | 1,905 | -101 | +212 | -202 | -200 | -4 |
| G066 | 1,730 | 1,675 | -55 | +40 | -72 | -60 | -4 |
| G088 | 3,057.5 | 3,013 | -44.5 | +54 | -74 | -64 | -3 |
| G022 | 2,525 | 2,485 | -40 | +20 | -46 | -28 | +1 |
| G020 | 8,144.5 | 8,106 | -38.5 | +78 | -48 | -44 | -3 |
| G002 | 4,149 | 4,111 | -38 | +156 | -56 | -56 | -2 |
| G061 | 2,630 | 2,593 | -37 | +20 | -50 | -50 | -3 |
| G105 | 1,450.5 | 1,417 | -33.5 | +54 | -82 | -84 | -3 |
| G013 | 8,552.5 | 8,522 | -30.5 | +296 | -6 | 0 | 0 |
| G095 | 1,703 | 1,675 | -28 | +48 | -74 | -74 | -6 |
| G089 | 634 | 610 | -24 | 0 | -12 | 0 | 0 |
| G103 | 3,829 | 3,806 | -23 | +76 | -70 | -56 | -3.5 |

## 6. Playback CPU and service checks

Only the six current boots have synchronized CPU counters. The primary comparison uses the common interval immediately before the +60 and +600 sweeps. The media PID and start ticks matched at both endpoints. System busy time sums user, nice, system, IRQ, soft IRQ and steal from [the aggregate CPU line](https://man7.org/linux/man-pages/man5/proc_stat.5.html), without double counting guest time. Media time sums user and system ticks. Both use the device-reported 250 ticks per second. The capture activity itself contributes to system busy time.

| Boot | Wall | Busy | Media |
| --- | --- | --- | --- |
| C01 | 540 | 476.6 | 83.5 |
| C02 | 540 | 535.9 | 80.2 |
| M01 | 540 | 427.3 | 78.7 |
| M02 | 540 | 493.7 | 75.8 |
| M03 | 540 | 486 | 75.1 |
| V02 | 540 | 480 | 79.4 |

Over approximately 540 wall seconds, system busy time rose from a median of 480.0 to 486.0 CPU seconds. Media CPU fell from 80.2 to 75.8 seconds. The wider observation below starts at the first confirmed stream event poll and ends near EOS. From, To and EOS are seconds from STREAMON. Busy and Media are measured CPU seconds. The last columns scale each result to 600 wall seconds. The second table gives median and range, with differences calculated before rounding.

| Boot | From | To | EOS | Busy | Media | Busy / 600 | Media / 600 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C01 | 16.25 | 629.13 | 630.30 | 574.92 | 95.22 | 562.83 | 93.22 |
| C02 | 4.84 | 629.13 | 630.33 | 645.96 | 92.46 | 620.82 | 88.86 |
| M01 | 4.77 | 629.12 | 630.39 | 528.06 | 91.19 | 507.47 | 87.64 |
| M02 | 16.64 | 629.12 | 630.36 | 584.76 | 86.00 | 572.84 | 84.25 |
| M03 | 4.75 | 629.12 | 630.33 | 585.05 | 86.64 | 562.21 | 83.26 |
| V02 | 5.30 | 629.12 | 630.34 | 590.97 | 92.32 | 568.41 | 88.79 |

| CPU seconds | Stock (3) | Limit (3) | Δ |
| --- | --- | --- | --- |
| busy | 591 (574.9–646) | 584.8 (528.1–585) | -6.22 |
| media | 92.5 (92.3–95.2) | 86.6 (86–91.2) | -5.82 |
| sysnorm | 568.4 (562.8–620.8) | 562.2 (507.5–572.8) | -6.19 |
| medianorm | 88.9 (88.8–93.2) | 84.3 (83.3–87.6) | -4.61 |

The scaled system comparison changes sign across the two windows. Across the wider windows the total counter rate ranged from 903 to 940 ticks per second across all cores. The cause of this variation is unverified. No fixed core-count denominator was imposed. The small series cannot establish a CPU benefit, contention cost or tail-latency guarantee. In particular, neither interval captures the entire launch and teardown.

### Sweep timing and functional checks

Idle times are seconds since boot. Playback times are seconds since the hardware decoder event in the media process.

| Boot | Idle 1 | Idle 2 | Idle 3 | +60 | +300 | +600 |
| --- | --- | --- | --- | --- | --- | --- |
| C01 | 481.68 | 530.91 | 580.82 | 60.29 | 300.32 | 600.34 |
| C02 | 481.52 | 530.99 | 580.73 | 60.28 | 300.35 | 600.34 |
| M01 | 481.54 | 530.75 | 580.78 | 60.31 | 300.37 | 600.34 |
| M02 | 481.53 | 530.72 | 580.87 | 60.29 | 300.33 | 600.33 |
| M03 | 481.57 | 530.79 | 580.70 | 60.29 | 300.35 | 600.37 |
| V02 | 481.65 | 530.86 | 580.98 | 60.32 | 300.32 | 600.35 |

All six scored boots reached video-sink EOS within 630.3 ± 2 seconds. Each boot reproduced the [Task 29 service sets](../task29/README.md#services-and-crash-observations) at all checkpoints. S02 and S03 remained running. S01 was inactive at boot, running during playback and in the known failed state after normal close. F01–F05 were present at boot, F06 joined during playback and F07 after close. All four visible dump directories had zero files in each of the four checks per boot. Locations inaccessible to the ordinary account remain unverified.

## 7. Decision and restoration

Before considering a global default, compare matched automatic, one-arena and moderate-cap builds under multi-threaded media allocation, web workloads, managed applications and concurrent startup. Instrument actual arena selection, high-percentile allocation and lock waits, priority inversion, frame and audio deadlines, CPU and address-space headroom. Confirm an automatic-mode rollback with the runtime owner.

Public Tizen glibc (tizen_base d319f41) takes the ordinary private lock path in malloc/arena.c:136, sysdeps/nptl/libc-lockP.h:112 and nptl/lowlevellock.c:25–34. This path provides no priority inheritance. The minimum explicit value in elf/dl-tunables.list:58–62 is one, and elf/dl-tunables.c:111–115 rejects out-of-range input. The automatic path in malloc/arena.c:828–841 uses zero internally. If the compiled default becomes one while those checks remain, setting zero in the environment will not restore automatic mode. Exact product behavior is unverified.

Both temporary files and their new directories were removed through the merged view. The upper parent was absent before writing and retained its recorded inode. The checks found no children, whiteout or opaque marker. One approved empty-directory removal succeeded, followed immediately by reboot. The merged directory type, permissions, owner, Smack output and visible attributes matched the prior records, as did the complete 25-entry upper inventory under the configuration root and the two original manager file digests. They matched again after the drift boot. This device-specific result does not establish support for [live backing-layer changes](https://docs.kernel.org/filesystems/overlayfs.html#changes-to-underlying-filesystems).

The initial recovery check and final drift check found no occurrence of the variable with any value in readable environments. The final numeric-PID audit counted 105 readable environments and 216 kernel threads, with no other unreadable PID. The clip was removed. Stock version and both runtime digests were confirmed, normal UID 5001 was verified, and the target was disconnected under the project locks. Recovery began about 136 minutes into the 240-minute window. Release took place at about 161 minutes. No other device participated.
