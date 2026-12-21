# Task 38 · Paired shared RELRO measurements on TV-D

**All three pairs completed.** Across seven service leaders, the two selected libraries accounted for 1,732 KiB of RELRO private dirty memory with selection off and 4 KiB with selection on. The 1,728 KiB reduction repeated in every idle and playback sample. Charging the full 268 KiB cache once gives an **estimated 1,464 KiB net reduction** for this subset, 99.5% of its 1,472 KiB ceiling. System Pss moved in both directions. A system-wide physical memory saving remains unverified.

U09 stayed out of every restart list following [Task 37](../task37/README.md). X01 remained inactive in all recorded checks. TV-D returned to stock and passed the final playback and inventory checks.

## S0 · Entry and installation

- Both hardware identifiers matched on all nine connections. The two stock packages, runtime digests, relative link and versioned performance target, 314 inventory entries and 39 absences matched the reference. The package listing arrived in a different order. Comparing the sorted package identities resolved the discrepancy before installation. Both package verification outputs matched the reference byte for byte.
- The on-device delivery check passed 26 of 26 entries. The approved fourth build matched the release report, patches 0001–0009, loader configuration marker 1 and three empty section differences. The payload stayed on the device.
- The media clip followed the [Task 37 procedure](../task37/README.md) with the same source, ordinary user and destination. Its digest matched. Placement added just the clip to the media directory and left the 84-entry root upper inventory intact. The owner, mode and label matched the placement baseline before all nine playbacks.
- A01 had a retained hard link and a separate backup. Rescue libraries and the original interactive shell were ready before the two-package upgrade. A fresh UID 5001 shell listed the root directory after the transaction and again after layout restoration. The relative link, versioned performance target, digests, build IDs, ownership, modes and labels passed. Policy contents and file digests matched stock.
- After reboot, PID 1 and both resident controls mapped the candidate loader and libc by device and inode. The first playback reached sink EOS with F3 and no dump.

## E′ · Restart qualification

A separate boot used the candidate with no selection file, test rule or cache directory. At approximately 420 s uptime the driver checked the service set and began the following sequence. Every unit reached active with a new main PID within 30 s and retained its expected library set. A second check after the last restart confirmed all seven. The qualification sweep began 91.72 s after the last active observation. Playback preparation began at about +160 s.

The L1253 and L1252 columns count private dirty pages in each main process. A dash means the library was absent. Times include polling from the restart request to the first active observation with a new PID.

| Order | L1253 pages | L1252 pages | E′ seconds | A seconds, boots 1 / 2 / 3 | B seconds, boots 1 / 2 / 3 |
| --- | --- | --- | --- | --- | --- |
| U01 | 43 | 22 | 0.21 | 0.22 / 0.22 / 0.31 | 0.20 / 0.23 / 0.22 |
| U06 | 43 | 22 | 0.20 | 0.26 / 0.22 / 0.26 | 0.26 / 0.26 / 0.23 |
| U07 | 43 | 22 | 0.71 | 0.71 / 0.72 / 0.81 | 0.73 / 0.73 / 0.74 |
| U10 | 43 | 22 | 1.19 | 0.68 / 0.73 / 1.22 | 0.69 / 0.84 / 0.71 |
| U11 | 43 | 22 | 0.24 | 0.22 / 0.21 / 0.24 | 0.22 / 0.24 / 0.22 |
| U14 | 43 | — | 0.24 | 0.24 / 0.23 / 0.26 | 0.22 / 0.22 / 0.22 |
| U17 | 43 | 22 | 24.09 | 25.01 / 24.48 / 24.67 | 24.36 / 24.05 / 24.68 |

| Library | Leaders | Private pages per leader | A private dirty (KiB) | Retain one copy (KiB) | Subset ceiling (KiB) |
| --- | --- | --- | --- | --- | --- |
| L1253 | 7 | 43 | 1,204 | 172 | 1,032 |
| L1252 | 6 | 22 | 528 | 88 | 440 |
| Combined | 7 distinct | — | 1,732 | 260 | 1,472 |

Each ceiling is 4 KiB × private pages per leader × (mapping leaders − 1). U14 maps only L1253. All 49 restart checks across qualification and six measurement states passed. No restarted unit failed, X01 stayed absent from the failure sets, the transport remained usable and no new dump appeared.

## S3 · Three paired boots

State A had no selection file. State B selected only L1253 and L1252. Both states used the same seven restarts in the order above. The first state started at approximately 429–430 s uptime after the checks at 420 s. The order was A → B, B → A, A → B. The boot identifier stayed constant across each pair and differed across pairs.

