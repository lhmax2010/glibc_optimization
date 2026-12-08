> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# Periodical target ServiceA directed pebble measurement

- Host Date: 2026-08-14 (Asia/Shanghai)
- Board end window: 2026-08-14 01:55:47.993 - 02:06:47.716 (`-0700`)
- Channel: SSH root, no PTY; collect group stdin into signed `sh`
- Boundary: No package installed, no binary pushed, no debugger injected, no service restarted, no configuration modified
- Name: The full text only uses the existing public repository code

> ** 2026-09-01 Withdrawn/amended notes (reserved):** § 3.2 Rounded `fall_edge`
> `4.166497–24.460553 s` and median `19.683240 s` can be recalculated, but the old algorithm drops "first time out"
> 90 % Peak Belt "to the "Window Downpoint" waiting time factored into the drop-down line, and thus revoked as release
> (b) `peak_band` is also affected by the same discrete right border and no longer exists as a real peak.
> The official replacement calculator is the first observation since Peak to reach `PD <= valley + 5% × (peak−valley)`.
> _Other Organiser
> `5.223693–8.910626 s`, medium `8.179733 s`. This is the top sample of the code named 1 s series.
> Not an exact mechanism for a long time. The release rate at the old `fall_start` point is
> `99.632503/99.679693/93.364269/58.957460/47.817460/32.686084/98.522622/55.662983%`,
> And so the collapse of the heterogeneity is no longer referred to as the “step back”. Peak/valley range, Valley level and
> P 0 `3464`  ⁇  R 8 `4252 kB` (`+788 kB`) is not affected by this period.
> See [`cyclic_fall_mechanism_attribution_v2_20260901.md`](cyclic_fall_mechanism_attribution_v2_20260901.md) for further details.

## 1. Identity, environment and objectives

The identification door passes through:

```text
IDENTITY_OK
kernel=6.12.60
arch=armv7l
VERSION="10.0.0 (<PRODUCT_IMAGE>)"
vk_send=/usr/bin/vk_send
glibc-2.40-1.12.armv7l
GNU C Library 2.40, compiled by GNU CC 14.2.0
MemTotal:      1599416 kB
MemAvailable:  808624 kB
zram size/used: 1039320/92940 kB
overcommit_memory=1
```

`MemAvailable` is 737800-801396 kB in the official window and Zram is used as
92684-92940 kB.

Full process image to obtain 315 readable processes. Formal collection is reserved to reduce smaps ' past costs.
4 objectives; P 0 baseline takes 60 s as the last actual sampling point for the static period:

|Objective|Role| PID | glibc heap PD (kB) | other-anon PD (kB) | file-backed PD (kB) |
|---|---|---:|---:|---:|---:|
| `ServiceA` |Main target for this round| 3953 | 3464 | 4300 | 2656 |
| `ServiceB` |Another round of candidates| 692 | 3940 | 4440 | 2176 |
| `ServiceH[ServiceK]` |Platform Channel Loader Contrast| 3740 | 13252 | 25724 | 4324 |
| `ServiceE` |Web Runtme No Response Contrast| 545 | 8772 | 2120 | 7800 |

Four PIDs remained unchanged in the 660 sample points, each of which had 660 line and no `NA`.

### vk_send preview

`ServiceH[ServiceK]` is `PAUSED/STATUS_BG` before rehearsal; sent `73` becomes
`RESUMED/STATUS_FOCUS`; sent `182` and returned to `RESUMED/STATUS_BG`. This mirror is now available
The `vk_send` return code is still 1, consistent with the previous round, when the key is effective. The formal window is activated after the preview is passed.

## 2. Keyline Timeline

A fixed sequence `73,116,116,116,182,96,96,95,95,138,182` is sent out on each round. The following table shows
The actual seconds and keys of the plate relative to the collator starting point; complete absolute time stamp
`derived/key_timeline_alias.tsv`.

