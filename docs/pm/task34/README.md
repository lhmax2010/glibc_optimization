# Task 34 · Dedicated-label RELRO sharing on TV-D

**Host preflight blocked the device trial.** The shared SDB server had no running process or listening socket on the host at the last check. Host rules prohibit starting it, including through client auto-start. No connection was attempted. The TV window did not start. No RPM, rule, directory, selection file, service or privilege change was made. The current device state is **unverified**.

The archived stock data support an estimated two-library memory ceiling of **3,636 KiB at median idle and 3,376 KiB during playback** among processes passing the recorded credential checks. An actual saving, the behavior of the candidate runtime and the safety of enabling the selection remain unverified.

## Device checkpoints

| Stage | Evidence and decision |
| --- | --- |
| Entry and delivery | Hardware identity, stock runtime layout, USB checksums, release, loader configuration marker and three empty section differences are unverified. |
| P1 · Boot ordering | The [earlier timing observations](../task33/route_a_review.md) put Z01 at 1.372 s and Z02 at 4.312 s in the first sample. The archived local filesystem target reached active at 5.3681 s. These observations do not timestamp PID 1 policy loading or generator completion. Both prerequisites for early provisioning are unverified. No boot mechanism was selected or installed. |
| P2 · Control and disabled | No same-day control, installation or disabled boot. Only archived stock data are reported below. |
| P3 · Isolation | No rule was loaded. The live policy difference, directory attributes, same-domain publication, private fallback, rejected credentials, direct access, address confidentiality and mapping lifetime are unverified. The host fixture check below does not satisfy this gate. |
| E · Restart eligibility | No service was restarted. Recovery within 60 seconds, dependent units, display and playback are unverified. There is no qualified subset or measured subset ceiling. |
| P4 · Enabled | No product selection. Hit and fallback counts, cache usage, shared pages under the candidate, startup timing, CPU changes, playback completion, service failures and crash counts are unverified. No enabled versus disabled comparison is available. |
| P5 · Restoration | No changes to undo. This session did not recheck the policy, package records, 314 entries, 39 absences, runtime links, overlay inventory, service health or ordinary UID. |

## Historical stock controls

Each row is a median of three sweeps on one boot, in KiB except process counts. The last row summarizes nine boot medians with their minimum and maximum. B01–B04 are [four original boots](../task29/README.md), V01 is the [restoration boot](../task30/README.md), C01, C02 and V02 are [two controls and a restoration](../task31/README.md), and V03 is the [next restoration](../task32/README.md). C01 in the tables denotes a control boot. The cache label uses a separate naming scheme. [Task 33](../task33/README.md) application launch samples lack comparable full-system sweeps.

All 54 archived sweeps have a successful pre-capture `sync` and cache-drop receipt (value 3). The system Pss and assembly-excluded Pss matched the prior sweep records in every case. Idle samples were scheduled near 480, 530 and 580 seconds of uptime. Playback samples were scheduled 60, 300 and 600 seconds after hardware decoder start.

Dirty columns sum RELRO Private_Dirty attributed by the [ELF and smaps scanner](../../../tools/relro_scan/scan.py) using each boot's program headers. This excludes mappings that cannot be attributed. D01 uses the historical effective UID, label and zero effective capabilities. The screened subset additionally requires matching real, effective and saved IDs for the domain user and group and empty permitted and inheritable capabilities. These snapshots cannot prove loader admission at exec time.

### Idle

| Boot | System dirty | D01 dirty | Screened dirty | Screened PIDs | System Pss | Pss without assemblies |
| --- | --- | --- | --- | --- | --- | --- |
| B01 | 95,696 | 23,948 | 23,148 | 22 | 396,236 | 390,176 |
| B02 | 95,304 | 23,948 | 23,148 | 22 | 401,525 | 393,390 |
| B03 | 95,696 | 23,948 | 23,148 | 22 | 395,773 | 392,761 |
| B04 | 95,676 | 23,948 | 23,148 | 22 | 402,998 | 395,466 |
| V01 | 95,304 | 23,948 | 23,148 | 22 | 400,486 | 392,536 |
| C01 | 95,304 | 23,948 | 23,148 | 22 | 400,682 | 393,462 |
| C02 | 95,304 | 23,948 | 23,148 | 22 | 396,316 | 393,336 |
| V02 | 95,304 | 23,948 | 23,148 | 22 | 396,044 | 388,724 |
| V03 | 95,676 | 23,948 | 23,148 | 22 | 402,600 | 394,884 |
| Median (range) | 95,304 (95,304–95,696) | 23,948 (23,948–23,948) | 23,148 (23,148–23,148) | 22 (22–22) | 400,486 (395,773–402,998) | 393,336 (388,724–395,466) |

### Playback