The PM's vendor-source review and the synthetic isolation results in [Task 36](../task36/README.md) supplied the approved test boundary. The special-label decisions for Web and Hat were accepted under that review. The isolation matrix was carried forward. The process scan ran before preparation and again immediately before every rule load. Neither scan found Hat, Web, Star, Huh or C01 on a live process. Exited PIDs are listed separately.

| Boot | Order | PIDs enumerated immediately before load | Exited during scan | Prohibited labels seen | Rules before → after | Deletions | Policy file digests |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | A → B | 329 | 3 | 0 | 6,987 → 6,988 | 0 | Unchanged |
| 2 | B → A | 328 | 0 | 0 | 6,987 → 6,988 | 0 | Unchanged |
| 3 | A → B | 327 | 1 | 0 | 6,987 → 6,988 | 0 | Unchanged |

The sole addition was L01 → C01 `rwxat`. Both states used the same volatile layout. The root-owned staging and published parents used modes 0700 and 0711 respectively with the floor label. The account-owned D01 directory used 0700, C01 and transmute. Selection was absent for A, including after B on boot 2. The two images and records persisted during that second A, but none of its seven new leaders mapped them. The other two A states had empty caches. Each pair ended with selection and cache removal and a reboot to clear the runtime rule.

### Measurement basis

All 37 memory sweeps, including E′, had a successful `sync` and `echo 3 > /proc/sys/vm/drop_caches` receipt immediately before collection. The six states each contributed three idle and three playback sweeps. Idle offsets from the last active observation were 61.01–61.99, 110.90–111.27 and 160.88–160.96 s. Playback offsets from MFC STREAMON were 60.28–60.33, 300.29–300.39 and 600.35–600.46 s. The 36 sequential sweeps took 22.04–28.52 s each and yielded 106–110 nonempty process maps from 326–341 enumerated tasks per sweep. They are time windows.

[The scanner](../../../tools/relro_scan/scan.py) attributed file mappings using the running objects' program headers. The reduction added each matching read-only cache mapping back to its library after checking load bias, RELRO bounds, file offset and complete fields. This includes the 4 KiB of private dirty memory on an image. The driver checked all seven leaders, their start times and both library sets across each state. X01 had no running PID or target mapping at any sweep.

- **Seven** sums the two libraries' RELRO Private_Dirty for the seven main processes. **Shared** counts 4 KiB shared page mappings for L1253 / L1252, including repeated mappings across processes.
- **Screened** sums those two libraries across processes with matching real, effective and saved account and group, L01 and empty inheritable, permitted and effective capability sets.
- **D01** sums attributed RELRO Private_Dirty across libraries for the effective account with L01 and zero effective capabilities. **System** includes all attributed RELRO private dirty memory. **Pss** covers all readable mappings. **Adjusted Pss** removes assembly file Pss from the same sweep.

All memory columns use KiB except Shared. Each state is the median of three sweeps for the indicated scene. Each difference uses B minus A within one boot. Summary rows report the median [minimum to maximum] across the three boots, with differences summarized after pairing.

### Idle

| Boot | State | Seven | Shared | Screened | D01 | System | Pss | Adjusted Pss |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | A | 1,732 | 0 / 0 | 3,636 | 22,672 | 94,964 | 409,079 | 400,381 |
| 1 | B | 4 | 14 / 107 | 1,908 | 20,936 | 92,124 | 419,180 | 410,482 |
| 1 | B − A | -1,728 | 14 / 107 | -1,728 | -1,736 | -2,840 | 10,101 | 10,101 |
| 2 | A | 1,732 | 0 / 0 | 3,636 | 22,664 | 93,268 | 417,470 | 413,446 |
| 2 | B | 4 | 14 / 107 | 1,908 | 20,944 | 92,664 | 409,744 | 405,720 |
| 2 | B − A | -1,728 | 14 / 107 | -1,728 | -1,720 | -604 | -7,726 | -7,726 |
| 3 | A | 1,732 | 0 / 0 | 3,636 | 22,672 | 94,964 | 416,170 | 408,726 |
| 3 | B | 4 | 14 / 107 | 1,908 | 20,936 | 92,124 | 419,398 | 411,954 |
| 3 | B − A | -1,728 | 14 / 107 | -1,728 | -1,736 | -2,840 | 3,228 | 3,228 |

