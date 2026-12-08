> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# PG 0 Decisive Fact-Finding (TV `.26`)

- Date: 2026-08-06 (Q 3: 11:36:07 – 11:42:23 UTC)
- Channel: `ssh -T root@<PRODUCT_BOARD_IP>`, root, keepboard-interactive, no PTY; `.26` no sdb
- Method:Q 1  From reconnaissance  3  Freeze TSV Extract and Use the Current  `/proc/PID/auxv`  Review. Q 2  Comparison pool/child Initial environment and reverse systemd. Q 3  Yes.  `/dev/shm`  Write  30 % Balloons and every  10  s Sample
- Original evidence root directory: `board_results/pg0_decisive_probe_20260806/`

Execute entry (the password is not included in the command or report):

```sh
ssh -T root@<PRODUCT_BOARD_IP> 'sh -s' < collect_q1_q2.sh
scp -O -r root@<PRODUCT_BOARD_IP>:/tmp/pg0_decisive_probe ...
ssh -T root@<PRODUCT_BOARD_IP> 'sh -s' < collect_q3.sh
scp -O -r root@<PRODUCT_BOARD_IP>:/tmp/pg0_decisive_probe ...
```

Q 1 / Q 2 and Q 3 exit codes are 0; the backfill exit codes are 0. For the first time, `q2_env` was returned to 1 because it was a directory and was then `scp -O -r` to pull back the complete 25 Q 1 / Q 2 files; the transmission was abnormally unimpacted by board.

## 1. Self-inspection

Both collecting and cleaning scripts execute the following doors before any collection/writing of tmpfs:

```text
IDENTITY_OK=PRODUCT_BOARD
kernel=6.12.60
NAME=Tizen
VERSION="10.0.0 (<PRODUCT_IMAGE>)"
PRETTY_NAME="<PRODUCT_IMAGE>"
BUILD_ID=<PRODUCT_BUILD_ID>
```

Scripts reject `rpi4`, `unified-dev`, non-`6.12.60` and non-`<PRODUCT_IMAGE>`. Evidence: `raw/q1_q2_complete/identity.out`.

** Decision-making to unlock v 3:** The data in this report belong to the TV product board `.26`, not RPI 4 `.25`.

## 2 Q 1: TOP Target AT_SECURE

“glibc Stacks continue to be detected  3  of the same calibre: `[heap]`  Add  1 MiB  Alignment arena-like Anonymous segment.  `Private_Dirty` .This is a freeze on the snapshot pile. This is a review.  AT_SECURE .

|Objective|Reconnaissance 3 PID / AT_SECURE|Current PID / AT_SECURE|glibc stack (kB;% of total Private_Dirty)|GLIBC_TUNABLES env|
|---|---:|---:|---:|---|
| `AppProcB` | 2556 / 1 | 2556 / 1 | 14,872. 44.5% |AT_SECURE = 1; glibc tables are not valid; no per-app unit|
| `AppProcD` | 562 / 1 | 562 / 1 | 10,080. 28.4% |AT_SECURE = 1; glibc tables are not valid; no per-app unit|
| `ServiceE` | 572 / 1 | 572 / 1 | 7,912. 40.6% |AT_SECURE = 1; glibc tables are not valid; no per-app unit|
| `AppProcA` | 3772 / 1 | 3772 / 1 | 4,960. 37.3% |AT_SECURE = 1; glibc tables are not valid; no per-app unit|
| `ServiceH` | 4042 / 1 | 3999 / 1 | 3,412. 31.2% |AT_SECURE = 1; glibc tables are not valid; no per-app unit|
| `ServiceD` | 1048 / 0 | 1048 / 0 | 1,948. 25.5% |AT_SECURE = 0; Pool direct subprocesses; no per-app unit, no unit|
| `ServiceL` | 613 / 0 | 613 / 0 | 964. 23.7% |AT_SECURE = 0; Pool direct subprocesses; no per-app unit, no unit|
| `enlightenment` | 265 / 0 | 265 / 0 | 2,936. 20.4% |AT_SECURE = 0; `init.scope`, no independent service unit|
| `ServiceF` | 1595 / 0 | 1595 / 0 | 996. 14.9% | AT_SECURE=0. `issue_report_agent.service` |
| `ServiceC` | 669 / 0 | 669 / 0 | 1,072. 15.7% | AT_SECURE=0. `ServiceG.service` |

