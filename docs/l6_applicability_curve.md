> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# Quantification of L 6 conditions (controlled scanning)

Status: ** Freezing matrix completed, 36/36 active **

Record date: 2026-08-13; plate end time is KST (`+0900`).

The original evidence root: `board_results/l6_applicability_curve_20260813/`. This report records only facts and derivatives and does not make an online decision.

## 1. Identity portals and co-variables

The triple identity door passes:

```text
IDENTITY_OK
Linux localhost 6.12.80-arm-rpi4-v7l ... armv7l GNU/Linux
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
BUILD_ID=<TEST_IMAGE_B>
glibc-2.40-2.8.armv7l
```

|Accompaniment Variables|Actual|
|---|---|
|MemTotal / Initial MemAvailable| 3,976,480 / 3,398,912 kB |
| CPU |`0-3` online, four cores, all `performance`|
| zram/swap |`/dev/zram0` 1,590,588 kB, Initial Used = 0|
| overcommit / THP |`vm.overcommit_memory=0`;THP path does not exist|
|Graphical Environment|Display-manager PID 2600, active/runing, `NRestarts=3050`; `/run/wayland-0` exists|
|UI Health anchor| AppUIB PID 21210. AppUIA PID 23862 |

The matrix starts/ ends with a Memavilable 3,372,708/ 3,387,184 kB; 36 before running at a minimum value of 3,361,252 kB.

## 2. Tools, smoke and freeze matrix

`alloc_bench.armv7l` SHA-256 is `b33d727b1550924d623522f3eeb4c2d188ab3548edd5d593086b434663cb98f6`;
Extension host validation is still selffix `PASS=12 FAIL=0`. Extensions include `--release-order`, 4 Phases malloc_info,
Trim front and rear glibc-heap PD, trim time with post-trim value; schema remains `alloc_bench_v1_1`.

The smoke command uses `mixed`, 4, duration 5 s, idle 5 s, rease 50 %, high, trim. Results:

```text
EXIT=0; schema=alloc_bench_v1_1; idle_trim_ret=1
glibc_heap_pd_kb_pretrim/posttrim/postrefault=108168/58260/59312
released_bytes=44496896; trim_elapsed_ms=11.159797
throughput_ops_per_s=2033431.917; p99_ns=1235
```

The uniform parameters of the freeze remain unchanged:

```text
--threads 4 --seed 20260813 --warmup 5 --duration 20 --idle 15
--idle-trim --post-trim-ops-per-thread 4096
```

Matrix as  12  Grill x  3  wheel;no down live-set, No running, no order.  5  s.

## 3. 36 operational summary table

`pre/post PD`, `A`, MemAvailable, Payload are KiB; rest/unsorted delta is byte.
Recovery rate = `A/pretrim glibc PD`; restitution rate = `A/ payload`. The rate of restitution can exceed 100 % because PD decline also includes
chunk/page alignment, allocator metadata and non-payload dirty pages within this classification range are not equivalent to the application of payload.