| Across boots | A | B | B − A |
| --- | --- | --- | --- |
| Seven | 1,732 [1,732 to 1,732] | 4 [4 to 4] | -1,728 [-1,728 to -1,728] |
| L1253 shared pages | 0 [0 to 0] | 14 [14 to 14] | 14 [14 to 14] |
| L1252 shared pages | 0 [0 to 0] | 107 [107 to 107] | 107 [107 to 107] |
| Screened | 3,636 [3,636 to 3,636] | 1,908 [1,908 to 1,908] | -1,728 [-1,728 to -1,728] |
| D01 | 22,672 [22,664 to 22,672] | 20,936 [20,936 to 20,944] | -1,736 [-1,736 to -1,720] |
| System | 94,964 [93,268 to 94,964] | 92,124 [92,124 to 92,664] | -2,840 [-2,840 to -604] |
| Pss | 416,170 [409,079 to 417,470] | 419,180 [409,744 to 419,398] | 3,228 [-7,726 to 10,101] |
| Adjusted Pss | 408,726 [400,381 to 413,446] | 410,482 [405,720 to 411,954] | 3,228 [-7,726 to 10,101] |

### Playback

| Boot | State | Seven | Shared | Screened | D01 | System | Pss | Adjusted Pss |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | A | 1,732 | 0 / 0 | 3,636 | 22,868 | 99,204 | 470,479 | 461,781 |
| 1 | B | 4 | 14 / 107 | 1,908 | 21,132 | 97,888 | 475,439 | 466,741 |
| 1 | B − A | -1,728 | 14 / 107 | -1,728 | -1,736 | -1,316 | 4,960 | 4,960 |
| 2 | A | 1,732 | 0 / 0 | 3,636 | 22,860 | 99,032 | 472,363 | 468,339 |
| 2 | B | 4 | 14 / 107 | 1,908 | 21,140 | 96,892 | 465,513 | 461,489 |
| 2 | B − A | -1,728 | 14 / 107 | -1,728 | -1,720 | -2,140 | -6,850 | -6,850 |
| 3 | A | 1,732 | 0 / 0 | 3,636 | 22,868 | 99,204 | 471,199 | 463,755 |
| 3 | B | 4 | 14 / 107 | 1,908 | 21,132 | 97,888 | 473,900 | 466,456 |
| 3 | B − A | -1,728 | 14 / 107 | -1,728 | -1,736 | -1,316 | 2,701 | 2,701 |

| Across boots | A | B | B − A |
| --- | --- | --- | --- |
| Seven | 1,732 [1,732 to 1,732] | 4 [4 to 4] | -1,728 [-1,728 to -1,728] |
| L1253 shared pages | 0 [0 to 0] | 14 [14 to 14] | 14 [14 to 14] |
| L1252 shared pages | 0 [0 to 0] | 107 [107 to 107] | 107 [107 to 107] |
| Screened | 3,636 [3,636 to 3,636] | 1,908 [1,908 to 1,908] | -1,728 [-1,728 to -1,728] |
| D01 | 22,868 [22,860 to 22,868] | 21,132 [21,132 to 21,140] | -1,736 [-1,736 to -1,720] |
| System | 99,204 [99,032 to 99,204] | 97,888 [96,892 to 97,888] | -1,316 [-2,140 to -1,316] |
| Pss | 471,199 [470,479 to 472,363] | 473,900 [465,513 to 475,439] | 2,701 [-6,850 to 4,960] |
| Adjusted Pss | 463,755 [461,781 to 468,339] | 466,456 [461,489 to 466,741] | 2,701 [-6,850 to 4,960] |

### Hits, fallback and the ceiling

All 18 A sweeps had zero cache mappings. All 18 B sweeps had the same 13 leader–library mappings. No other PID mapped a cache image in these snapshots. A hit requires a matching cache image with positive shared pages in smaps. The table counts mappings per sweep. It does not sum repeated samples.

| Library | A → B private dirty (KiB) | A → B shared page mappings | B hits / mappers | Inferred publishers / subsequent users | Image size (KiB) |
| --- | --- | --- | --- | --- | --- |
| L1253 | 1,204 → 0 | 0 → 14 | 7 / 7 | 1 / 6 | 172 |
| L1252 | 528 → 4 | 0 → 107 | 6 / 6 | 1 / 5 | 88 |

Both image and record pairs were present after U01 on each B run. Their inodes, sizes, owner, mode 0400 and C01 label stayed the same through the seven restarts and end check. The order and U01 mappings point to U01 as the likely first publisher for both libraries. Exact publisher identity, direct loader counters, internal fallback reasons and loader phase timings remain unverified. Every selected mapping met the shared-page criterion. U14 had no L1252 mapping in either state.