| Boot | System dirty | D01 dirty | Screened dirty | Screened PIDs | System Pss | Pss without assemblies |
| --- | --- | --- | --- | --- | --- | --- |
| B01 | 98,660 | 22,880 | 22,080 | 21 | 452,730 | 446,670 |
| B02 | 98,288 | 22,880 | 22,080 | 21 | 455,318 | 447,183 |
| B03 | 98,660 | 22,880 | 22,080 | 21 | 450,090 | 447,078 |
| B04 | 98,660 | 22,880 | 22,080 | 21 | 456,865 | 449,333 |
| V01 | 98,288 | 22,880 | 22,080 | 21 | 454,778 | 446,828 |
| C01 | 98,288 | 22,880 | 22,080 | 21 | 455,931 | 448,711 |
| C02 | 98,288 | 22,880 | 22,080 | 21 | 451,247 | 448,267 |
| V02 | 98,288 | 22,880 | 22,080 | 21 | 452,633 | 445,313 |
| V03 | 98,660 | 22,880 | 22,080 | 21 | 456,652 | 448,936 |
| Median (range) | 98,288 (98,288–98,660) | 22,880 (22,880–22,880) | 22,080 (22,080–22,080) | 21 (21–21) | 454,778 (450,090–456,865) | 447,183 (445,313–449,333) |

## First two libraries under the recorded credential screen

The archived sweeps gave the same counts on all nine boots at each respective time point. The two libraries cover different numbers of processes. Distinct PIDs counts their union. Pages count 4 KiB mappings across processes. Each L1253 mapping had 43 private dirty pages and each L1252 mapping had 22. All 1,512 process-library observations had zero shared clean and shared dirty pages and resident size equal to the dirty span.

| Scenario | Sweep | L1253 PIDs | L1252 PIDs | Distinct PIDs | Private pages | Shared pages | Dirty KiB | L1253 ceiling | L1252 ceiling | Combined KiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Idle | idle1 | 17 | 14 | 17 | 1,039 | 0 | 4,156 | 2,752 | 1,144 | 3,896 |
| Idle | idle2 | 16 | 13 | 16 | 974 | 0 | 3,896 | 2,580 | 1,056 | 3,636 |
| Idle | idle3 | 15 | 12 | 15 | 909 | 0 | 3,636 | 2,408 | 968 | 3,376 |
| Playback | play60 | 15 | 12 | 15 | 909 | 0 | 3,636 | 2,408 | 968 | 3,376 |
| Playback | play300 | 15 | 12 | 15 | 909 | 0 | 3,636 | 2,408 | 968 | 3,376 |
| Playback | play600 | 15 | 12 | 15 | 909 | 0 | 3,636 | 2,408 | 968 | 3,376 |

For each library the estimate retains one physical copy and counts at most the measured dirty bytes in each other mapping. Here all mappings cover the full span, so the ceiling is 172 KiB × (L1253 count − 1) plus 88 KiB × (L1252 count − 1). The estimate assumes that every page matches and all screened processes can use the same image. Real page equality, admission, cache overhead and service eligibility are unverified. A drop in private dirty accounting need not equal a system Pss saving.

The [previous 4,412 KiB estimate](../task33/route_a_review.md) used an earlier image and population. The current historical screen gives 776 KiB less at median idle and 1,036 KiB less during playback. If only restarted services participate, recalculate from their observed mappings in each paired sample. The whole-domain figures cannot be credited to that subset.

## Archived playback counters

Four controls had paired start and near-end counters with matching media PID and process start ticks. EOS is elapsed time since decoder start. CPU windows cover only the measured interval within playback. System busy time excludes idle and I/O wait from the first eight aggregate counters. Media time sums process user and system time. Both use the [recorded 250 ticks per second](../task32/README.md#playback-cpu). Sampling contributes to CPU time.

| Boot | EOS s | CPU window s | Busy core-s | Media CPU s |
| --- | --- | --- | --- | --- |
| C01 | 630.305 | 612.88 | 574.92 | 95.22 |
| C02 | 630.332 | 624.29 | 645.96 | 92.46 |
| V02 | 630.336 | 623.82 | 590.97 | 92.32 |
| V03 | 630.334 | 624.29 | 522.86 | 95.66 |

## Host fixture check

An ARMv7 shared object built from the [synthetic fixture](../task11/evidence/fixture.c) had 51,200 relative relocations and a 204 KiB RELRO segment. An ordinary non-secure QEMU user-mode process loaded it and passed two full table checks before unloading. This tested the fixture with the host's ARM sysroot. The candidate loader was unavailable.

## Assessment

| Dimension | Finding |
| --- | --- |
| Functional and stability risk | Unverified on the candidate. The isolation and playback gates remain open. The trial authorization does not replace the separate platform review. |
| Memory benefit | Historical ceilings only. Stock system Pss spans 7,225 KiB idle and 6,775 KiB playing across boot medians. Both spans exceed the estimated two-library opportunity. Compare matched D01 dirty pages and actual sharing before interpreting system Pss. |
| Performance cost | Candidate startup and playback CPU deltas are unverified. |
| Implementation effort | Early provisioning needs proof of both ordering conditions. Otherwise the late method needs matched service restarts and a new subset estimate. Neither duration was measured. |