|Grills| rep | MemAvail pre | payload | pre/post PD | A |Recovery rate %|Return rate %| rest delta | unsorted delta | ops/s | p99 ns | trim ms | min/maj faults |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pct25 | 1 | 3372560 | 25153.5 | 107404/73376 | 34028 | 31.68 | 135.28 | 25786049 | 28949271 | 2021210 | 1220 | 9.171 | 792/0 |
| pct25 | 2 | 3397868 | 23206.6 | 110528/79612 | 30916 | 27.97 | 133.22 | 23792258 | 26374043 | 2022677 | 1222 | 7.975 | 756/0 |
| pct25 | 3 | 3379516 | 24856.3 | 111600/78380 | 33220 | 29.77 | 133.65 | 25481763 | 27720073 | 2017909 | 1234 | 8.062 | 660/0 |
| baseline | 1 | 3405536 | 51866.2 | 112312/52164 | 60148 | 53.55 | 115.97 | 53173551 | 59349061 | 2022722 | 1227 | 13.449 | 1579/0 |
| baseline | 2 | 3375632 | 51721.7 | 112112/53592 | 58520 | 52.20 | 113.14 | 53023909 | 57011824 | 2026878 | 1227 | 12.827 | 1530/0 |
| baseline | 3 | 3402184 | 50472.3 | 111680/49944 | 61736 | 55.28 | 122.32 | 51745799 | 57923633 | 2014052 | 1235 | 13.621 | 1669/0 |
| pct75 | 1 | 3384468 | 76508.6 | 111628/27080 | 84548 | 75.74 | 110.51 | 78440433 | 88565330 | 2026738 | 1227 | 18.349 | 2893/0 |
| pct75 | 2 | 3408556 | 75559.8 | 111100/26996 | 84104 | 75.70 | 111.31 | 77468683 | 86885012 | 1993988 | 1239 | 17.854 | 2872/0 |
| pct75 | 3 | 3381448 | 74586.4 | 112352/25980 | 86372 | 76.88 | 115.80 | 76471156 | 86123519 | 2013499 | 1239 | 18.409 | 2973/0 |
| pct90 | 1 | 3402580 | 91422.2 | 109908/12688 | 97220 | 88.46 | 106.34 | 93730437 | 101898968 | 2017853 | 1228 | 20.267 | 3893/0 |
| pct90 | 2 | 3379476 | 89191.2 | 111916/12904 | 99012 | 88.47 | 111.01 | 91445224 | 102083761 | 2028392 | 1222 | 20.701 | 3871/0 |
| pct90 | 3 | 3408104 | 89518.0 | 111208/12008 | 99200 | 89.20 | 110.82 | 91782268 | 103423979 | 2024278 | 1232 | 26.339 | 3827/0 |
| size_small | 1 | 3401588 | 870.0 | 1888/1364 | 524 | 27.75 | 60.23 | 984195 | 969791 | 2845630 | 688 | 0.821 | 61/0 |
| size_small | 2 | 3409224 | 858.6 | 1892/1364 | 528 | 27.91 | 61.49 | 977201 | 960545 | 2844917 | 676 | 0.852 | 58/0 |
| size_small | 3 | 3403332 | 867.3 | 1888/1360 | 528 | 27.97 | 60.88 | 975589 | 947508 | 2841764 | 684 | 0.778 | 54/0 |
| size_medium | 1 | 3413480 | 49396.0 | 108416/53292 | 55124 | 50.84 | 111.60 | 50647069 | 53920069 | 1756503 | 1116 | 12.241 | 3095/0 |
| size_medium | 2 | 3403236 | 50151.0 | 107240/53416 | 53824 | 50.19 | 107.32 | 51420497 | 56202502 | 1718731 | 1173 | 11.996 | 3075/0 |
| size_medium | 3 | 3393000 | 49996.0 | 107700/53200 | 54500 | 50.60 | 109.01 | 51261551 | 54303531 | 1744789 | 1138 | 12.106 | 3004/0 |
| live1024 | 1 | 3406136 | 12107.5 | 31036/13708 | 17328 | 55.83 | 143.12 | 12409154 | 15325130 | 2609085 | 778 | 4.561 | 918/0 |
| live1024 | 2 | 3413100 | 11445.6 | 31456/15004 | 16452 | 52.30 | 143.74 | 11732588 | 15145515 | 2614028 | 768 | 4.076 | 934/0 |
| live1024 | 3 | 3391072 | 11629.0 | 30508/14724 | 15784 | 51.74 | 135.73 | 11918246 | 14353874 | 2618949 | 769 | 4.394 | 867/0 |
| live16384 | 1 | 3399112 | 152817.0 | 377116/224196 | 152920 | 40.55 | 100.07 | 156747139 | 164589896 | 1680296 | 1977 | 34.847 | 1650/0 |
| live16384 | 2 | 3392260 | 154101.8 | 378864/223992 | 154872 | 40.88 | 100.50 | 158060033 | 165205744 | 1684230 | 1975 | 36.201 | 1612/0 |
| live16384 | 3 | 3394476 | 153624.2 | 376784/222380 | 154404 | 40.98 | 100.51 | 157571181 | 165394288 | 1651514 | 2024 | 36.290 | 1703/0 |
| order_interleave | 1 | 3398992 | 50478.8 | 111276/66124 | 45152 | 40.58 | 89.45 | 51760737 | 61979317 | 2026971 | 1228 | 20.452 | 315/0 |
| order_interleave | 2 | 3381968 | 50078.9 | 111332/64592 | 46740 | 41.98 | 93.33 | 51349905 | 63376596 | 2029012 | 1218 | 19.921 | 418/0 |
| order_interleave | 3 | 3389824 | 50075.8 | 110956/65968 | 44988 | 40.55 | 89.84 | 51346332 | 61530228 | 2022802 | 1233 | 19.919 | 348/0 |
| x_medium90_large | 1 | 3369884 | 362551.0 | 421048/47012 | 374036 | 88.83 | 103.17 | 371726298 | 386059368 | 1474957 | 1724 | 78.479 | 9420/0 |
| x_medium90_large | 2 | 3383468 | 366340.0 | 417584/45052 | 372532 | 89.21 | 101.69 | 375606492 | 387537409 | 1477027 | 1704 | 82.857 | 9467/0 |
| x_medium90_large | 3 | 3387176 | 365135.0 | 419812/45908 | 373904 | 89.06 | 102.40 | 374372685 | 387108522 | 1481516 | 1681 | 80.297 | 9502/0 |
| x_small90_large_interleave | 1 | 3393456 | 5794.6 | 5472/1612 | 3860 | 70.54 | 66.61 | 5991398 | 6077810 | 2572625 | 832 | 5.520 | 113/0 |
| x_small90_large_interleave | 2 | 3390368 | 5756.9 | 5368/1740 | 3628 | 67.59 | 63.02 | 5693695 | 5980342 | 2573095 | 848 | 6.083 | 115/0 |
| x_small90_large_interleave | 3 | 3404396 | 5818.2 | 6512/2264 | 4248 | 65.23 | 73.01 | 6038741 | 6045357 | 2566431 | 853 | 5.067 | 118/0 |
| x_mixed75_large_interleave | 1 | 3385024 | 326591.2 | 376252/95188 | 281064 | 74.70 | 86.06 | 333210250 | 356990863 | 1690286 | 1944 | 74.385 | 431/0 |
| x_mixed75_large_interleave | 2 | 3393524 | 324707.3 | 377576/94888 | 282688 | 74.87 | 87.06 | 332748836 | 360507770 | 1667988 | 2004 | 77.618 | 435/0 |
| x_mixed75_large_interleave | 3 | 3361252 | 328037.2 | 378532/94748 | 283784 | 74.97 | 86.51 | 335428934 | 360488017 | 1686198 | 1942 | 82.049 | 428/0 |

