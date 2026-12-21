# Task 36 · Late-start shared RELRO on TV-D

**Stopped after boot 1, state A. TV-D was restored and verified.** The synthetic isolation checks passed and eight services qualified. At the post-playback checkpoint the failed set was F3 plus X01. X01 was outside the restart list. The controller stopped before selecting either product library. No enabled measurement or paired saving exists.

The observed subset had 1,992 KiB of private dirty RELRO in the two libraries. **1,732 KiB is the subset ceiling**, assuming every page can be shared and retaining one copy per library. The fraction realized is unverified.

## S0 · Entry and installation

- Both registered hardware identifiers matched on every connection. The original two packages, loader and libc digests, relative link, versioned performance target, ownership, modes, labels, 314 entries and 39 absences matched the earlier stock inventory. Both package verification outputs matched byte for byte, including pre-existing differences.
- On-device USB verification passed all 26 entries. The manifest and report matched [Task 34](../task34/README.md). The report identified the approved release, patches 0001–0009, loader configuration marker 1 and empty section differences for all three runtime objects. No package or USB runtime payload was transferred to the host.
- The original A01 inode was retained by hard link with a separate standby copy. Rescue libraries and an interactive shell were checked before the normal two-package upgrade. A fresh UID 5001 shell listed the root directory immediately after installation and again after the performance layout was put in place.
- The original relative link layout pointed at the candidate performance payload. Size, digest, build ID, owner, mode and label checks passed. The loaded policy and on-disk policy file digests matched stock. After reboot the mapped loader and libc device/inode and digest checks passed for PID 1 and both resident controls. The disabled functional playback reached sink EOS in 630.215 s.

## S1 · Source basis and live controls

**Vendor source verified by the PM.** The PM supplied the source review for the vendor 6.12 tree at sublevel 60. TV-D reported 6.12.60. The PM confirmed the process assignment restriction for Web and Star and the administrative authorization required for Hat assignment or delegation. No special-label acquisition was attempted. The version match alone cannot establish binary identity.

