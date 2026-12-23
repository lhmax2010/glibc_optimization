# Task 40 · Shared RELRO before service startup on TV-D

**The first E2 boot failed the health check. TV-D was restored to stock.** X03 returned status 1 again. Only D completed, so there is no measured E2 or E30 saving. The shorter label scan did not resolve the failure.

The E2 scan fell from 10.66 s to 0.90 s. The whole Q01 interval increased from 12.890 s to 14.100 s. This time X03 started before the selection was published and exited afterward. Neither the delay hypothesis nor a cache effect is established. The second manager still started Q01 despite the container condition.

D means no selection. E2 selects L1253 and L1252. E30 uses the revised list below. The planned sequence was D, E2, E30, D, E30, E2, D, E30, E2. Seven boots were cancelled after the first E2 stop.

## S0 · Evidence and entry

### What the previous boot established

In [Task 39](../task39/README.md), the same process identifier appeared in a container mount operation at +18.759 s, a second system manager at +19.027 s and the Q01 job at +19.702 s. That manager reported a child exit with status 1. The log supports a container context. The saved parent chain and control-group data do not link that manager to Z02. The specific Z02 attribution remains **unverified**.

The earlier inventory recorded disabled default dependencies for X03. Its other dependency fields were missing. The following properties come from fresh read-only queries on stock and both trial boots.

| X03 property | Observed value |
| --- | --- |
| Type / default dependencies | Simple / no |
| After / Requires | Only the system slice for both |
| Wants | Empty |
| Direct references to the five services or initialization target | None in these fields |
| Ordering through another post-initialization service | No such service in these fields. Runtime dependencies outside the manager graph remain unverified. |

### Original image and candidate

- The previous stock boot began Dec 22 at 20:16:35 PST. Its only extra member relative to F2 was the on-demand media unit in F3 minus F2. It entered failed / failed at 20:35:22 with result exit-code and recorded main status 0. X03 itself was inactive with status 0. The unit was inspected without restart or reset. One stock reboot removed the extra failure. The manager query returned 341 entries in 13.24 s.
- Both registration fields matched. The original package pair, runtime hashes, relative link, performance target, 314 inventory items, 39 missing paths and both package verification outputs matched the reference. All 26 removable-media checks passed. The delivery report matched the approved build, patch series, loader marker and three empty section differences. Delivery files stayed on TV-D.
- The ordinary account placed the approved clip. Its digest matched and owner, mode, label, file identity and readability were checked before playback. The installation used the two installed subpackages, a retained shell, rescue runtime, A01 hard link and separate backup. A new UID 5001 shell passed after installation. The link layout and performance variant were preserved. PID 1 and both resident checks mapped the expected runtime. Policy was unchanged.
- The candidate control boot passed playback. Screening before playback identified the same five eligible early services as before. No extra qualifying unit was observed among surviving main processes.

## S1 · Preparation and timing

P01 used a shell built-in read in one pass over process labels. It counted processes that disappeared and rejected unreadable live processes. The same scan ran in D, E2 and the manual rehearsal. D omitted the grant, directory preparation and selection. The scan work was common, but total startup work still differed. E30 was never executed.

The guard checked the writable runtime policy interface, initial PID and user namespaces and the mount namespace against PID 1 before touching state. The guard was designed to log a rejection to standard error and return success. On TV-D the script was root-owned 0700. It consumed the root-owned 0600 state file before screening. Both boot states were consumed. A second check on D found no excluded label at stable uptime. E2 stopped before the second check. The missing-file and deletion-failure paths were not exercised. Logs and cache were volatile.

Q01 was a oneshot with retained active state, default dependencies disabled and a wanted link from the initialization target. It preceded that target and all five services below. No explicit requirement or runtime-mount ordering was added. The only effective requirement was its own system slice. No unit required it. No ordering cycle was found in the available manager or kernel records.

The manager text view marked the conditions unprintable. The bus property confirmed the negated container condition. **The condition did not exclude the second invocation.** The second manager reported the condition satisfied at +21.000 s on D and +17.959 s on E2. It recorded child exit 0 at +25.534 s and +18.914 s respectively on the log clock. A separate guard result from that child was not captured. Success alone cannot distinguish a guard exit from preparation. The observed rule changes on TV-D matched the approved list.

