# Task 39 · Boot-time shared RELRO on TV-D

**Stopped on the first E2 boot and restored stock.** The disabled boot completed six sweeps and playback. On E2 the system manager finished Q01 successfully, but the first pre-playback check found F1 + X03. X03 is outside F2. The stop rule precluded enabled sampling and all remaining boots. **Neither enabled memory saving nor the fraction of the ceiling realized was measured.**

The timing narrows the investigation. X03 exited with status 1 while P01 was screening process labels, before the extra rule was loaded or a library was selected. A second manager also attempted Q01 and logged a separate failure. The evidence does not establish why X03 exited or whether either event was caused by the other.

D selects no libraries. E2 selects L1253 and L1252. E30 uses the top 30 from the first D boot.

## S0 · Stock recheck and installation

The first attempt stopped on stock with F2 + X02. Under the revised entry procedure the rerun recorded X02 without restarting it or clearing its failure. One stock reboot removed it from the failed set. The stock baseline passed before installation.

| Stock observation | Previous boot | After one stock reboot |
| --- | --- | --- |
| Boot start from the kernel boot-time field, device local time | Dec 22, 2026 00:37:00 PST | Dec 22, 2026 19:23:19 PST |
| X02 active state / substate | failed / failed | inactive / dead |
| Result / main status | signal / 9 | success / 0, no recorded start |
| Entered failed state | 18:17:16 PST, +63,616.016 s | No failure recorded |
| Actual / reference | F2 + X02 / F2, stock exception | F2 / F2 |

X02 was present on the previous boot and absent after reboot. Its original failure cause remains unverified. The previous bulk manager query timed out at 50 s. With paging disabled the same property query returned 341 service records in 10.54 s on the new boot. The earlier timeout's cause remains unverified.

- Both device identifiers matched on all seven connections. The stock package pair, runtime digests, relative libc link, versioned performance target, 314 entries, 39 absences and both package verification outputs matched the stock reference.
- On-device verification passed 26 of 26 delivery entries. The report and manifest matched the approved fourth build, patches 0001–0009, loader marker 1 and three empty section differences. USB payloads stayed on the device.
- The ordinary account placed the same clip as [Task 38](../task38/README.md). Its digest matched. Owner, mode and label were checked before each playback. The host initially rejected its newly created empty A01 holding directory because its name check still used the previous trial prefix. The corrected check verified the empty directory before reuse. This happened before installation.
- A01 had a verified hard link and separate standby copy. Rescue libraries and an interactive shell were ready before upgrading the two installed packages. Fresh UID 5001 shells passed after the transaction and after the relative link and performance layout were restored. Runtime digests, build IDs, ownership, modes and labels matched the intended candidate layout. The original policy remained intact.
- On the candidate control boot, PID 1 and both resident controls mapped the verified loader and libc by device and inode. The playback reached EOS with F3 and no dump.

## S1 · Trial unit and rehearsal

The host and target checks covered a oneshot with `RemainAfterExit=yes`, `DefaultDependencies=no` and a wanted link from the initialization target. The unit ordered itself before that target and the five services below. The first candidate boot found the same five surviving eligible main processes with default dependencies disabled and starts before the target. No additional matching unit was found in that screen.

The unit file had no explicit requirement or runtime-mount ordering directive. After manager reload, the only effective requirement and after-edge were to the unit's own system slice. No unit required Q01. The initial host assertion expected an empty effective requirement list. Inspection confirmed the slice membership and absence of drop-ins, and the check was narrowed to accept only this implicit edge. No unit change was needed.

No ordering cycle was identified in the available manager and kernel records. On D the initial log query requested a time range beyond current uptime and timed out. The bounded query also captured echoes of the search command. All apparent cycle matches were those echoes. A repeat against elapsed boot time on the same boot found no cycle. Journal coverage was incomplete.

P01 and the single-use state file were root-owned with modes 0700 and 0600. P01 read and removed the state before screening. A missing state or failed consumption selects D in the script. Those failure paths were not exercised. Logs and cache used volatile runtime storage. The selection file was removed before transitions. No service was manually restarted or reset.