## 4. Median value per cell and M7

`payload/theory` releases KiB in practice/theory; `/A` in theory paysload divided by actual PD recovery.

|Grills| profile | release/live/order | payload/theory | pre->post PD | A |Recovery/return %|Theory/A| rest/unsorted delta B | ops/s | p99 | trim ms | min/maj |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pct25 | mixed | 25% / 4096 / high | 24856.3 / 25123.8 | 110528 -> 78380 | 33220 | 29.77 / 133.65 | 0.756 | 25481763 / 27720073 | 2021210 | 1222 | 8.062 | 756 / 0 |
| baseline | mixed | 50% / 4096 / high | 51721.7 / 50247.7 | 112112 -> 52164 | 60148 | 53.55 / 115.97 | 0.835 | 53023909 / 57923633 | 2022722 | 1227 | 13.449 | 1579 / 0 |
| pct75 | mixed | 75% / 4096 / high | 75559.8 / 75371.5 | 111628 -> 26996 | 84548 | 75.74 / 111.31 | 0.891 | 77468683 / 86885012 | 2013499 | 1239 | 18.349 | 2893 / 0 |
| pct90 | mixed | 90% / 4096 / high | 89518.0 / 90445.8 | 111208 -> 12688 | 99012 | 88.47 / 110.82 | 0.913 | 91782268 / 102083761 | 2024278 | 1228 | 20.701 | 3871 / 0 |
| size_small | small-churn | 50% / 4096 / high | 867.3 / 793.6 | 1888 -> 1364 | 528 | 27.91 / 60.88 | 1.503 | 977201 / 960545 | 2844917 | 684 | 0.821 | 58 / 0 |
| size_medium | external:/root/l6_curve/medium_1k_16k.hist | 50% / 4096 / high | 49996.0 / 50790.4 | 107700 -> 53292 | 54500 | 50.60 / 109.01 | 0.932 | 51261551 / 54303531 | 1744789 | 1138 | 12.106 | 3075 / 0 |
| live1024 | mixed | 50% / 1024 / high | 11629.0 / 12561.9 | 31036 -> 14724 | 16452 | 52.30 / 143.12 | 0.764 | 11918246 / 15145515 | 2614028 | 769 | 4.394 | 918 / 0 |
| live16384 | mixed | 50% / 16384 / high | 153624.2 / 200990.7 | 377116 -> 223992 | 154404 | 40.88 / 100.50 | 1.302 | 157571181 / 165205744 | 1680296 | 1977 | 36.201 | 1650 / 0 |
| order_interleave | mixed | 50% / 4096 / interleave | 50078.9 / 50247.7 | 111276 -> 65968 | 45152 | 40.58 / 89.84 | 1.113 | 51349905 / 61979317 | 2026971 | 1228 | 19.921 | 348 / 0 |
| x_medium90_large | external:/root/l6_curve/medium_1k_16k.hist | 90% / 16384 / high | 365135.0 / 365690.9 | 419812 -> 45908 | 373904 | 89.06 / 102.40 | 0.978 | 374372685 / 387108522 | 1477027 | 1704 | 80.297 | 9467 / 0 |
| x_small90_large_interleave | small-churn | 90% / 16384 / interleave | 5794.6 / 5713.9 | 5472 -> 1740 | 3860 | 67.59 / 66.61 | 1.480 | 5991398 / 6045357 | 2572625 | 848 | 5.520 | 115 / 0 |
| x_mixed75_large_interleave | mixed | 75% / 16384 / interleave | 326591.2 / 301486.1 | 377576 -> 94888 | 282688 | 74.87 / 86.51 | 1.066 | 333210250 / 360488017 | 1686198 | 1944 | 77.618 | 431 / 0 |