The trial used the [previous isolation evidence](../task36/README.md) and the PM's vendor-source review. No special label was observed in the completed guard scans. Both grants added exactly L01 → C01 `rwxat` to 6,987 rows, with zero deletions and unchanged policy file digests. The root staging directory was 0700 and published as 0711 with the floor label. The D01 directory was domain-owned 0700 with C01 and transmute. The root-owned 0644 selection contained only the two approved names. No persistent policy file was added.

### P01 steps

Durations in seconds use the recorded uptime at each boundary. The final column includes the guard. Rule verification includes reading both rule sets and checking their difference. Publication includes directory validation.

| Run | Read / exited | Guard | State | Scan | Rule check | Directories | Selection | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Manual E2 | 328 / 1 | 0.02 | 0.01 | 0.08 | 0.16 | 0.11 | 0.03 | 0.41 |
| D | 287 / 8 | 0.99 | 0.20 | 1.16 | — | — | — | 2.36 |
| E2 | 311 / 12 | 1.85 | 3.01 | 0.90 | 1.92 | 1.17 | 0.22 | 9.07 |

The manual E2 run met the 1 s target. The first cleanup query for the already absent staging directory returned its text without a status trailer. A single targeted reconnect verified identity and absence before D. Both measured boots exceeded the P01 target and the 3 s Q01 reporting threshold. Those durations alone did not trigger a stop.

### Boot clocks

Seconds from boot. The security and generator columns are manager intervals. Z02 is the first surviving start tick at 250 Hz. Q01 uses main start and exit. The P01 interval begins inside the shell. The manager finish field on E2 does not imply a healthy boot.

| State | Security | Generators | Z02 | Q01 | Q01 elapsed | P01 | Initialization active | Manager finish |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | 5.216–5.222 | 5.315–5.396 | 5.296 | 8.868–12.230 | 3.362 | 9.84–12.20 | 13.034 | 112.600 |
| E2 | 2.679–2.689 | 4.113–4.185 | 3.596 | 6.286–20.387 | 14.100 | 11.30–20.37 | 20.390 | 115.472 |

Main start / active time in seconds. The difference uses active timestamps. The candidate control ran before Q01 was installed.

| Unit | Stock | Candidate control | D | E2 | E2 − D |
| --- | --- | --- | --- | --- | --- |
| Y01 | 4.652853 / 4.653130 | 5.763974 / 5.764216 | 12.319935 / 12.320361 | 20.601365 / 20.601618 | +8.281 |
| U17 | 4.984513 / 4.985043 | 6.049603 / 6.050528 | 12.778488 / 12.778675 | 20.618759 / 20.618980 | +7.840 |
| Y05 | 11.604748 / 11.605227 | 12.869917 / 12.870101 | 12.915854 / 12.916957 | 20.719945 / 20.722308 | +7.805 |
| U01 | 11.609969 / 11.610173 | 12.874368 / 12.874536 | 13.018356 / 13.018574 | 20.732762 / 20.733006 | +7.714 |
| Y03 | 11.638340 / 11.638533 | 12.979483 / 12.979723 | 12.905606 / 12.905842 | 20.710076 / 20.710424 | +7.805 |

### X03 and the stop decision

| Boot | Main start (s) | Exit (s) | Status | Observed state |
| --- | --- | --- | --- | --- |
| Stock recheck | 6.259142 | 16.250807 | 0 | Inactive |
| Candidate control | 10.379982 | 16.112178 | 0 | Inactive |
| D | 8.896098 | 14.389077 | 0 | Inactive |
| E2 | 20.217938 | 21.004298 | 1 | Failed / failed, exit-code |
| Previous E2 from Task 39 | 14.607339 | 17.886696 | 1 | Failed / failed, exit-code |

E2 began at 22:13:53 PST on Dec 22. X03 entered failure at 22:14:14. Its start fell between the directory publication at +20.15 s and selection completion at +20.37 s. Its exit followed the recorded selection by about 0.63 s. The first E2 health check at +89.64 s found F1 plus X03. The controller saved the unit properties before cleanup. It did not restart X03 or clear its failure.