Each L1253 mapping had two shared pages. For L1252, U06 had two and the other five leaders each had 21. The sole private dirty page was in U01's L1252 image. Across the 13 B mappings, the image VMAs summed to 1,732 KiB virtual, 488 KiB RSS, 484 KiB shared dirty, 4 KiB private dirty, 92 KiB reported Pss and zero swap. Summed shared pages count a page once per mapping. Image Pss covers resident mappings and omits cache storage outside them.

| Accounting basis | Reduction (KiB) | Fraction of E′ ceiling | Interpretation |
| --- | --- | --- | --- |
| Measured drop in private dirty | 1,728 | 117.4% | 1,732 − 4. The numerator omits most of the retained copy. |
| Charge one complete copy of each image | 1,472 | 100.0% | 1,732 − 172 − 88. This reproduces the ceiling by construction. |
| Charge the entire measured cache footprint | 1,464 | 99.5% | Estimate using 1,732 − 268, including 8 KiB for two records. |

The third row assumes one fully charged cache, zero residual private dirty memory outside the images and no additional overhead. The 4 KiB in U01 already belongs to the charged image. The 268 KiB figure comes from allocated file storage measured with `du`. It also persisted through the second A on boot 2. The estimate describes deploying the cache against an empty-cache baseline. Exact physical savings, including kernel bookkeeping, remain unverified. These figures apply only to the seven leaders.

### Performance

Restart time sums the seven per-unit observations in E′ order, excluding the intervals used for checks. CPU counters span decoder confirmation to the last pre-EOS reading and include the sweeps. System busy core-seconds use the first eight CPU counters less idle and I/O wait. Media CPU seconds use the same PID and start time at both endpoints, adding user and system ticks at 250 ticks/s as in [Task 36](../task36/README.md).

| Boot | State | Restart sum (s) | CPU window (s) | System busy (core-s) | Media CPU (s) |
| --- | --- | --- | --- | --- | --- |
| 1 | A | 27.340 | 622.750 | 585.472 | 103.876 |
| 1 | B | 26.680 | 621.980 | 529.480 | 93.052 |
| 1 | B − A | -0.660 | -0.770 | -55.992 | -10.824 |
| 2 | A | 26.810 | 622.840 | 572.608 | 95.516 |
| 2 | B | 26.570 | 623.340 | 611.144 | 99.980 |
| 2 | B − A | -0.240 | 0.500 | 38.536 | 4.464 |
| 3 | A | 27.770 | 622.280 | 626.516 | 91.548 |
| 3 | B | 27.020 | 621.920 | 590.188 | 94.704 |
| 3 | B − A | -0.750 | -0.360 | -36.328 | 3.156 |

| Across boots | A | B | B − A |
| --- | --- | --- | --- |
| Restart sum (s) | 27.340 [26.810 to 27.770] | 26.680 [26.570 to 27.020] | -0.660 [-0.750 to -0.240] |
| CPU window (s) | 622.750 [622.280 to 622.840] | 621.980 [621.920 to 623.340] | -0.360 [-0.770 to 0.500] |
| System busy (core-s) | 585.472 [572.608 to 626.516] | 590.188 [529.480 to 611.144] | -36.328 [-55.992 to 38.536] |
| Media CPU (s) | 95.516 [91.548 to 103.876] | 94.704 [93.052 to 99.980] | 3.156 [-10.824 to 4.464] |

U17 took 24.05–25.01 s in the paired runs and dominated the restart sum. System busy time was lower for B on both A-first boots and higher on the B-first boot. Media CPU changes also varied in sign. Three pairs with unequal order counts and slightly different observation windows cannot establish a CPU effect.

### Health and the three authorized transitions

F1, F2 and F3 contained five, six and seven units respectively. Each actual set had to be a subset of its phase reference. A restarted unit failing would have stopped the run regardless of reference membership. The table groups repeated checks only when both actual and reference sets were identical. The seven individual qualification checks cover every unit in the E′ table.

| Checkpoints | Stage | Observed | Reference |
| --- | --- | --- | --- |
| Stock entry and pre-installation recheck | After previous playback | F3 | F3 |
| S0, E′ and boots 1–3, first services check on each boot | Before playback | F1 | F2 |
| S0 installed, E′ pre-check and start, E′ after each of seven restarts and after final rescan | Before playback | F2 | F2 |
| Boots 1–3, early and stable checks | Before playback | F2 | F2 |
| All six states, after restart sequence and immediately before launch | Before playback | F2 | F2 |
| S0 and E′ immediately before launch | Before playback | F2 | F2 |
| All six states at decoder confirmation and after +60 and +300 s sweeps | Playing | F2 | F2 |
| S0 and E′ at decoder confirmation | Playing | F2 | F2 |
| S0, E′ and all six states after EOS, including final state checks | Post-playback | F3 | F3 |
| Boot 1, A → B, one targeted reset | Post → pre | F3 → F2 | F3 → F2 |
| Boot 2, B → A, one targeted reset | Post → pre | F3 → F2 | F3 → F2 |
| Boot 3, A → B, one targeted reset | Post → pre | F3 → F2 | F3 → F2 |
| S4 rule-clearing boot and first restored boot check | Before playback | F1 | F2 |
| Restored stock, stable and pre-launch | Before playback | F2 | F2 |
| Restored stock at decoder confirmation | Playing | F2 | F2 |
| Restored stock after EOS and at release | Post-playback | F3 | F3 |

