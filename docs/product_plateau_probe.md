> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# Product board glibc stack platform period collection

Host Date: 2026-08-14 (Asia/Shanghai)
Boardside official window: 2026-08-14 00:21:22.757829328 - 00:33:52.026020816 (`-0700`)
Channel: SSH root, no PTY; shell collects group injections via stdin without transmitting scripts or binary.

## 1 . Identity, environment and preview

The identification door passes through:

```text
IDENTITY_OK
kernel=6.12.60
arch=armv7l
PRETTY_NAME="<PRODUCT_IMAGE>"
BUILD_ID=<PRODUCT_BUILD_ID>
/usr/bin/vk_send
glibc-2.40-1.12.armv7l
MemTotal:        1599416 kB
MemAvailable:     858476 kB
/dev/zram0 partition 1039320 95004 -2
overcommit=1
```

`MemAvailable` is 743992-818312 kB, and Zram is used as
92516-96868 kB.

### vk_send preview

`vk_send` returns the code to 1 when it takes effect on this mirror. Validity is confirmed by AUL life cycle:

```text
CURRENT  00:18:16  PAUSED / STATUS_BG
SEND73   VK_RC=1
00:18:19 RESUMED / STATUS_FOCUS
SEND182  VK_RC=1
00:18:25 RESUMED / STATUS_BG
```

`73` takes the channel list to the front desk and `182` returns it backstage.

## 2. List of targets

The whole process image was downgraded by glibc-heap Private Dirty at Top-10:

|Rank|Objective| PID | exe | glibc heap (kB) | other anon (kB) | file-backed (kB) |
|---:|---|---:|---|---:|---:|---:|
| 1 | `AppProcD` | 543 | `/usr/bin/ServiceI` | 29556 | 38600 | 6380 |
| 2 | `AppProcC` | 2671 | `/usr/bin/ServiceH` | 15396 | 16576 | 4560 |
| 3 | `AppProcB` | 945 | `/usr/bin/ServiceH` | 10560 | 13152 | 5636 |
| 4 | `ServiceA` | 3953 | `/opt/usr/apps/AppI/bin/ServiceA` | 9644 | 7992 | 2680 |
| 5 | `ServiceD` | 953 | `/opt/usr/apps/AppF/bin/ServiceD` | 9468 | 6688 | 3364 |
| 6 | `ServiceE` | 545 | `/usr/bin/wrt` | 8772 | 2120 | 7800 |
| 7 | `ServiceL` | 579 | `/usr/apps/AppY/bin/ServiceL` | 6592 | 2464 | 1636 |
| 8 | `ServiceH[ServiceK]` | 3740 | `/usr/bin/ServiceH` | 4048 | 3884 | 3040 |
| 9 | `ServiceB` | 692 | `/opt/usr/apps/AppG/bin/ServiceB` | 4036 | 4380 | 2168 |
| 10 | `ServiceC` | 676 | `/usr/bin/ServiceC` | 3924 | 8528 | 1540 |

`AppProcA` does not run at S 1: `pgrep -x AppProcA` returns 1 and is therefore not possible
Enter "Current Top-10". Six application targets are parsing PID by appid, four service by one
Comm parsing to avoid confusing different `ServiceH` slots.

Formal P0 end value instead of the earlier filter image as the platform baseline. Especially `ServiceA`
From the one side,  9644 kB  Natural change P 0  2932 kB .

## 3.

The various stages of the table are total 750 seconds, so the official collection of 375 2 second target points is carried out by the freeze sheet.
The actual total duration of 749.267 seconds.

|Item|Value|
|---|---:|
|Target| 10 |
|Time| 375 |
|Data Rows| 3750 |
|Field error line| 0 |
|PID Unread Lines| 0 |
|P 0 / P 1 / P 2 Number of points per target| 45 / 60 / 90 |
|R 1-R 6 Number of points per target round| 30 |
| deadline overrun | 154 |
|Sampling interval Min / median / max| 1.234534 / 1.998138 / 7.576596 s |
|Interval > 2.1 s/ > 3 s| 33 / 25 |

All 375 target points exist, but the large process `smaps` reading causes parts to be partially later than 2 seconds deadline;
Scripts use absolute deadline to catch, original time stamp to keep the actual interval.

The anonymous `rw-p` section, with a `[heap]` and 1 MiB alignment, not exceeding the length of 1 MiB, is used to describe the situation in the country.
Cumulative `Private_Dirty`; the remaining anonymous paragraphs are in `other-anon` and the rest in
`file-backed`.