The PM's vendor-source review and the [Task 36 isolation evidence](../task36/README.md) supplied the trial boundary. This run did not repeat synthetic isolation or attempt special-label acquisition. Before each grant the script checked for Hat, Web, Star, Huh and C01. The sole runtime addition was L01 → C01 `rwxat`. Policy file digests stayed unchanged.

| Execution | State | Processes screened / exited while enumerating | Rules before → after | P01 elapsed (s) | Outcome |
| --- | --- | --- | --- | --- | --- |
| Manual on the candidate control boot | E2 | 327 / 1 | 6,987 → 6,988 | 2.46 | Passed, selection and cache removed before reboot |
| Boot 1 | D | No grant requested | 6,987 → 6,987 | 1.55 | State consumed, no selection or cache, stable screen clear |
| Boot 2 | E2 | 293 / 23 | 6,987 → 6,988 | 11.75 | State consumed, exact grant and selection verified, stopped before stable screen |

Both grants passed the exact one-addition, zero-deletion check. The staging parent was root-owned 0700 with the floor label. Publication changed its mode to 0711. The domain directory had the D01 account and group, mode 0700, C01 and transmute. The published E2 selection was root-owned 0644 and contained only L1253 and L1252. The D reboot cleared the rehearsal rule. No rule was written to a policy directory.

### Boot timing

All times below are seconds since boot. The manager reported the security, generator, Q01, U01 and finish timestamps. Z02 uses the earliest surviving start tick at 250 ticks/s. P01 uses uptime at the first and last log writes, excluding shell startup. The E2 observations were collected during failure review. Its finish timestamp does not imply a healthy boot.

| Boot | Security | Generators | Z02 | Q01 start–exit | Q01 duration | P01 start–end | Manager finish |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 D | 5.064649–5.071200 | 5.181295–5.267823 | 5.172 | 8.219944–12.961094 | 4.741150 | 11.15–12.70 | 112.849406 |
| 2 E2 | 4.103036–4.110641 | 4.294736–4.359926 | 4.228 | 10.081416–22.971036 | 12.889620 | 11.21–22.96 | 111.752145 |

| Service | S0 main start | D start / active | E2 start / active |
| --- | --- | --- | --- |
| Y01 | 5.890506 | 13.668511 / 13.668764 | 23.130147 / 23.132419 |
| U17 | 5.948952 | 13.672647 / 13.672816 | 23.138150 / 23.138488 |
| Y05 | 13.477009 | 13.799466 / 13.799725 | 23.168553 / 23.168792 |
| U01 | 13.543285 | 13.806373 / 13.806613 | 23.176953 / 23.177177 |
| Y03 | 13.577913 | 13.785102 / 13.785344 | 23.160697 / 23.161191 |

On both boots, all five main processes started after Q01 exited. Z02 started before Q01 on both. U01 reached active 0.240 ms after its D main start and 0.224 ms after its E2 main start. U01 became active 9.371 s later on E2 than on D. The cause is unverified.

### E2 stop timeline

| Monotonic seconds | Observation |
| --- | --- |
| 10.081416 | The system manager started Q01. |
| 11.21 / 11.89 | P01 logged start and consumed E2. |
| 14.607339 | X03 main process started. |
| 17.886696 / 17.887207 | X03 returned status 1. The unit entered failed / failed with result exit-code. |
| 22.55 | P01 completed its label screen. |
| 22.59–22.74 | The policy count rose from 6,987 to 6,988. |
| 22.92 / 22.96 | P01 published the directory and selection. |
| 22.971036 | PID 1 recorded successful Q01 completion. |

The E2 manager log also records a second manager launching Q01 and reporting exit code 1 for its own child. PID 1 recorded exit code 0 for its Q01. The two results refer to separate invocations. The second invocation's precise failure point and its relationship to X03 remain unverified. The log's hardware times were kept separate from the monotonic timeline.

The E2 screen interval from state receipt to scan completion was 10.66 s. X03 had already exited when the grant was issued. This excludes use of the newly published E2 images by that X03 process. It does not exclude indirect effects of boot ordering or resource contention.

## S2 · First D boot ranking