The five services reached active 7.714–8.281 s later on E2 than on D. Initialization reached active 7.356 s later. The E2 scan shortened by 9.76 s relative to the previous E2. The remaining time inside Q01 excluding the scan grew from about 2.23 to 13.20 s. In this E2 run about 5.01 s elapsed between Q01 main start and the first P01 clock reading. Guard and state handling then took 4.86 s. These intervals include scheduling and startup. They do not measure CPU demand or establish a wait cause. A scan longer than ten seconds was not necessary for X03 to fail. No D failure was observed. Whether delaying initialization alone is sufficient remains **unverified**.

## S2 · Revised selection ceiling

The [scanner](../../../tools/relro_scan/scan.py) used the running image's program headers and process mappings. Eligibility required matching real, effective and saved account and primary group, L01, and zero inheritable, permitted and effective capabilities. D01 uses the broader effective-account, L01 and zero-effective-capability grouping. The loader and libc were excluded.

For each library and sweep, B is the covered RELRO span in KiB and n the eligible mapping count. The ceiling is `min(B × (n − 1), Σ min(B, process RELRO Private_Dirty))`. Ranking uses the median of the three idle ceilings, with a minimum of two median mappings and deterministic path tie-breaking. T aliases retain the previous ranks.

Removing T005 from the previous list for its unsupported plus sign and admitting L1056 at rank 31 changed the estimate from 9,528 to **9,208 KiB** (−400 + 80). The first D boot reproduced that revised order. All 30 dynamic names passed the spelling check. L1253 and L1252 together account for **3,636 KiB**. These are model estimates. The two lists overlap.

Mapping counts below are process–library pairs. Pages are 4 KiB. Counts outside the eligibility screen do not enter the ceiling.

| Rank | Library | Pages per mapping | D idle counts | D playback median | Ceiling (KiB) |
| --- | --- | --- | --- | --- | --- |
| 1 | L1253 | 43 | 17 / 16 / 15 | 15 | 2,580 |
| 2 | L1252 | 22 | 14 / 13 / 12 | 12 | 1,056 |
| 3 | L1633 | 11 | 16 / 15 / 14 | 14 | 616 |
| 4 | T004 | 9 | 16 / 15 / 14 | 14 | 504 |
| 5 | L2504 | 5 | 21 / 20 / 19 | 19 | 380 |
| 6 | L973 | 16 | 6 / 6 / 6 | 6 | 320 |
| 7 | L1530 | 4 | 22 / 21 / 20 | 20 | 320 |
| 8 | L2113 | 5 | 16 / 15 / 14 | 14 | 280 |
| 9 | L983 | 3 | 22 / 21 / 20 | 20 | 240 |
| 10 | L1054 | 3 | 22 / 21 / 20 | 20 | 240 |
| 11 | L1408 | 19 | 4 / 4 / 4 | 4 | 228 |
| 12 | L1489 | 3 | 21 / 20 / 19 | 19 | 228 |
| 13 | L2112 | 5 | 13 / 12 / 11 | 11 | 220 |
| 14 | T015 | 2 | 22 / 21 / 20 | 20 | 160 |
| 15 | L1487 | 2 | 22 / 21 / 20 | 20 | 160 |
| 16 | L1539 | 2 | 22 / 21 / 20 | 20 | 160 |
| 17 | T018 | 2 | 22 / 21 / 20 | 20 | 160 |
| 18 | T019 | 8 | 6 / 6 / 6 | 6 | 160 |
| 19 | L1928 | 6 | 7 / 7 / 7 | 7 | 144 |
| 20 | L2107 | 2 | 19 / 18 / 17 | 17 | 136 |
| 21 | L1477 | 7 | 5 / 5 / 5 | 5 | 112 |
| 22 | T023 | 2 | 16 / 15 / 14 | 14 | 112 |
| 23 | L2223 | 4 | 7 / 7 / 7 | 7 | 96 |
| 24 | L2420 | 12 | 3 / 3 / 3 | 3 | 96 |
| 25 | L1262 | 2 | 13 / 12 / 11 | 11 | 88 |
| 26 | L1829 | 2 | 13 / 12 / 11 | 11 | 88 |
| 27 | T028 | 3 | 8 / 8 / 7 | 7 | 84 |
| 28 | L1019 | 1 | 22 / 21 / 20 | 20 | 80 |
| 29 | L1029 | 1 | 22 / 21 / 20 | 20 | 80 |
| 30 | L1056 | 1 | 22 / 21 / 20 | 20 | 80 |

