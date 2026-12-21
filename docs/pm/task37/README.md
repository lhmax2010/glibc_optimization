# Task 37 · Why X01 failed after a service restart

**Restarting U09 alone reproduced the X01 failure on stock TV-D.** All four test boots that restarted U09 ended at F3 + X01. All four without that restart ended at F3. The separate final stock playback also ended at F3. The trial used the stock runtime throughout and loaded no experimental rule.

The decisive evidence came from R8. The service manager identified the **outgoing U09 main process** as the sender that activated X01 over D-Bus. X01 later initiated shutdown on an idle callback and exited with status 1. Playback reached sink EOS on every boot. The failure was already visible during playback.

## Event sequence and interpretation

All times in this table use the same hardware log clock on R8. The first row links the sender to the main PID captured immediately before the restart. The process that subsequently replaced it had a different PID.

| Log time (s) | Observation |
| ---: | --- |
| 467.170–467.172 | The outgoing U09 process sent a bus call. The bus-name handler attributed the activation request to that PID and enqueued X01. |
| 467.197 | The manager started X01. The PID matched the later running-process check. |
| 527.426 and 587.431 | X01 logged no incoming message and advanced its idle counter to 2 and 3. |
| 634.261 | MFC started the video stream. X01 was already running. |
| 647.437 and 707.439 | The counter reached 4 and 5. |
| 713.439 | The counter reached 6 against a threshold of 5. The idle callback requested shutdown. |
| 713.441–713.443 | X01 lost its bus name. The manager started termination and X01 logged receipt of SIGTERM. |
| 713.614 | The manager recorded exit code 1 and marked X01 failed. Its restart setting prevented an automatic restart. |

R6 also logged the idle callback, loss of the bus name, SIGTERM and exit 1. R2 and R3 had matching exit statuses and lifetimes. Their internal shutdown sequences are unverified. In R8 the last two counter increments were only 6.000 s apart. The final diagnostic reported 300 s, while the measured process lifetime was 246.417 s. The reason for this discrepancy and the internal choice of exit status 1 remain **unverified**.