The median number of malloc_info for phase four is as follows, in units `fast/rest/unsorted` byte; arena is `measure/release/posttrim/idle`:

|Grills| measure F/R/U | release F/R/U | posttrim F/R/U | idle F/R/U | arenas |
|---|---:|---:|---:|---:|---:|
| pct25 | 0/12173591/42831 | 216/37655354/27754952 | 0/37667453/27755179 | 0/23975754/67611 | 5/5/5/5 |
| baseline | 0/12059651/69985 | 152/65233202/58050698 | 0/65245237/58050698 | 0/33937156/75670 | 5/5/5/5 |
| pct75 | 0/12696229/6171 | 120/91136662/86955713 | 0/91148699/86955829 | 0/43345254/70293 | 5/5/5/5 |
| pct90 | 0/14456749/57413 | 48/106239017/102117603 | 0/106250906/102117811 | 0/48898965/71365 | 5/5/5/5 |
| size_small | 31928/349524/3830 | 94488/1325693/964375 | 0/1430526/1078198 | 3336/836013/32908 | 5/5/5/5 |
| size_medium | 0/8943673/26660 | 0/59894347/54337360 | 0/59906364/54337360 | 0/27392103/43027 | 5/5/5/5 |
| live1024 | 0/7699235/26669 | 168/19617481/15172184 | 0/19629535/15173271 | 0/8646010/96303 | 5/5/5/5 |
| live16384 | 0/33641116/34843 | 112/191212297/165240587 | 0/191224347/165240695 | 0/156638692/45083 | 5/5/5/5 |
| order_interleave | 0/12618400/49269 | 432/64379137/62028586 | 0/64276782/62029988 | 0/33348171/67611 | 5/5/5/5 |
| x_medium90_large | 0/15681638/27684 | 0/389404649/387140254 | 0/389416538/387140254 | 0/306615515/2079781 | 5/5/5/5 |
| x_small90_large_interleave | 62264/543435/7262 | 601024/6534833/6052619 | 0/7140054/6375310 | 256/5728579/29812 | 5/5/5/5 |
| x_mixed75_large_interleave | 0/27897939/45135 | 72/363326873/360533152 | 0/363338762/360533152 | 0/289661294/1058 | 5/5/5/5 |

The 12/12 grid is positive for rest and unsorted, and the `trim_ret=1` for 12/12; the median is 5 for each grid in four stages.

## 5. Four curves

The following are the medians of n = 3. Except for the tablehead variable, the rest is fixed in baseline.

### 5.1 release ratio

| release | A KiB |Recovery rate %|Return rate %| trim ms | min/maj |
|---:|---:|---:|---:|---:|---:|
| 25% | 33220 | 29.77 | 133.65 | 8.062 | 756 / 0 |
| 50% | 60148 | 53.55 | 115.97 | 13.449 | 1579 / 0 |
| 75% | 84548 | 75.74 | 111.31 | 18.349 | 2893 / 0 |
| 90% | 99012 | 88.47 | 110.82 | 20.701 | 3871 / 0 |

### 5.2 Dimension Distribution

|Dimensions| A KiB |Recovery rate %|Return rate %| trim ms | min/maj |
|---|---:|---:|---:|---:|---:|
| small 16-256 B | 528 | 27.91 | 60.88 | 0.821 | 58 / 0 |
| mixed 16 B-64 KiB | 60148 | 53.55 | 115.97 | 13.449 | 1579 / 0 |
| medium 1-16 KiB | 54500 | 50.60 | 109.01 | 12.106 | 3075 / 0 |

### 5.3 live-set