## S3 · Observations and comparison limits

The six completed sweeps each had an immediate successful `sync` and `echo 3 > /proc/sys/vm/drop_caches` receipt. Times are seconds since boot for idle and seconds after decoder STREAMON for playback. The first two dirty columns refer to the two lists within the eligible set on the same D boot. All memory columns are KiB. System dirty covers attributed RELRO. Adjusted Pss excludes assembly mappings. Each median is within one boot. Read counts processes with usable mapping data. PID enumeration included processes without readable mappings.

### Idle

| Time | PIDs | Read | Eligible | Two dirty | Top 30 dirty | D01 dirty | System dirty | Pss | Adjusted Pss |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 481.78 | 325 | 108 | 23 | 4,156 | 10,564 | 24,904 | 91,484 | 404,889 | 397,529 |
| 531.12 | 325 | 107 | 22 | 3,896 | 10,036 | 23,944 | 90,524 | 401,885 | 394,525 |
| 581.09 | 324 | 106 | 21 | 3,636 | 9,496 | 22,876 | 89,456 | 398,470 | 391,110 |
| Median | 325 | 107 | 22 | 3,896 | 10,036 | 23,944 | 90,524 | 401,885 | 394,525 |

Two libraries had 31 / 29 / 27 eligible mappings and 75 / 75 / 75 excluded mappings.

Top 30 libraries had 461 / 439 / 416 eligible mappings and 1328 / 1328 / 1328 excluded mappings.

### Playback

| Time | PIDs | Read | Eligible | Two dirty | Top 30 dirty | D01 dirty | System dirty | Pss | Adjusted Pss |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 60.296 | 333 | 107 | 21 | 3,636 | 9,496 | 22,876 | 92,852 | 455,696 | 448,336 |
| 300.336 | 333 | 107 | 21 | 3,636 | 9,496 | 22,876 | 92,852 | 456,197 | 448,837 |
| 600.396 | 327 | 107 | 21 | 3,636 | 9,496 | 22,876 | 92,852 | 455,267 | 447,907 |
| Median | 333 | 107 | 21 | 3,636 | 9,496 | 22,876 | 92,852 | 455,696 | 448,336 |

Two libraries had 27 / 27 / 27 eligible mappings and 78 / 78 / 78 excluded mappings.

Top 30 libraries had 416 / 416 / 416 eligible mappings and 1365 / 1365 / 1365 excluded mappings.

### Boot-level comparison

| State | Complete boots | Idle / playback sweeps | Eligible shared pages | Enabled saving and realization |
| --- | --- | --- | --- | --- |
| D | 1 of 3 | 3 / 3 | 0 for both lists | Baseline only |
| E2 | 0 of 3 | 0 / 0 | Unverified | Unverified |
| E30 | 0 of 3 | 0 / 0 | Unverified | Unverified |

Neither E2 − D nor E30 − D can be estimated for either scene. There is no between-boot range for D. The system Pss observations cannot establish a saving.

### Coverage, concurrency and performance

D had no cache. Every selected-list library had zero shared hits on all six D sweeps. A hit requires a positive shared page count from the corresponding image. There was no enabled sampling. No enabled miss can be attributed to a process starting before Q01 solely from its start time.

E2 cleanup found one image name and one record name per target. That inventory does not establish how many producers ran or how many generations existed. Enabled mapping coverage, reader digest agreement, simultaneous starts, producer counts, per-process misses, fallback reasons, file size and allocated storage remain **unverified**. E30 was not loaded.

The D playback interval covered 621.490 s from decoder confirmation to the last pre-EOS CPU sample. System busy time was 523.828 core-seconds and the media process used 88.340 CPU seconds. Busy time excludes idle and I/O wait from the first eight system counters. Process CPU sums user and system ticks for one process identity at 250 Hz. Enabled CPU cost is unverified.