[The scanner](../../../tools/relro_scan/scan.py) used program headers and mappings from the running image. Screening required the real, effective and saved account and group to match D01, label L01 and empty inheritable, permitted and effective capability sets. D01 totals use the earlier effective-account, L01 and zero-effective-capability definition. System totals cover attributed RELRO. System Pss includes readable mappings, with assembly Pss removed separately within each sweep.

For each idle sweep, B is the library's covered RELRO span in KiB, n its screened mapping count, and the estimate is `min(B × (n − 1), sum(min(B, private dirty KiB per process)))`. The ranking uses the median of three sweep estimates, with path order breaking ties privately. The loader and libc were excluded. Of 315 candidates with at least two median mappings, the following 30 ranked highest. Both E2 libraries qualified. T aliases are local to this report.

All listed processes had the full recorded private dirty page count for their library on D idle. The mapping triples follow the three idle times. The playback column gives the median mapping count. Counts represent process–library pairs, with one process potentially contributing to multiple rows.

| Rank | Library | Idle mappers | Playback mappers | 4 KiB pages / process | Idle ceiling (KiB) |
| --- | --- | --- | --- | --- | --- |
| 1 | L1253 | 17 / 16 / 15 | 15 | 43 | 2,580 |
| 2 | L1252 | 14 / 13 / 12 | 12 | 22 | 1,056 |
| 3 | L1633 | 16 / 15 / 14 | 14 | 11 | 616 |
| 4 | T004 | 16 / 15 / 14 | 14 | 9 | 504 |
| 5 | T005 | 22 / 21 / 20 | 20 | 5 | 400 |
| 6 | L2504 | 21 / 20 / 19 | 19 | 5 | 380 |
| 7 | L973 | 6 / 6 / 6 | 6 | 16 | 320 |
| 8 | L1530 | 22 / 21 / 20 | 20 | 4 | 320 |
| 9 | L2113 | 16 / 15 / 14 | 14 | 5 | 280 |
| 10 | L983 | 22 / 21 / 20 | 20 | 3 | 240 |
| 11 | L1054 | 22 / 21 / 20 | 20 | 3 | 240 |
| 12 | L1408 | 4 / 4 / 4 | 4 | 19 | 228 |
| 13 | L1489 | 21 / 20 / 19 | 19 | 3 | 228 |
| 14 | L2112 | 13 / 12 / 11 | 11 | 5 | 220 |
| 15 | T015 | 22 / 21 / 20 | 20 | 2 | 160 |
| 16 | L1487 | 22 / 21 / 20 | 20 | 2 | 160 |
| 17 | L1539 | 22 / 21 / 20 | 20 | 2 | 160 |
| 18 | T018 | 22 / 21 / 20 | 20 | 2 | 160 |
| 19 | T019 | 6 / 6 / 6 | 6 | 8 | 160 |
| 20 | L1928 | 7 / 7 / 7 | 7 | 6 | 144 |
| 21 | L2107 | 19 / 18 / 17 | 17 | 2 | 136 |
| 22 | L1477 | 5 / 5 / 5 | 5 | 7 | 112 |
| 23 | T023 | 16 / 15 / 14 | 14 | 2 | 112 |
| 24 | L2223 | 7 / 7 / 7 | 7 | 4 | 96 |
| 25 | L2420 | 3 / 3 / 3 | 3 | 12 | 96 |
| 26 | L1262 | 13 / 12 / 11 | 11 | 2 | 88 |
| 27 | L1829 | 13 / 12 / 11 | 11 | 2 | 88 |
| 28 | T028 | 8 / 8 / 7 | 7 | 3 | 84 |
| 29 | L1019 | 22 / 21 / 20 | 20 | 1 | 80 |
| 30 | L1029 | 22 / 21 / 20 | 20 | 1 | 80 |

The E2 ceiling was **3,636 KiB**. The 30-library ceiling was **9,528 KiB**, including E2. Totals for the fixed 30 names across the three idle sweeps were 10,072, 9,528 and 8,972 KiB. These are estimates with one retained copy per library. The two ceilings overlap.