## 4. Keyline Timeline

Each round uses the same target infoset and the same 11 key sequence. The following is the actual time of each plate.
keys;lists are the relative time of the target. All `vk_exit=1`.

- **R1**:00:22:52.795 `73` (35.359 ms). 00:22:56.775 `116` (989.704). 00:22:57.208 `116` (400.253). 00:22:57.991 `116` (125.859). 00:22:59.949 `182` (1134.931). 00:23:01.976 `96` (188.430). 00:23:06.076 `96` (169.799). 00:23:09.991 `95` (221.544). 00:23:14.000 `95` (237.014). 00:23:17.804 `138` (45.996). 00:23:22.090 `182` (317.639).
- **R2**:00:23:52.777 `73` (18.692 ms). 00:23:56.157 `116` (374.082). 00:23:57.312 `116` (552.831). 00:23:57.796 `116` (24.876). 00:23:59.162 `182` (258.784). 00:24:02.226 `96` (443.114). 00:24:06.825 `96` (608.872). 00:24:10.159 `95` (325.302). 00:24:13.905 `95` (125.627). 00:24:17.828 `138` (31.495). 00:24:21.899 `182` (130.212).
- **R3**:00:24:52.806 `73` (44.114 ms). 00:24:56.259 `116` (290.581). 00:24:56.805 `116` (24.049). 00:24:58.126 `116` (197.967). 00:25:00.508 `182` (1551.458). 00:25:02.984 `96` (1152.131). 00:25:05.938 `96` (143.308). 00:25:10.483 `95` (419.125). 00:25:13.942 `95` (173.963). 00:25:17.825 `138` (25.425). 00:25:22.079 `182` (322.225).
- **R4**:00:25:52.775 `73` (18.532 ms). 00:25:57.019 `116` (1234.953). 00:25:57.312 `116` (553.424). 00:25:58.774 `116` (958.376). 00:26:00.003 `182` (1214.061). 00:26:02.170 `96` (372.024). 00:26:05.892 `96` (114.107). 00:26:10.011 `95` (219.705). 00:26:13.829 `95` (48.550). 00:26:17.840 `138` (52.338). 00:26:22.643 `182` (886.698).
- **R5**:00:26:52.783 `73` (21.473 ms). 00:26:56.193 `116` (386.775). 00:26:56.974 `116` (206.923). 00:26:58.344 `116` (573.666). 00:26:59.918 `182` (1101.465). 00:27:02.580 `96` (665.456). 00:27:06.154 `96` (352.282). 00:27:10.061 `95` (272.738). 00:27:13.954 `95` (177.441). 00:27:17.807 `138` (48.374). 00:27:21.879 `182` (109.098).
- **R6**:00:29:52.784 `73` (26.414 ms). 00:29:56.077 `116` (275.615). 00:29:57.921 `116` (578.282). 00:29:59.912 `116` (2131.862). 00:30:00.618 `182` (1825.590). 00:30:02.870 `96` (792.142). 00:30:06.191 `96` (405.939). 00:30:09.891 `95` (83.790). 00:30:13.807 `95` (48.277). 00:30:17.834 `138` (36.484). 00:30:22.197 `182` (420.893).

The whole body is 18.532/ 265.761/ 2131.862 ms.
First round per round  35  Seconds AUL All checks.  `PAUSED/STATUS_BG` .

## 5. Phased glibc stack

Cell is `//`, in kB.