10/10 AT_SECURE values correspond to 3 TSV; only `ServiceH` PID has changed from 4042 to 3999. Freezing source: `board_results/tv_recon3_20260806/product_board/final_pull/tv_recon3_product_board/c0_inventory.tsv`; current original value: `raw/q1_q2_complete/q1_current.tsv`; combined check: `derived/q1_comparison.tsv`.

** The decision to unlock v 3:** The five high volume launchpad target is AT_SECURE = 1; AT_SECURE = 0 and has a separate system unit with only `ServiceF` and `ServiceC`. The remaining AT_SECURE = 0 target has no confirmed systemd drop-in injection point.

## 3. Q 2: launchpad env Succession and unit countercheck

### 3.1.

```text
pool_pid=255
pool_ppid=241
pool_exe=/usr/bin/ServiceJ
pool_cmdline=/usr/bin/ServiceJ
pool cgroup: .../init.scope

parent_exe=/usr/bin/bash
parent_cmdline=/bin/sh /usr/bin/ServiceJ.sh init
parent cgroup: .../init.scope
```

`AppProcB`, `AppProcD`, `ServiceE`, `AppProcA`, `ServiceH`, `ServiceD` and `ServiceL` are all currently 255, all direct subprocesses of the Pool. Evidence: `raw/q1_q2_complete/q2_pool.out`, `q2_children.tsv`.

### 3.2 Environmental Gap

pool Yes.  84  A unique variable name. Each child Keep it all.  83  individual. pool And... child None of the difference is seven. child Exactly the same.:

```text
AppProcB:  LD_USE_LOAD_BIAS=1
AppProcD: LD_USE_LOAD_BIAS=1
ServiceE:      LD_USE_LOAD_BIAS=1
AppProcA: LD_USE_LOAD_BIAS=1
ServiceH:   LD_USE_LOAD_BIAS=1
ServiceD:    LD_USE_LOAD_BIAS=1
ServiceL:       LD_USE_LOAD_BIAS=1
```

The only variables for child are 85, 112, 85, 85, 85, 113, 110; therefore, this is “inheritance of 83/84 volts and addition of app variables” and does not empty the whole environment. The only actual poolchild filter is `LD_*`. Pool does not have any `GLIBC_*`, so this zero-injection observation cannot determine whether `GLIBC_TUNABLES` has a specific filter rule. The original child-by-child variant: `derived/q2_diffs/*_pool_only.txt`; the complete NUL and sorted environment: `raw/q1_q2_complete/q2_env/`.

### 3.3 system/login check original

```text
--- list-units launchpad ---
● wrt_launchpad_daemon.service  not-found inactive dead
--- list-unit-files launchpad ---
NONE
--- status pool PID ---
Failed to get unit for PID 255: PID 255 does not belong to any loaded unit.
--- status pool parent PID ---
Failed to get unit for PID 241: PID 241 does not belong to any loaded unit.
--- service MainPID/ControlPID matches ---
[No output]
--- loginctl list-sessions ---
sh: line 160: loginctl: command not found
```

`systemctl status/cat 'ServiceJ*'` does not match unit; the MainPID/ControlPID that runs through service does not match PID 255/241. `loginctl` does not exist, so there is no extra result on the side of login session. Full text: `raw/q1_q2_complete/q2_unit_loginctl.out`.

** Decision-making to unlock v 3:** Pool Environmental Succession Establishment (83/84) with a selective disappearance of `LD_USE_LOAD_BIAS`; no evidence of bRoad `clearenv`. Pool and father processes have no system unit/ drop-in paths; `GLIBC_TUNABLES` special filters are not yet covered by zero-input data.

## 4 . Q 3: PSI Maintenance and Pressure Sources

### 4.1 Security Gate Outcome: This time Q 3 is abolished

Q 3 has a dmesg baseline that already contains a continuous `.NET TP Worker` SIG 11. The last group of the baseline is uptime `11284.022711/11284.022743`; the baseline snapshot ends at `11284.492975`. The first group of additional signals is then added after `11289.023404/11289.023432`, about 4.53 s.

Combination of 10 s dmesg during the entire Q 3 period. ** 150 line ** Add SIG 11 (two-line report of 75)** The last set is uptime `11659.020419/11659.020450`; it concerns `.NET TP Worker` PID 1575 and 3602. No new LMK/OOM line was found. Original collection: `derived/q3_new_fatal_lmk_events.txt`.

The plate security check wrongly compared “Is the total number of current matching lines greater than the baseline 60”. HF kernel log causes the rounder to rotate to 58 and then back to 60, and therefore did not trigger the stop, Q 3 script eventually returned 0 wrongly. According to the hard rule of the mission, “any kind of falsignal is scrapable”,** random pages, 5 minutes of curve and their PSI-based indicators are selected to be scrapped.** No pressure was applied again after the problem was discovered.