|Round|Actual timeline (elapsed s / key)|
|---|---|
| R1 | 60.055/73; 63.185/116; 64.272/116; 65.097/116; 66.144/182; 69.176/96; 73.192/96; 77.095/95; 81.123/95; 85.155/138; 89.208/182 |
| R2 | 120.054/73; 123.544/116; 124.113/116; 125.607/116; 126.820/182; 129.164/96; 133.252/96; 137.105/95; 141.122/95; 145.122/138; 149.239/182 |
| R3 | 180.064/73; 183.447/116; 185.015/116; 185.437/116; 186.179/182; 189.580/96; 193.305/96; 197.093/95; 201.131/95; 205.046/138; 209.660/182 |
| R4 | 240.046/73; 243.271/116; 244.308/116; 245.435/116; 246.176/182; 249.479/96; 253.132/96; 257.105/95; 261.158/95; 265.047/138; 269.036/182 |
| R5 | 300.056/73; 303.465/116; 304.527/116; 305.529/116; 306.299/182; 309.220/96; 313.239/96; 317.072/95; 321.092/95; 325.171/138; 329.711/182 |
| R6 | 360.047/73; 363.341/116; 364.191/116; 365.405/116; 367.243/182; 369.111/96; 373.160/96; 377.159/95; 381.164/95; 385.177/138; 389.063/182 |
| R7 | 420.025/73; 423.397/116; 424.277/116; 425.347/116; 426.626/182; 429.538/96; 433.168/96; 437.126/95; 441.096/95; 445.085/138; 449.210/182 |
| R8 | 480.046/73; 483.062/116; 484.220/116; 485.680/116; 487.056/182; 489.291/96; 493.081/96; 497.147/95; 501.144/95; 505.061/138; 509.578/182 |

88/88 keys are recorded; latenesse min/median/max is
24.522/176.135/1242.877 ms. Each round of the 35 s has a life cycle check.
`PAUSED/STATUS_BG`.

## 3. Problem 1: ServiceA cycle pattern

### 3.1 caliber

Because of slow reading of smaps at peaks, the derivative analysis does not use the collator's name status, press all
Actual epoch re-share 60 s rotations. glibc excursion definition per round:

- Up to the starting point: reach the last point before excursion 10 %;
- (a) Peak belt entry: first point at excursion 90 %;
- (a) Return point: for the first time since the peak, the point of 90% of the peak band;
- Valley bottom: the first minimum value after the starting point of the return to the end of the round.

These lengths are limited by actual sampling intervals and are similar to discrete samples.

### 3.2 Rounds

Time is the actual second of the starting point of the formal window, and the memory unit is kB.

|Wheel|Points|Start t/value|Peak t/value|Peak Recent Prefix Key|Back to Start t/value|Valley bottom t/value|End of wheel|Up/up/up/down (s)|
|---|---:|---|---|---|---|---|---:|---|
| R1 | 57 | 59.023 / 3464 | 66.241 / 13272 |After `182`, 0.097 s| 71.671 / 3512 | 90.286 / 3476 | 3476 | 4.833 / 5.430 / 18.616 |
| R2 | 54 | 119.547 / 3476 | 124.498 / 10068 |After `116`, 0.385 s| 130.575 / 3844 | 150.238 / 3824 | 3824 | 3.567 / 6.077 / 19.663 |
| R3 | 54 | 179.738 / 3824 | 182.928 / 12612 |After `73`, 2.864 s| 185.774 / 4564 | 191.519 / 3992 | 4048 | 1.682 / 2.846 / 5.744 |
| R4 | 54 | 239.694 / 4048 | 242.827 / 10708 |After `73`, 2.781 s| 246.098 / 6772 | 270.559 / 4032 | 4032 | 3.133 / 3.271 / 24.461 |
| R5 | 58 | 299.648 / 4032 | 302.892 / 8176 |After `73`, 2.836 s| 307.224 / 6248 | 311.390 / 4144 | 4172 | 3.245 / 4.331 / 4.166 |
| R6 | 57 | 359.494 / 4172 | 362.525 / 10392 |After `73`, 2.478 s| 365.253 / 8372 | 384.957 / 4212 | 4212 | 1.695 / 2.729 / 19.703 |
| R7 | 58 | 419.387 / 4212 | 425.166 / 8396 |After `116`, 0.889 s| 430.390 / 4128 | 451.339 / 4064 | 4064 | 5.006 / 5.224 / 20.950 |
| R8 | 56 | 479.824 / 4064 | 483.415 / 10044 |After `116`, 0.353 s| 488.448 / 6820 | 511.087 / 4252 | 4252 | 3.590 / 5.034 / 22.639 |