| target | P0 | R1 | R2 | R3 | R4 | R5 | P1 | R6 | P2 |
|---|---|---|---|---|---|---|---|---|---|
| `AppProcD` | 30008/30036/30036 | 30024/30280/29444 | 29452/29452/29328 | 29312/29324/29288 | 29276/29704/29704 | 29636/29784/29768 | 29768/29768/29768 | 29768/29832/29764 | 29764/29796/29784 |
| `AppProcC` | 15348/15348/15348 | 15348/15348/15348 | 15348/15348/15348 | 15348/15348/15008 | 14996/15008/15008 | 15008/15008/15008 | 15008/15008/15008 | 15008/15012/15008 | 15008/15008/15008 |
| `AppProcB` | 10540/10540/10540 | 10540/10544/10540 | 10540/10540/10540 | 10540/10540/10180 | 10192/10200/10200 | 10200/10200/10200 | 10200/10200/10200 | 10200/10200/10200 | 10200/10208/10200 |
| `ServiceA` | 2932/2932/2932 | 3720/3720/2936 | 3128/3128/2928 | 3708/11760/3024 | 4608/11484/3044 | 4024/7480/3280 | 3280/3280/3280 | 3648/9276/3272 | 3272/3272/3272 |
| `ServiceD` | 9512/9512/9512 | 9512/9536/9536 | 9536/9560/9560 | 9568/9584/9584 | 9584/9604/9604 | 9604/9624/9624 | 9624/9624/9624 | 9624/9648/9648 | 9648/9648/9648 |
| `ServiceE` | 8772/8772/8772 | 8772/8772/8772 | 8772/8772/8772 | 8772/8772/8772 | 8772/8772/8772 | 8772/8772/8772 | 8772/8772/8772 | 8772/8772/8772 | 8772/8772/8772 |
| `ServiceL` | 6436/6436/6436 | 6436/6460/6440 | 6436/6452/6436 | 6436/6444/6436 | 6436/6448/6436 | 6436/6468/6444 | 6444/6444/6400 | 6400/6428/6408 | 6408/6408/6392 |
| `ServiceH[ServiceK]` | 11544/11544/11240 | 11964/12776/12448 | 12980/13020/12228 | 12776/13180/12864 | 13368/13376/12768 | 12980/13380/13084 | 13084/13084/13080 | 13600/13600/13160 | 13160/13160/13104 |
| `ServiceB` | 3548/3548/3508 | 4352/4680/4576 | 4488/4928/4868 | 4732/4732/3932 | 4276/4276/4012 | 4316/4824/4260 | 4260/4260/4080 | 4108/4172/3944 | 3944/3944/3888 |
| `ServiceC` | 3932/3932/3932 | 3936/3944/3944 | 3956/3956/3948 | 3948/3952/3952 | 3952/3960/3960 | 3960/4012/3968 | 3968/3968/3968 | 3972/3976/3976 | 3976/3976/3976 |

## 6. Peaks and Platform Periods in subcycles

The P 0 baseline uses the last point of effectiveness of P0. The response threshold and the platform threshold are 5 % of the baseline.
The first platform-to-be indicates that the first pair of adjacent-wheel peaks have a difference of less than the threshold after a significant increase.
The platform takes the platform height to the maximum wheel peak from R 6 to the P 0 baseline.

|Objective|P 0 baseline|5 % threshold|R 1 / R 2 / R 3 / R 4 / R 5 / R 6 Peak (kB)|Unargued rise|First time platform pairs|Platform height|Classification|
|---|---:|---:|---|---|---|---:|---|
| `AppProcD` | 30036 | 1501.8 | 30280/29452/29324/29704/29784/29832 |Yes| - | - |No Response Type|
| `AppProcC` | 15348 | 767.4 | 15348/15348/15348/15008/15008/15012 |Yes| - | - |No Response Type|
| `AppProcB` | 10540 | 527.0 | 10544/10540/10540/10200/10200/10200 |Yes| - | - |No Response Type|
| `ServiceA` | 2932 | 146.6 | 3720/3128/11760/11484/7480/9276 |Yes| - | - |Not classified: non-single fluctuations|
| `ServiceD` | 9512 | 475.6 | 9536/9560/9584/9604/9624/9648 |Yes.| - | - |No response type; total increase 136 kB not reached|
| `ServiceE` | 8772 | 438.6 | 8772/8772/8772/8772/8772/8772 |Yes.| - | - |No Response Type|
| `ServiceL` | 6436 | 321.8 | 6460/6452/6444/6448/6468/6428 |Yes| - | - |No Response Type|
| `ServiceH[ServiceK]` | 11240 | 562.0 | 12776/13020/13180/13376/13380/13600 |Yes.| R1-R2 | 2360 kB |Platform Type|
| `ServiceB` | 3508 | 175.4 | 4680/4928/4732/4276/4824/4172 |Yes| - | - |Not classified: non-single fluctuations|
| `ServiceC` | 3932 | 196.6 | 3944/3956/3952/3960/4012/3976 |Yes| - | - |No Response Type|

There is no objective to meet the "notable response, one-way rise and no platform" requirement at the same time.
“Accumulation”. `ServiceA` and `ServiceB` responded significantly but did not satisfy the contract
Any full definition of platform, cumulative or non-responsive is retained as not categorized.

## 7. other-anon contrast

The table shows the end value of P0 and the peak of the R 1-R 6 phase, in kB.