The public counterparts are the [process label checks](https://github.com/gregkh/linux/blob/v6.12.60/security/smack/smack_lsm.c#L3518-L3557), [administration of self-relabel permissions](https://github.com/gregkh/linux/blob/v6.12.60/security/smack/smackfs.c#L2584-L2603) and [built-in decisions and implied lock permission](https://github.com/gregkh/linux/blob/v6.12.60/security/smack/smack_access.c#L75-L165). The earlier L01 lock decision is consistent with write implying lock. The only explicit grant in this trial was L01 → C01 `rwxat`.

Before C01 was created the device helper returned the following positive decisions. O01 and O02 are existing object aliases. The comparison column for C01 comes from [Task 34](../task34/README.md#direct-checks-and-stop-decision).

| Subject | L01 | O01 | O02 | C01, previous trial |
| --- | --- | --- | --- | --- |
| Web | rwxatl | rwxatl | rwxatl | rwxatl |
| Hat | rwxal | rwxatl | rxl | rxl |

The first exact-vector comparison flagged extra answers for Hat. The original loaded policy already contained Hat → L01 `rwxa` and Hat → O01 `rwxat`. O02 had no matching explicit entry and reproduced the previous C01 vector exactly. All requested built-in positive decisions were present across these controls. The additional permissions on L01 and O01 were accounted for before proceeding. These comparisons cover the tested objects only.

| Process label check | Numeric PID entries | Exited during scan | Special labels seen |
| --- | --- | --- | --- |
| S1 | 325 | 1 | 0 |
| Immediately before S2 grant | 324 | 1 | 0 |
| Boot 1 after stabilization | 326 | 1 | 0 |
| Immediately before boot 1 grant | 326 | 1 | 0 |

No surviving process in these scans had Hat, Web, Star, Huh or C01. The PM exception applied only to this trial. A snapshot cannot establish continuous absence. Route B review remains required for deployment.

## S2 · Synthetic isolation

Both grants increased the sorted loaded policy from 6,987 to 6,988 entries by exactly the approved row with zero deletions. Policy file hashes did not change. The volatile parent was staged root-owned at 0700 with Floor and published at 0711 without transmute. Its D01 child had the domain owner and group, 0700, C01 and transmute. Both published files had mode 0400 and C01.

The [fixture](../task11/evidence/fixture.c) checked 51,200 pointer slots before and after each test interval. Counts are 4 KiB pages. Loader counters and the test process's read-only image mappings agreed. The address column reports hint hits / attempts. Digests refer to the image and record together.

| Case | File pages | Private pages | Address | Result or fallback | Exit | Digests |
| --- | --- | --- | --- | --- | --- | --- |
| No selection, initial | 0 | — | — | Ordinary load | 0 | No pair yet |
| D01 producer | 51 | 0 | 0/0 | Produced | 0 | First pair |
| D01 peer | 51 | 0 | 1/1 | Consumed | 0 | Same |
| Domain UID and L01 with nonzero effective capability | 0 | 51 | 0/0 | Directory rejected, zero record reads | 0 | Same |
| Credentials dropped before load | 51 | 0 | 1/1 | Consumed under final matching credentials | 0 | Same |
| Same UID with L02 | 0 | 51 | 0/0 | Directory rejected | 0 | Same |
| Different UID with L01 | 0 | 51 | 0/0 | Directory rejected | 0 | Same |
| Reader held across name removal | 51 | 0 | 1/1 | Old read-only mapping survived | 0 | Names retired |
| New process after removal | 51 | 0 | 0/0 | Produced a new generation | 0 | Both changed |
| Selection removed | 0 | — | — | Ordinary load | 0 | Second pair unchanged |

With no selection the loader suppresses diagnostics. The fixture observed zero image pages in both checks. Exact private dirty residency in those two cases is unverified. The capability test used the nonzero-capability alternative. Secure execution was not separately tested. The credential test permanently dropped the administrative user and group to D01 before loading the fixture. All recorded user and group IDs then matched and the three capability sets were empty. It tested consistent use of the new identity. No earlier cache mapping was carried across that credential change.

During name retirement the held process retained its original read-only mapping, now marked deleted. The replacement producer completed while that mapping was still held. The old process passed its second table check and reported 51 file pages again. The replacement image and record had new digests. After deselection and reboot, the cache was absent, the rule was gone and all 6,987 original policy rows and file hashes matched.

| Subject | Traverse and list | Record and image reads | Create entry | Write, append, rename, remove, mode change on both files | Directory creation inside, rename, removal, mode change |
| --- | --- | --- | --- | --- | --- |
| L02, domain account | Denied | Denied | Denied | Denied | Denied |
| L01, other account | Denied | Denied | Denied | Denied | Denied |
| D01 control | Allowed | Allowed | Allowed | Record append denied | Other changes untested |

Both negative clients returned denial statuses. The enclosing test processes completed successfully. A transient test unit timed out waiting for completion after reporting a denied record removal. Both digests still matched. One repeat confirmed denial and a normal test exit. No successful out-of-domain read or write was observed.

## E · Restart qualification

The selector, directories and rule were absent. The screen required matching real, effective and saved IDs, the domain label, empty inheritable, permitted and effective capability masks and a target mapping. Seventeen processes matched. Fifteen were service leaders. Two subordinate processes were excluded. The seven other exclusions were viewer or input-source paths, network delivery with a dependent update unit, an HTTP endpoint, network registration and two network-facing servers. None of the eight shortlisted units was PID 1, the transport, a display service or a network service.

Each unit was requested once in qualification. All returned active with a new leader and the same target libraries within 30 seconds. The final rescan confirmed all eight. No failed dependent, new dump or transport loss was observed. The foreground check used the platform focus indicator. Physical screen appearance is unverified. Times run from device uptime before the request to the first observation of active with a new PID, including polling delay.

| Unit | L1253 leaders | L1252 leaders | E seconds | Boot 1 A seconds |
| --- | --- | --- | --- | --- |
| U01 | 1 | 1 | 0.30 | 0.22 |
| U06 | 1 | 1 | 0.25 | 0.34 |
| U07 | 1 | 1 | 0.89 | 0.75 |
| U09 | 1 | 1 | 2.17 | 2.13 |
| U10 | 1 | 1 | 0.74 | 1.18 |
| U11 | 1 | 1 | 0.25 | 0.33 |
| U14 | 1 | 0 | 0.25 | 0.22 |
| U17 | 1 | 1 | 24.71 | 23.96 |

Qualification times had a median of 0.52 s (0.25–24.71). Boot 1 A had a median of 0.545 s (0.22–23.96). Boot 1 A repeated the qualification order. No B timings were obtained.

| Library | Qualified leaders | Private pages per leader | Baseline KiB | Estimated ceiling KiB |
| --- | --- | --- | --- | --- |
| L1253 | 8 | 43 | 1,376 | 1,204 |
| L1252 | 7 | 22 | 616 | 528 |
| Both | 8 distinct | — | 1,992 | 1,732 |

Each ceiling is 4 KiB × private pages per leader × (mapping leaders − 1). The two files span distinct pages and the same leader can map both. No unqualified service or additional child contributes to this estimate.

## S3 · Interrupted paired measurement

A means sharing off and B means sharing on. The planned orders were A → B, B → A and A → B. Boot 1 started in A, with the rule and directories present and no selection file. Each of the six sweeps had a successful `sync` and cache drop of 3 immediately before capture. The [scanner](../../../tools/relro_scan/scan.py) matched live ARM program headers and mapping addresses. All eight restarted PIDs retained their start ticks, credential screen and library membership across the six sweeps. The observed idle offsets were 61.46, 110.70 and 160.71 s from the final active observation. Playback offsets were 60.30, 300.82 and 600.35 s from MFC STREAMON.

Values are three-sweep medians in KiB. Subset dirty is two-library RELRO Private_Dirty for the eight qualified leaders. Screened dirty includes all processes passing the credential filter for those two libraries. System and D01 dirty cover all attributed libraries. D01 uses the historical account, label and zero effective capability filter. Assembly exclusion was computed per sweep.

| Scene | Boot | State | Subset dirty | Screened dirty | System dirty | D01 dirty | System Pss | Pss excluding assemblies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Idle | 1 | A only | 1,992 | 3,896 | 95,388 | 23,652 | 410,267 | 408,719 |
| Playback | 1 | A only | 1,992 | 3,636 | 98,648 | 22,868 | 463,613 | 462,065 |
| Idle | 1 | B | — | — | — | — | — | — |
| Playback | 1 | B | — | — | — | — | — | — |
| Idle | 1 | B − A | — | — | — | — | — | — |
| Playback | 1 | B − A | — | — | — | — | — | — |
| Idle | 2 | A, B, B − A | — | — | — | — | — | — |
| Playback | 2 | A, B, B − A | — | — | — | — | — | — |
| Idle | 3 | A, B, B − A | — | — | — | — | — | — |
| Playback | 3 | A, B, B − A | — | — | — | — | — | — |

All six A sweeps had 344 private dirty pages for L1253 and 154 for L1252 in the subset. Both had zero shared pages. The cache was empty before and after sampling, with 0 KiB reported by the device. No product producer or consumer was observed. Diagnostic counters for ordinary services were unavailable. A had sharing off, so these are not fallback events. Product hit rates, B page counts, fallback reasons, B − A medians and ranges, and realized fraction of the ceiling are **unverified**. Zero pairs completed.

The A playback CPU window spanned 623.62 s. System busy time was 542.664 core-seconds and the media process used 91.452 CPU seconds. The system sum excludes idle and I/O wait from the first eight counters. Media user and system ticks used the same PID and start time at both ends, at 250 ticks/s. This interval includes sampling. There is no comparative performance result.

### Stop and health record

F1, F2 and F3 are the [previous reference sets](../task34/README.md#playback-cpu-and-health) with five, six and seven units. The pre-play and in-play limit was F2. The post-play limit was F3. A subset passes. The restarted unit also had to be healthy.

| Checkpoint | Phase | Actual | Reference |
| --- | --- | --- | --- |
| Stock entry following prior playback | Post | F3 | F3 |
| S0 installed boot, ready for playback | Pre | F1, F2 | F2 |
| S0 playback | Playing | F2 | F2 |
| S0 completion, S2 probe recheck | Post | F3, F3 | F3 |
| E stabilized, restart batch start | Pre | F2, F2 | F2 |
| E after U01, U06, U07, U09 | Pre | F2 at each | F2 |
| E after U10, U11, U14, U17, final rescan | Pre | F2 at each | F2 |
| Boot 1 initial, early, stable | Pre | F1, F1, F2 | F2 |
| A batch complete, immediately before playback | Pre | F2, F2 | F2 |
| A playback start and in-play recheck | Playing | F2, F2 | F2 |
| A completion | Post | **F3 plus X01** | F3 |
| Restored boot, early check, playback readiness | Pre | F1, F2, F2 | F2 |
| Restored playback | Playing | F2 | F2 |
| Restored completion and handoff | Post | F3, F3 | F3 |

X01 was outside the eight units. Its main process exited with status 1. The manager's active-exit timestamp was 718.431 s, about 23.18 s after decoder start. The failed-set check after EOS detected X01. The three playback sweeps therefore sampled a system in which X01 had already left the active state. The controller stopped before B and did not restart X01. No dump file was observed. The cause is **unverified**. The failure occurred with no product library selected.

| Playback | STREAMON to sink EOS, s | Timing criterion | Health |
| --- | --- | --- | --- |
| S0 installed | 630.215 | Pass | Pass |
| Boot 1 A | 630.281 | Pass | Stop |
| S4 restored | 630.325 | Pass | Pass |

## S4 · Restoration

1. The selector was already absent. The empty trial directories were removed. Reboot cleared the volatile rule. Sorted policy rows matched all 6,987 originals, C01 was absent and policy file hashes matched. The checks passed again after stock boot and after playback.
2. The database-only downgrade succeeded. A01 returned to its original inode and digest with matching metadata. The approved directory attribute was checked read-only, removed once and verified absent. The temporary tool was deleted. All 432 installation additions were checked against the upper catalog and removed. The new, empty database lock had the same inode after both transactions. No package manager or open handle was found before its verified removal.
3. Both original packages, runtime hashes, relative link and performance target matched. PID 1 and the two resident controls mapped the verified stock loader and libc. All 314 recorded entries and 39 absences matched. The two package verification outputs retained their original status 1 and matched all 37 and 291 diagnostic lines respectively. The upper inventory returned to 84 original entries after rescue cleanup.
4. The final replay met the EOS limit and finished at F3 with no dump. The test clip, tools, synthetic files and rescue copies were removed. Root was turned off, UID 5001 was confirmed, the target was disconnected and both locks were released. The shared server remained running. Six connections were identity-checked. Total device time was 82.6 minutes against 420 allowed. The USB delivery is no longer required.

## Assessment

| Dimension | Finding |
| --- | --- |
| Functional and stability risk | The synthetic cases passed. X01 failed during A. Its cause and product-enabled behavior remain unverified. |
| Memory benefit | Estimated subset ceiling of 1,732 KiB. No measured saving or whole-domain projection. |
| Performance cost | A alone supplies restart and CPU observations. The incremental cost is unverified. |
| Implementation effort | Resolve the X01 failure with the service owner before another paired trial. Product use still needs Route B review. |