Each reset occurred after first-state health checks and before the second restart sequence. Only the single on-demand unit in F3 minus F2 received `reset-failed`. It left the set without a restart. All other entries were identical before and after. X01 was never reset. The +600 s sweep ended close to EOS, so the next full set check was post-playback.

| Playback | STREAMON to sink EOS (s) | X01 polls | Maximum gap (s) | Pre / playing / post | New dumps |
| --- | --- | --- | --- | --- | --- |
| S0 | 630.326 | 129 | 5.04 | F2 / F2 / F3 | 0 |
| E′ | 630.453 | 129 | 5.01 | F2 / F2 / F3 | 0 |
| 1 A | 630.309 | 129 | 5.05 | F2 / F2 / F3 | 0 |
| 1 B | 630.258 | 129 | 5.02 | F2 / F2 / F3 | 0 |
| 2 B | 630.302 | 129 | 5.07 | F2 / F2 / F3 | 0 |
| 2 A | 630.243 | 129 | 5.02 | F2 / F2 / F3 | 0 |
| 3 A | 630.294 | 129 | 5.02 | F2 / F2 / F3 | 0 |
| 3 B | 630.261 | 129 | 5.02 | F2 / F2 / F3 | 0 |
| Stock return | 630.272 | 129 | 5.33 | F2 / F2 / F3 | 0 |

All nine playbacks met the 630.3 ± 2 s criterion. The 1,161 X01 polls paired uptime with state and main PID. All read inactive with PID 0. Each playback had a median interval of 5.00 s. Activity between polls remains unverified. The device connection remained usable at each checkpoint.

## S4 · Verified return to stock

| Check | Verified result |
| --- | --- |
| Selection, cache and policy | Selection, images, records and test directories removed. The clearing reboot restored 6,987 rules, no C01, identical rule content and unchanged policy file digests. |
| Package database and A01 | Database-only downgrade restored the two original package versions. A01 matched its original inode, digest and metadata after restoration. Both temporary retention paths were removed. |
| Directory D01 and upper layer | The helper verified `SMACK64PROCNAME=rpm` before its single removal and was then deleted. The directory matched stock. The upper-layer rollback removed 432 additions. The final inventory matched all 84 original entries. |
| Package lock | The trial-created empty lock matched the recorded inode after the database transaction. No package manager or open handle was found. Removal and absence were confirmed. |
| Runtime after reboot | Stock digests, relative link, versioned performance target and live loader and libc mappings passed. All 314 entries matched, with 39 paths still absent. Both package verification outputs were byte-identical to entry, including the 37 and 291 pre-existing differences. |
| Playback and cleanup | Final stock playback reached EOS with F3 and no dump. The test clip, temporary helper and rescue copies were absent. The media directory matched its pre-placement inventory. |
| Handoff | Root mode off, UID 5001 verified, targeted disconnect completed and locks released. The shared server remained running. Device use was 177.29 minutes of 420. The USB drive is no longer needed. |

## Assessment

| Dimension | Finding |
| --- | --- |
| Functional and stability risk | No new failed unit, X01 exit, failed playback or dump was observed in this sequence. Broader service coverage and production policy approval remain open. |
| Memory benefit | The seven leaders consistently showed 1,728 KiB less RELRO private dirty memory. The cache-adjusted estimate is 1,464 KiB. System Pss rose on the A-first boots and fell on the B-first boot in both scenes. Removing assembly Pss left the paired differences unchanged. Whole-system savings remain unverified. |
| Performance cost | The median paired change in summed restart time was −0.660 s. Playback CPU varied by order. Loader-only startup cost remains unverified. |
| Implementation effort | Late activation required a single temporary rule, labeled volatile storage, two selections and ordered restarts. A production deployment still needs the route B review, service lifecycle validation and direct loader telemetry. The measured subset provides no basis for a domain-wide projection. |