The interval from the U09 restart request to X01 leaving active was 246.390–246.428 s on stock. [Task 36](../task36/README.md#stop-and-health-record) recorded 246.391 s on the same measure, using the pre-request uptime and the manager's active-exit timestamp. That agreement supports a common trigger despite different playback start times. The earlier run has no matching sender trace. Its exact causal chain remains unverified.

## R0 · Stock runtime and activation

TV-D matched both registered hardware identifiers. Both original packages, the loader and libc digests, the relative libc link, the resolved performance target and its build ID matched the [Task 36 handoff](../task36/README.md#s4--restoration). All 314 catalog entries matched, including metadata, file contents or link text, labels and readable attributes. The 39 missing paths remained absent.

X01 was inactive at entry with no main PID. Its service and activation unit reported the following relationships. E01 denotes the executable path. B01 denotes the active bus-name trigger. The installed unit lists no direct dependency on any of the eight restarted units. The runtime activation in R8 was visible in the bus log.

| Property | Observed value | Reference to the eight units |
| --- | --- | --- |
| Type and restart policy | D-Bus, no automatic restart | None |
| ExecStart | E01 | None |
| After | B01, T01, T02, K01, S10 | None |
| Requires | T01, S10 | None |
| Wants, BindsTo, PartOf, Requisite | Empty | None |
| Activation | B01 lists X01 as its target. No direct socket trigger was listed. | None |

T01 and T02 are initialization targets, S10 is the system slice and K01 is the bus socket. Ordering after K01 does not establish socket activation.

When X01 ran in R2, R3, R6 and R8, the real, effective, saved and filesystem IDs matched the D01 account and group. Its label was L01, its effective capability mask was zero and it mapped both L1253 and L1252. In the other boots the manager recorded no X01 main process start during the observation window.

## Stock trials

Each row began with a distinct boot. The first check was at about 420 s of uptime. Restart requests followed the original relative order from [Task 36](../task36/README.md#e--restart-qualification), starting near 466 s. All 22 requests yielded active units with new main PIDs in 0.21–24.51 s, inside the 30 s limit. No restarted unit entered the failed set. X01 was never manually restarted.

The reference time is the observation of the last active unit, or approximately 506.43 s of uptime for the no-restart controls. Wait is the interval to the pre-play check. Launch and decoder setup followed it. No memory sampling or cache drops were performed. The last row was the independent handoff check.

| Boot | Restart order | Reference (s) | Wait (s) | STREAMON (s) | To EOS (s) | X01 failed |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | None | 506.70 | 160.00 | 672.126 | 630.251 | No |
| R2 | U01, U06, U07, U09, U10, U11, U14, U17 | 497.99 | 160.13 | 663.630 | 630.248 | Yes |
| R3 | U01, U06, U07, U09 | 470.47 | 160.13 | 636.142 | 630.279 | Yes |
| R4 | U10, U11, U14, U17 | 492.38 | 160.12 | 657.857 | 630.298 | No |
| R5 | U01, U06 | 466.67 | 160.13 | 632.214 | 630.258 | No |
| R6 | U07, U09 | 469.04 | 160.13 | 634.631 | 630.350 | Yes |
| R7 | U07 | 466.53 | 160.13 | 632.151 | 630.226 | No |
| R8 | U09 | 468.20 | 160.14 | 634.261 | 630.339 | Yes |
| final | None | 506.67 | 160.01 | 672.156 | 630.223 | No |

### X01 timeline

Start and exit are the manager's monotonic timestamps in seconds. The approximate offset subtracts the decoder log timestamp from the manager's exit timestamp. The two timestamp streams show an offset of about 1.15 s in R6 and R8. Where available, the final offset column uses the exit report and STREAMON on the **same log clock** and is preferred. A dash means the event was absent or its same-clock timing was unavailable.

| Boot | X01 during playback | Start | Exit | Lifetime | Approx. offset | Same-clock offset | Exit code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Inactive | — | — | — | — | — | — |
| R2 | Active → failed | 468.938 | 715.382 | 246.444 | +51.753 | — | 1 |
| R3 | Active → failed | 468.429 | 714.813 | 246.384 | +78.671 | — | 1 |
| R4 | Inactive | — | — | — | — | — | — |
| R5 | Inactive | — | — | — | — | — | — |
| R6 | Active → failed | 467.003 | 713.461 | 246.458 | +78.830 | +79.987 | 1 |
| R7 | Inactive | — | — | — | — | — | — |
| R8 | Active → failed | 466.042 | 712.459 | 246.417 | +78.198 | +79.352 | 1 |
| final | Inactive | — | — | — | — | — | — |

The controller polled X01 state, substate, main PID and uptime on a five-second schedule. The median gap was 5.00 s in every run. The initial decoder log read stretched one gap to 8.13 s in R1 and 7.59 s in R2. From R3 the controller queried completed log intervals. The longest subsequent gap was 5.59 s. The table uses the manager’s recorded process exit time.

### Failed-unit checks

The [reference sets](../task36/README.md#stop-and-health-record) permit subsets. Columns give actual sets, with the applicable reference in each heading. Entry from the previous stock playback was F3 against F3. Consecutive in-play checks with identical results are grouped by count and first-to-last offset from STREAMON in seconds. X01 was the only extra unit. Each occurrence was retained until the boot's checks finished.

| Boot | Boot / F2 | After batch / F2 | Before play / F2 | Playing / F2 | After play / F3 |
| --- | --- | --- | --- | --- | --- |
| R1 | F2 | F2 | F2 | F2 × 13 (+5.3 to +597.6) | F3 |
| R2 | F2 | F2 | F2 | F2 × 3 (+4.7 to +7.5), F2 + X01 × 11 (+52.5 to +597.5) | F3 + X01 |
| R3 | F2 | F2 | F2 | F2 × 3 (+7.2 to +57.5), F2 + X01 × 10 (+82.5 to +597.5) | F3 + X01 |
| R4 | F2 | F2 | F2 | F2 × 12 (+7.7 to +597.6) | F3 |
| R5 | F2 | F2 | F2 | F2 × 12 (+7.8 to +597.6) | F3 |
| R6 | F2 | F2 | F2 | F2 × 3 (+7.2 to +57.5), F2 + X01 × 10 (+82.5 to +597.5) | F3 + X01 |
| R7 | F2 | F2 | F2 | F2 × 12 (+7.4 to +597.5) | F3 |
| R8 | F2 | F2 | F2 | F2 × 3 (+7.6 to +57.4), F2 + X01 × 10 (+82.4 to +597.4) | F3 + X01 |
| final | F2 | F2 | F2 | F2 × 12 (+7.2 to +597.6) | F3 |

## Consequence for late-start measurements

The three splits isolated G1, then U07 + U09, then U09. The U09-only run reproduced the failure and the U07-only run did not. This establishes a stock reproduction without the candidate. Each subset was tested once, so its long-run failure probability is unverified. Every trial included playback. Whether the same exit would occur without playback remains unverified.

For the next paired trial, omit U09 from both restart lists, requalify the remaining seven together and recalculate their mapping counts and ceiling. That exact seven-unit combination has yet to be tested. Keep X01 in the health checks. These results establish no memory benefit or product deployment approval.

## Media and handoff

The only file placed by the trial was the approved clip. The same source, UID 5001, destination and filename were used as in Task 36. The media directory was on a separate data mount. Its inventory gained one file and lost none. The on-device SHA-256 matched the earlier receipt. The owner was the D01 account, the group was its primary group, the mode was 0757 and the label was M01. Task 36 recorded no file metadata for comparison, so historical equality is **unverified**. The digest matched after each boot. Owner, group, mode, label, size and inode matched the new baseline before every playback. UID 5001 launched playback from the readable clip. R1 confirmed playability through sink EOS.

The final boot used no service restarts. Both stock checks around its playback passed, including all 314 entries and 39 absences. Playback ended at F3. The clip was removed and its absence verified. The media directory returned to its original 21 entries. All 84 entries in the tracked root upper inventory matched before placement, after placement and at release. No trial directories were created. Both device identifiers matched on all ten connections. Root was turned off, UID 5001 verified and the target disconnected after 213.5 minutes of the 300-minute window. Both locks were released and the shared server remained running.

## Appendix · Prior failed-unit records

The archive contains 162 failed-unit snapshots from 50 distinct boot IDs across Tasks 24–36. X01 appeared in one snapshot, after playback in H49 ([the first A run](../task36/README.md#stop-and-health-record)). Among boots with an observation for that phase, X01 appeared in 0/50 before playback, 0/43 during playback and 1/40 after playback. These are observed failed states. An exit between checkpoints can go undetected.

The table gives X01 appearances divided by the number of checks. A dash means no checkpoint was recorded for the phase. Checks were matched to the command log, then grouped by boot ID. H34 and H46 span task boundaries. A follow-up check on the same boot after playback counts in the last column. Interrupted runs contribute only the checks they actually completed. Tasks 24–26, 28 and 35 had no qualifying snapshots. The archive mixes stock and trial images and includes unequal observation counts per boot.

| Boot | Source task | Before | Playing | After |
| --- | --- | --- | --- | --- |
| H01 | 27 | 0/2 | 0/1 | 0/1 |
| H02 | 27 | 0/3 | — | — |
| H03 | 27 | 0/1 | 0/1 | — |
| H04 | 27 | 0/1 | 0/1 | — |
| H05 | 27 | 0/2 | 0/1 | 0/1 |
| H06 | 27 | 0/2 | — | — |
| H07 | 29 | 0/1 | — | — |
| H08 | 29 | 0/1 | 0/1 | 0/1 |
| H09 | 29 | 0/1 | 0/1 | 0/1 |
| H10 | 29 | 0/1 | 0/1 | 0/1 |
| H11 | 29 | 0/1 | 0/1 | 0/1 |
| H12 | 30 | 0/1 | 0/1 | 0/1 |
| H13 | 30 | 0/1 | 0/1 | 0/1 |
| H14 | 30 | 0/1 | 0/1 | 0/1 |
| H15 | 30 | 0/1 | — | — |
| H16 | 30 | 0/1 | 0/1 | 0/1 |
| H17 | 31 | 0/1 | 0/1 | — |
| H18 | 31 | 0/1 | 0/1 | 0/1 |
| H19 | 31 | 0/1 | 0/1 | 0/1 |
| H20 | 31 | 0/1 | 0/1 | 0/1 |
| H21 | 31 | 0/1 | 0/1 | 0/1 |
| H22 | 31 | 0/1 | 0/1 | 0/1 |
| H23 | 31 | 0/1 | 0/1 | 0/1 |
| H24 | 32 | 0/1 | 0/1 | 0/1 |
| H25 | 32 | 0/1 | 0/1 | 0/1 |
| H26 | 32 | 0/1 | 0/1 | 0/1 |
| H27 | 32 | 0/1 | 0/1 | 0/1 |
| H28 | 32 | 0/1 | 0/1 | 0/1 |
| H29 | 32 | 0/1 | 0/1 | 0/1 |
| H30 | 32 | 0/1 | 0/1 | 0/1 |
| H31 | 32 | 0/1 | 0/1 | 0/1 |
| H32 | 32 | 0/1 | 0/1 | 0/1 |
| H33 | 32 | 0/1 | — | — |
| H34 | 32, 33 | 0/1 | 0/1 | 0/2 |
| H35 | 33 | 0/1 | 0/1 | 0/1 |
| H36 | 33 | 0/1 | 0/1 | 0/1 |
| H37 | 33 | 0/1 | 0/1 | 0/1 |
| H38 | 33 | 0/1 | 0/1 | 0/1 |
| H39 | 33 | 0/1 | 0/1 | 0/1 |
| H40 | 33 | 0/1 | 0/1 | 0/1 |
| H41 | 33 | 0/2 | — | — |
| H42 | 34 | 0/1 | 0/1 | 0/1 |
| H43 | 34 | 0/1 | 0/1 | 0/1 |
| H44 | 34 | 0/1 | 0/1 | 0/1 |
| H45 | 34 | 0/1 | 0/1 | 0/1 |
| H46 | 34, 36 | 0/2 | 0/1 | 0/2 |
| H47 | 36 | 0/2 | 0/1 | 0/2 |
| H48 | 36 | 0/11 | — | — |
| H49 | 36 | 0/5 | 0/2 | 1/1 |
| H50 | 36 | 0/3 | 0/1 | 0/2 |
| All | 24–36 | 0/74 | 0/44 | 1/44 |