The device provided dynamic names for all 30. T005 contains a plus sign outside the [name filter](../../../patches/shared_relro/0001-arm-shared-relro.patch#L134-L141) retained in the [system selection patch](../../../patches/shared_relro/0006-arm-system-config.patch#L42-L61). Its 400 KiB remains in the requested ranking. The spelling-compatible portion totals 9,128 KiB before other eligibility checks. Actual T005 admission was unverified. The E30 input was prepared but never activated.

## S3 · Completed data and missing comparisons

Planned order was D, E2, E30, D, E30, E2, D, E30, E2. Only the first D completed. The next E2 boot stopped at its first health check. The seven subsequent boots were skipped. Each of the six memory sweeps below had an immediate successful `sync` and `echo 3 > /proc/sys/vm/drop_caches` receipt. Idle times are uptime. Playback times are relative to MFC STREAMON. The D columns for the two target lists measure the same unselected baseline.

All memory values are KiB. The two target columns, D01 and system dirty are RELRO Private_Dirty. Adjusted Pss excludes assembly mappings. Each scene median is computed within one boot.

### Idle

| D time (s) | Screened PIDs | Two | Top 30 | D01 | System dirty | Pss | Adjusted Pss |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 481.790 | 23 | 4,156 | 10,916 | 24,908 | 96,636 | 400,077 | 396,057 |
| 530.920 | 22 | 3,896 | 10,372 | 23,948 | 95,676 | 396,853 | 392,833 |
| 580.970 | 21 | 3,636 | 9,816 | 22,880 | 94,608 | 394,153 | 390,133 |
| Median | 22 | 3,896 | 10,372 | 23,948 | 95,676 | 396,853 | 392,833 |

### Playback

| D time (s) | Screened PIDs | Two | Top 30 | D01 | System dirty | Pss | Adjusted Pss |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 60.338 | 21 | 3,636 | 9,816 | 22,880 | 98,680 | 451,915 | 447,895 |
| 300.348 | 21 | 3,636 | 9,816 | 22,880 | 98,660 | 452,151 | 448,131 |
| 600.358 | 21 | 3,636 | 9,816 | 22,880 | 98,660 | 446,998 | 442,978 |
| Median | 21 | 3,636 | 9,816 | 22,880 | 98,660 | 451,915 | 447,895 |

| State or contrast | Complete boots | Idle / playback | Across-boot median and range | Ceiling realized |
| --- | --- | --- | --- | --- |
| D | 1 of 3 | 3 / 3 sweeps | One observation per scene, between-boot spread unverified | Baseline |
| E2 | 0 of 3 | 0 / 0 | Unverified | Unverified |
| E30 | 0 of 3 | 0 / 0 | Unverified | Unverified |
| E2 − D | 0 | Unverified | Unverified | Unverified |
| E30 − D | 0 | Unverified | Unverified | Unverified |

### Coverage, publication and performance

- The D idle sweeps had 31, 29 and 27 screened mappings of the two libraries and 461, 439 and 416 of the 30. Each playback sweep had 27 and 416 respectively. Every library had zero hits and zero shared pages in every sweep. Selection was off. These observations supply no enabled fallback rate.
- Outside the screen the two lists had 75 and 1,331 mappings per idle sweep, then 78 and 1,368 per playback sweep. They were excluded from the target results. D had no cache directory or allocated cache files.
- E2 cleanup found two image names and two corresponding record names, one pair per target. The directory listing cannot establish how many producers attempted publication, whether generations changed, or whether readers saw identical digests. The early stop left file sizes, allocated storage, per-process coverage, concurrent starts, fallback reasons and hit counts **unverified**. Z02's early start alone does not establish a miss.
- The D playback CPU interval covered 622.760 s from decoder confirmation to the last pre-EOS reading. System busy time was 609.856 core-seconds and the media process consumed 87.880 CPU seconds. The calculation excludes idle and I/O wait from the first eight system counters and sums user and system ticks for the same media PID and start time at 250 ticks/s. No enabled comparison is available. System Pss cannot support a savings conclusion.

### Health checks

F1, F2 and F3 contain five, six and seven units respectively. The rule compares membership and allows subsets. X03 replaced one F2 member in the six-unit E2 observation. Equal counts therefore failed the membership test. X01 was outside all three references. No dump was observed in the recorded checks.

| Checkpoint | Stage | Actual | Reference | Outcome |
| --- | --- | --- | --- | --- |
| Previous stock boot at rerun entry | Pre | F2 + X02 | F2 | Record and reboot stock once |
| New stock boot and repeated entry | Pre | F2 | F2 | Pass |
| Candidate control, first service check | Pre | F1 | F2 | Pass |
| Candidate ready, early-service screen and before launch | Pre | F2 | F2 | Pass |
| Candidate control playback | Playing | F2 | F2 | Pass |
| Candidate after EOS, before unit work, after reload and after rehearsal | Post | F3 | F3 | Pass |
| D early, ready, stable, after idle and before launch | Pre | F2 | F2 | Pass |
| D decoder confirmation, +60 and +300 sweeps | Playing | F2 | F2 | Pass |
| D after EOS and final check | Post | F3 | F3 | Pass |
| E2 first health check | Pre | F1 + X03 | F2 | Stop and enter S4 |
| Rule-clearing boot and first restored service check | Pre | F1 | F2 | Pass |
| Restored stock ready and before launch | Pre | F2 | F2 | Pass |
| Restored playback | Playing | F2 | F2 | Pass |
| Restored after EOS and release | Post | F3 | F3 | Pass |

The +600 s sweep finished close to EOS. The next set check was post-playback. Each completed playback met 630.3 ± 2 s. Every X01 observation recorded inactive and main PID 0. Events between observations remain unverified.

| Playback | STREAMON to EOS (s) | X01 polls | Median gap (s) | Max gap (s) |
| --- | --- | --- | --- | --- |
| Candidate control | 630.316 | 129 | 5.0 | 5.44 |
| D | 630.328 | 129 | 5.0 | 5.03 |
| Restored stock | 630.263 | 129 | 5.0 | 5.02 |

## S4 · Verified return to stock

| Check | Result |
| --- | --- |
| Trial state | Selection, images, records, cache directories, state location, both input lists, P01, Q01 and the wanted link removed. After reload Q01 had no fragment and reported not found. |
| Volatile state and policy | Clearing reboot left no trial log or cache. The 6,987 rule rows matched stock, C01 was absent and policy file digests matched. Rechecked after stock playback. |
| Runtime rollback | Database-only downgrade restored the stock package pair. A01 matched its original inode, digest and metadata. Both backups were removed. The single-attribute helper checked the expected value, removed it once and was deleted. |
| Upper layer | The verified removal plan covered 432 package additions and three empty unit parent directories. Final upper inventory matched the original 84 entries. |
| Package lock | The zero-length lock retained the recorded inode after the database transaction. No active package manager or open handle was found. Removal and absence were verified. |
| Stock verification | Runtime digests, relative link, versioned performance target and process mappings passed. All 314 entries matched and 39 paths remained absent. Both package verification outputs matched entry byte for byte, including 37 and 291 existing differences. |
| Release | Stock playback passed. Clip, helper and rescue copies were absent, and the media inventory matched entry. Root mode was off, UID 5001 verified, targeted disconnect confirmed and both locks released. The shared server remained running. |

The rerun used 72.96 minutes of the 480-minute window. The controller reserved at least 60 minutes for rollback. The USB drive is no longer needed.

## Assessment

| Dimension | Finding |
| --- | --- |
| Functional and stability risk | E2 failed the system health gate. PID 1 completed Q01, but X03 failed and a separate manager also recorded a Q01 failure. The causes remain unverified. A production decision still requires route B review. |
| Memory benefit | D supplied current estimates of 3,636 and 9,528 KiB. Both enabled savings and realization percentages remain unverified. |
| Performance cost | Q01 lasted 4.741 s on D and 12.890 s on the interrupted E2 boot. One observation each cannot separate ordering, screening and boot variation. Enabled CPU cost remains unverified. |
| Implementation effort | Before another enabled run, establish which managers invoke the unit and why X03 exited. A disabled control with equivalent screening work would help separate startup delay from cache use. |