|Objective| P0 | R1 | R2 | R3 | R4 | R5 | R6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `AppProcD` | 38528 | 39248 | 40192 | 40324 | 40340 | 39500 | 38928 |
| `AppProcC` | 16576 | 16576 | 16576 | 16576 | 16164 | 16164 | 16164 |
| `AppProcB` | 13152 | 13156 | 13156 | 12812 | 12480 | 12488 | 12488 |
| `ServiceA` | 4032 | 4160 | 4264 | 7820 | 8460 | 10328 | 10888 |
| `ServiceD` | 6720 | 6732 | 6744 | 6736 | 6728 | 6748 | 6748 |
| `ServiceE` | 2120 | 2120 | 2120 | 2120 | 2120 | 2120 | 2120 |
| `ServiceL` | 2196 | 2196 | 2200 | 2208 | 2204 | 2200 | 2204 |
| `ServiceH[ServiceK]` | 25216 | 25608 | 25808 | 25784 | 25644 | 26160 | 25628 |
| `ServiceB` | 4628 | 4608 | 4476 | 4440 | 4332 | 4448 | 4488 |
| `ServiceC` | 8604 | 8588 | 8588 | 8612 | 8580 | 8624 | 8624 |

This table is used only to distinguish between glibc arena agents or other anonymous writing ranges for the same period.
Institutional attribution.

## 8. PID records, failures and limitations

- 10 targets are maintained from sample 0 to 374; no PID changes, no `NA`.
- `AppProcA` is not running at S 1, and the given target is missing.
- `vk_send 73/182` front- and back-stage changes from AUL; `116/96/95/138` non-key-by-key image
  or dlog evidence, which only confirms that the order has been called sequentially. No key has been removed because it has been proved invalid.
- The six-round target is identical, but `vk_send` is used to block commands, actual
  Maximum 2131.862 ms; rhythm is not exactly the same as milliseconds.
- The sample is 154 times deadline overrun, with the largest adjacent interval 7.576596 s; all target points are in, and the target points are in, the target points are in, and they're in,
  Short peaks may, however, fall between relatively thin areas.
- The non-uniform fluctuations of `ServiceA`, `ServiceB` cannot be imposed by three contractual types.
- Platform height is an upper bound estimate of glibc arena Private Dirty proxy, no.
  `malloc_info` is empty byte and does not call `malloc_trim` on the board.

## 9. Original file

- `board_results/product_plateau_probe_20260814/raw/timeseries.tsv`
  (SHA-256 `85ed4bb2c24adfec8be170d555f6fb3580066a098ef17154bcaf0aa2e1d800d9`)
- `board_results/product_plateau_probe_20260814/raw/key_timeline.tsv`
- `board_results/product_plateau_probe_20260814/raw/round_state.log`
- `board_results/product_plateau_probe_20260814/raw/all_process_baseline.tsv`
- `board_results/product_plateau_probe_20260814/raw/vk_preflight.txt`
- `board_results/product_plateau_probe_20260814/raw/vk_preflight_lifecycle.txt`
- `board_results/product_plateau_probe_20260814/raw/identity_environment.txt`
- `board_results/product_plateau_probe_20260814/raw/collection_meta.txt`
- `board_results/product_plateau_probe_20260814/raw/cleanup_evidence.txt`
- `board_results/product_plateau_probe_20260814/derived/stage_summary.tsv`
- `board_results/product_plateau_probe_20260814/derived/round_peaks.tsv`
- `board_results/product_plateau_probe_20260814/derived/plateau_analysis.tsv`
- `board_results/product_plateau_probe_20260814/derived/pid_changes.tsv`
- `board_results/product_plateau_probe_20260814/derived/key_lateness_by_round.tsv`

## 10.

The official R 6 and the end-of-cycle channel list are `PAUSED/STATUS_BG`. No additional exit keys are required.

```text
IDENTITY_POST
6.12.60
armv7l
PRETTY_NAME="<PRODUCT_IMAGE>"
BUILD_ID=<PRODUCT_BUILD_ID>
UI_STATE_BEFORE
state: PAUSED
status: 4(STATUS_BG)
TMP_AFTER
TMP_ABSENT
CLEANUP_DONE
```

The board `/tmp/product_plateau_probe_20260814` has been deleted and SSH Control Master has been closed.
No package installed, no binary pushed, no debugger injected, no service restarted, no configuration modified.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/product_plateau_probe.md)