Medium in eight rounds: up ** 3.406 s**, Peak band** 4.682 s**, down **
** 19.683 s**. Peaks appear in the channel list open/first three moves/first exit sequence:
R 3-R 6 after `73`, R 2/R 7/R 8 after `116` and R 1 after the first `182`.

Sequence by Point
`board_results/product_cyclic_target_probe_20260814/derived/serviceA_timeseries.tsv`.
This saves both non-minal sample, actual elapsed, 3-class PD, fault and system-coated variables.

## 4. Problem 2: glibc belong to another-anon

“Same Decline” fixed using ServiceA glibc peaks and subsequent valley bottoms at two times; ratio only
glibc and the sum of the two types of decline, excluding file-backed. `other own range`
is the minimum value for the wheel 's own maximum value.

|Wheel|glibc Peak Valley (kB)|(kB)|Two categories of decline, glibc/other| other own range (kB) |
|---|---:|---:|---:|---:|
| R1 | 9796 | 2112 | 82.3% / 17.7% | 2420 |
| R2 | 6244 | 5004 | 55.5% / 44.5% | 5004 |
| R3 | 8620 | 5332 | 61.8% / 38.2% | 5440 |
| R4 | 6676 | 4956 | 57.4% / 42.6% | 4956 |
| R5 | 4032 | 3848 | 51.2% / 48.8% | 3900 |
| R6 | 6180 | 6868 | 47.4% / 52.6% | 6868 |
| R7 | 4332 | 7516 | 36.6% / 63.4% | 7916 |
| R8 | 5792 | 2576 | 69.2% / 30.8% | 2576 |

glibc peak to valley median ** 6212 KiB**, range 4032-9796 kB; other-anon
Extreme median for the wheel itself is ** 4980 kB**, range 2420-7916 kB. High density data
Both types of life cycle valley; the last round was formed by peaks in crude particles of each stage
`4032 -> 10888 kB` other-anon "single-high" is not reproduced in the bottom series of this round valley.

ServiceA either-anon at the bottom of each glibc valley
4440/4468/4384/4240/4296/4320/4704/4364 kB . Relative P 0  4300 kB  Not solo.,
R 8 is `+64 kB`.

## 5. Problem 3: Valley bottom trends

|Wheel|Valley bottom|glibc Valley Bottom (kB)|Relative P0 (kB)|Relative P 0|
|---|---:|---:|---:|---:|
| R1 | 90.286 | 3476 | +12 | +0.346% |
| R2 | 150.238 | 3824 | +360 | +10.393% |
| R3 | 191.519 | 3992 | +528 | +15.242% |
| R4 | 270.559 | 4032 | +568 | +16.397% |
| R5 | 311.390 | 4144 | +680 | +19.630% |
| R6 | 384.957 | 4212 | +748 | +21.594% |
| R7 | 451.339 | 4064 | +600 | +17.321% |
| R8 | 511.087 | 4252 | +788 | +22.748% |

The whole of the valley rises, but not strictly monotonous: R 1 approaches P 0, R 2-R 6 successively lifts, R 7 falls, R 8
Raised again to 4252 kB. P 1 120 s static period is 4252 -> 4248 kB; final value relative to P0
For `+784 kB` (+ 22.63 %). According to the label “P 0  ⁇  5 %”, only the R 1 valley bottom falls within the near baseline range.

The peak does appear in the glibc-heap classification and cannot therefore be interpreted as “the peak has never been allocated to the classification stack”.
But read-only smaps cannot measure ptmalloc bin empty bytes: `Private_Dirty` returns only to indicate these pages
A private dirty page that no longer exists at the bottom of the valley as the classification cannot be distinguished separately from bin presence, Madvise, munmap
This report therefore does not write 4-10 MiB peak differentials directly into trim recyclable bytes;
bin Presence requirements  `malloc_info`  or within the process, this product plate boundary is not allowed.