### 4.2 Wasted original zero page/random page observation

The following are retained for evidentiary purposes only and are not valid comparisons:

|Status|Balloon.| MemAvailable before→after (kB) |Drop (kB)| swap used (kB) | zram `orig/compr/mem_used` |
|---|---:|---:|---:|---:|---|
|Zero pages| 282 MiB | 965,592→667,180 | 298,412 | 54,892→54,892 |`46116864/9236322/16166912`, no change|
|Random Page| 280 MiB | 956,016→664,376 | 291,640 | 54,892→54,892 |`46116864/9236322/16166912`, no change|

Zero-page writing and sampling is done within 0.74 s and deleted before adding SIG 11 after the first baseline; this single-point display does indeed reduce the number of MemAvailable files to approximately 282 MiB and did not enter swap/zram at that time. The random-page writing time-consuming 5.07 s occurred during the continuous SIG 11 period, so the two do not satisfy the safe door.

30 s: Memavilable 943,816 kB; panel report `BALLOON_CLEANUP_OK`. Original status block: `raw/q3_complete/q3.out`.

### 4.3 cancelled 5 minutes original time series

Original collarator writes the first three headings as avg 10/60/300, but the actual fields and values on the board are marked with avg 2/6/10; the following table only corrects the title and the values remain unchanged. Document: `derived/q3_timeseries_corrected.tsv`.

```text
elapsed_s  utc                   MemAvail_kB  swap_used  zram_orig  zram_compr  zram_mem  some_avg2/6/10  some_total  full_avg2/6/10  full_total
0          2026-08-06T11:36:44Z  663768       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
10         2026-08-06T11:36:55Z  668308       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
20         2026-08-06T11:37:05Z  671816       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
30         2026-08-06T11:37:15Z  672188       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
40         2026-08-06T11:37:25Z  672608       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
50         2026-08-06T11:37:36Z  672148       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
60         2026-08-06T11:37:46Z  671092       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
70         2026-08-06T11:37:56Z  669756       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
80         2026-08-06T11:38:06Z  669136       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
90         2026-08-06T11:38:17Z  669208       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
100        2026-08-06T11:38:27Z  668468       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
110        2026-08-06T11:38:37Z  668108       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
120        2026-08-06T11:38:47Z  667696       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
130        2026-08-06T11:38:58Z  666952       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
140        2026-08-06T11:39:08Z  666376       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
150        2026-08-06T11:39:18Z  666104       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
160        2026-08-06T11:39:29Z  665148       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
170        2026-08-06T11:39:39Z  664840       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
180        2026-08-06T11:39:49Z  663596       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
190        2026-08-06T11:39:59Z  663172       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
200        2026-08-06T11:40:10Z  662804       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
210        2026-08-06T11:40:20Z  662292       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
220        2026-08-06T11:40:30Z  660980       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
230        2026-08-06T11:40:40Z  660808       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
240        2026-08-06T11:40:51Z  660844       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
250        2026-08-06T11:41:01Z  660456       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
260        2026-08-06T11:41:11Z  659892       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
270        2026-08-06T11:41:21Z  659428       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
280        2026-08-06T11:41:32Z  658524       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
290        2026-08-06T11:41:42Z  658004       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
300        2026-08-06T11:41:52Z  657128       54892      46116864   9236322     16166912  0/0/0            2286590     0/0/0            1504018
```

Original description values for scrap curves: Memaviable minimum 657,128 kB, maximum 672,608 kB, very poor 15,480 kB; swap/zram remains the same at all times; som/full's avg 2/6/10 is all 0, `some.total` plus 0, `full.total` plus 0.

** Q 3 Factual findings and lock-out status:** Zlám did not eat single points on zero pages; valid comparison of zero pages with random pages, 5 minute maintenance, PSI main indicator selection cannot be determined from this round because SIG 11 does not meet the safety door. This fact prevents v3 from using this wheel as the basis for the PSI protocol.

## 5.

```text
IDENTITY_OK=PRODUCT_BOARD
kernel=6.12.60
PG0_TMP_CLEAN
PG0_BALLOONS_CLEAN
REMOTE_CLEANUP_RC=0
FINAL_CLEANUP_VERIFY_RC=0
```

No service restarted, no persistent position written. `/tmp/pg0_decisive_probe`, temporary files for cleaning evidence and `/dev/shm/.pg0_zero_*`, `/dev/shm/.pg0_random_*` have been deleted.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/pg0_decisive_probe.md)