|Object/Link| A KiB |Recovery rate %|Return rate %| trim ms | min/maj |
|---:|---:|---:|---:|---:|---:|
| 1024 | 16452 | 52.30 | 143.12 | 4.394 | 918 / 0 |
| 4096 | 60148 | 53.55 | 115.97 | 13.449 | 1579 / 0 |
| 16384 | 154404 | 40.88 | 100.50 | 36.201 | 1650 / 0 |

### 5.4 Release Order

| order | A KiB |Recovery rate %|Return rate %| trim ms | min/maj |
|---|---:|---:|---:|---:|---:|
| high | 60148 | 53.55 | 115.97 | 13.449 | 1579 / 0 |
| interleave | 45152 | 40.58 | 89.84 | 19.921 | 348 / 0 |

## 6. Tested statement and real target location

This table is a table of 12 sites and is not plugged into undetected combinations and is not extrapolated to any application.

|Distribute Images|Stack/ Live Size|Rate/order of release|Recovery rates measured between regions|Repossession rate ranges|
|---|---|---|---:|---:|
| small 16-256 B |4096/ thread| 50% high | 27.91% | 60.88% |
| small 16-256 B |16384/ thread| 90% interleave | 67.59% | 66.61% |
| mixed |4096/ thread| 25-90% high | 29.77-88.47% | 110.82-133.65% |
| mixed |1024-16384/ thread| 50% high | 40.88-52.30% | 100.50-143.12% |
| mixed |4096/ thread| 50% high/interleave | 40.58-53.55% | 89.84-115.97% |
| mixed |16384/ thread| 75% interleave | 74.87% | 86.51% |
| medium 1-16 KiB |4096/ thread| 50% high | 50.60% | 109.01% |
| medium 1-16 KiB |16384/ thread| 90% high | 89.06% | 102.40% |

Media decode release phase history is measured as 48.52-49.37 % (8 Road Total 10.902 MiB). The most recent single factor in this curve is
medium-only /  4096  /  50 % / high 50.60 %, Difference  1.23-2.08  Percentage. baseline mixed is  53.55 %.
This is a numerical location and does not prove that the media decoded has the same size distribution. AppUIB/ AppUIA has not confirmed M 7 in three rounds of historical action.
Corresponds to the "no confirmed batch release" on this scanning axis, not 25%; therefore, this curve does not give them nominal recovery rates.

## 7. Failed, restricted and restored site

1. 36/36 exit code is 0, stderr is empty; no failure, back-up, downscale or argument deviation.
2. dmesg before and after the matrix is a line-by-line 654 with an incremental 0; no LMK/ OOM/fatal events.
3. fault is post-trim fixed 4096 ops/ thread cumulative process increment; all majflt=0. It is not a single request delay.
4. Profile is a synthetic distribution image, with curves covering only frozen 12 points; cross-barrel is not sufficient to fit the full multivariant model.
5. Final clean-up confirms that `/root/l6_curve` and the related `/tmp` files do not exist and do not contain alloc_bench residues; display-manager PID 2600,
   `NRestarts=3050`, AppUIB/ AppUIA PID 21210/23862 is running.

## 8. Historical blocking record (retain)

When implemented earlier on the same day, `.26` was designated as not available for ICMPs, SSH, sdb; the online `.25` is measured as Raspberry Pi 5 / aarch 64, which is a non-existent version of the Internet.
Since the architecture door was not used as an alternative target, 0/36 was completed at that time, only the matrix was frozen and host selftest was retained. The plate reverted to armv 7 l RPI 4
This report re-executes the identification door, smoke and all 36 rounds; no Aarch 64 or host data have been reused. Historical channel evidence is still kept at `stage0/`.

## 9. Original list of documents

- Identity and Concordant Variable: `board_results/l6_applicability_curve_20260813/stage1/shared_environment.txt`
- Freeze input: `matrix.tsv`, `medium_1k_16k.hist`
- smoke: `smoke/` and pull back copy `runs/smoke/`
- 36 Round Original JSON/XML/command/RAM/dmesg: `runs/matrix/<cell>/rep<N>/`
- Summary: `summary/runs.tsv`, `summary/cells_median.tsv`
- Internal evidence before and after matrix: `runs/matrix/dmesg_before.txt`, `dmesg_after.txt`, `dmesg_delta.txt`
- Final clean-up: `final/l6_combined_cleanup_evidence.txt`, `final/l6_final_verify_exact.txt`
- History block and host validation: `stage0/`, `host_validation/`

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/l6_applicability_curve.md)