## 6.

|Objective| P0 glibc/other (kB) |R 1 - R 8 glibc peak (kB)|P1 glibc end value|The facts of the same period|
|---|---:|---|---:|---|
| `ServiceH[ServiceK]` | 13252 / 25724 | 13772/14052/13972/14100/14196/14300/14628/14588 | 14120 |Peak overall lifting, R 7-R 8 minus 40 kB; maximum height of current round 1376 kB|
| `ServiceB` | 3940 / 4440 | 3984/3896/3924/3928/3912/3912/3872/3864 | 3904 |The group presses the glibc maximum of only more than P 0 44 kB (1.12 %)|
| `ServiceE` | 8772 / 2120 | 8772/8772/8772/8772/8772/8772/8772/8772 | 8772 |glibc and other-anon remain point-by-point|

## 7 . Quality of collection, failure and limitations

- 660/660 sample, 2640/2640 target line, 88/88 key; field error 0, PID `NA` 0,
  PID Change 0; collator/runner exit code is 0.
- Collator report 555 times deadline overrun. The only sampling time axis is adjacent interval
  Min/median/max is 0.614598/0.756541/6.077082 s; 106 interval > 1.1 s,
  44 > 2 s, 15 > 3 s. There are also 428 < 0.9 s follow-up points.
- The R 1-R 8 has 57/54/54/54/58/57/58/56 points per round after the actual wall-clock heavy segment;
  Short peaks may be in the maximum 6.08 s slot, which does not have a strict 1 s precision over time.
- Nominal sample status will deviate from the wall clock when chasing, and this report and all derivatives are changed to
  `epoch_ns - start_ns` heavy; original nominal field retained for review.
- This round creates only smaps classification time series, no `malloc_info`, so the valley bottom cannot be quantified
  ptmalloc fast/rest/unsorted is present and does not extrapolate trim recovery.

## 8. Resume site and file

`ServiceH[ServiceK]` was `PAUSED/STATUS_BG`, and all four targets were alive.
On the board, `/tmp/product_cyclic_target_probe_20260814` and the three supporting outputs have been deleted.
Final check is `ALL_PRODUCT_CYCLIC_TMP_ABSENT`. SSH Control Master has been closed.

Original file:

- `board_results/product_cyclic_target_probe_20260814/raw/timeseries.tsv`
- `board_results/product_cyclic_target_probe_20260814/raw/key_timeline.tsv`
- `board_results/product_cyclic_target_probe_20260814/raw/collection_meta.txt`
- `board_results/product_cyclic_target_probe_20260814/raw/identity_environment.txt`
- `board_results/product_cyclic_target_probe_20260814/raw/all_process_baseline.tsv`
- `board_results/product_cyclic_target_probe_20260814/raw/vk_preflight.txt`
- `board_results/product_cyclic_target_probe_20260814/raw/round_state.log`
- `board_results/product_cyclic_target_probe_20260814/raw/cleanup_evidence.txt`
- `board_results/product_cyclic_target_probe_20260814/raw/cleanup_post_pull.txt`
- Collator/ Runner stdout, start time parsing logs with local targets in the same directory

Source:

- `derived/serviceA_timeseries.tsv` (point-by-point time series)
- `derived/serviceA_cycle_shape.tsv`
- `derived/serviceA_peak_valley.tsv`
- `derived/serviceA_valley_trend.tsv`
- `derived/serviceA_edge_medians.tsv`
- `derived/target_stage_summary.tsv`
- `derived/pid_segments.tsv`
- `derived/quality.tsv`
- `derived/key_timeline_alias.tsv`

Full file validation:
`board_results/product_cyclic_target_probe_20260814/SHA256SUMS`. Core document:

```text
470ea0c4be1a484ac45205b17a28e64a5fbbcb77efad5417f561d2cf14b800e1  raw/timeseries.tsv
0026c90317747903fdf14bb94754d624b3e1017e4f043f8efef08a9b509b2cbd  derived/serviceA_timeseries.tsv
```

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/product_cyclic_target_probe.md)