## Health checks

Pre-playback and playing checkpoints use F2. Post-playback checkpoints use F3. Membership is checked before counting, and subsets pass. The first E2 observation had the same count as F2 but contained X03 instead of one expected member. No new dump was observed. The last D sweep ended near EOS and the next set check was after playback.

| Checkpoint | Stage | Actual | Reference | Action |
| --- | --- | --- | --- | --- |
| Stock entry from previous playback | Pre | F3 | F2 | Inspect, one stock reboot |
| Stock recheck and installation entry | Pre | F2 | F2 | Pass |
| Installed and candidate control, before launch | Pre | F2 | F2 | Pass |
| Candidate playback | Playing | F2 | F2 | Pass |
| Candidate EOS, reload and rehearsal | Post | F3 | F3 | Pass |
| D first check | Pre | F1 | F2 | Pass |
| D ready, stable, after idle, before launch | Pre | F2 | F2 | Pass |
| D decoder confirmation, +60 and +300 | Playing | F2 | F2 | Pass |
| D EOS and final check | Post | F3 | F3 | Pass |
| E2 first check | Pre | F1 + X03 | F2 | Stop and restore |
| Clearing boot | Pre | F1 | F2 | Pass |
| Restored ready | Pre | F2 | F2 | Pass |
| Restored before launch | Pre | F2 | F2 | Pass |
| Restored playback | Playing | F2 | F2 | Pass |
| Restored EOS | Post | F3 | F3 | Pass |
| Release | Post | F3 | F3 | Pass |

All completed playbacks were within 630.3 ± 2 s of STREAMON. Every X01 poll recorded inactive with main PID zero. Events between observations are unverified.

| Playback | EOS interval (s) | X01 polls | Median gap (s) | Max gap (s) |
| --- | --- | --- | --- | --- |
| Candidate control | 630.331 | 129 | 5.0 | 5.03 |
| D | 630.302 | 129 | 5.0 | 5.02 |
| Restored stock | 630.29 | 129 | 5.0 | 5.01 |

## S4 · Restoration

| Item | Verified outcome |
| --- | --- |
| Trial files | Removed selection, records, images, directories, state location, lists, P01, Q01 and wanted link. Q01 was absent after manager reload. |
| Clearing boot | No volatile trial logs or cache. The policy matched all 6,987 original rows, C01 was absent and file digests matched. The final check after stock playback also passed. |
| Packages and metadata | Database-only downgrade restored the stock pair. A01 matched the original inode, digest and metadata. The directory attribute was checked and removed once. Backup and helper removal passed. |
| Upper layer | The verified plan covered 432 package additions and three empty unit parent directories. The original 84 entries matched after cleanup. |
| Package lock | The empty lock retained the post-transaction inode. Checks found no active package manager or open handle. Removal and absence passed. |
| Stock runtime | Both digests, relative link, performance target and process mappings matched. All 314 entries matched and 39 paths remained absent. Package verification outputs matched entry byte for byte, including 37 and 291 pre-existing differences. |
| Handoff | Playback passed. The clip, helper and rescue copies were gone. The media inventory matched entry. Root was off and UID 5001 verified before targeted disconnect. Both locks were released. The shared transport service remained running. |

The session took 77.22 minutes of the 480-minute window, including restoration. The controller reserved 60 minutes for rollback. Both identity fields were verified on 8 connections. The largest shell request was 446 bytes including the transport prefix. No manual service restart or failure reset was issued. The USB drive is no longer needed.

## Assessment

| Dimension | Conclusion |
| --- | --- |
| Functional and stability risk | The first E2 boot failed again. X03 and the secondary manager need separate investigation. Production use still requires route B review. |
| Memory benefit | The two eligible-set estimates are 3,636 and 9,208 KiB. No enabled savings were measured. |
| Performance cost | The manual run met the target. Both boot runs exceeded it, with most E2 time outside label scanning. Playback CPU was measured only on D during the trial. |
| Implementation effort | Verify manager identity and guard exits directly. To test the delay hypothesis, compare against a disabled boot with matched elapsed startup work and capture X03's own exit diagnostics. |
