> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# Controlled reproduction and trim timing scanning of periodic distribution images

Original execution state (2026-08-14): ** Scanning on board blocked in RPI 4 SDB channel; realization, host validation and construction of armv 7l completed.**

Follow-up status (2026-08-31) ** SDB channel and new mirror baseline restored; S 2 has been implemented according to freezing parameters, but the product PD Peak Valley portrait has not been reproduced and S 3 is suspended pending a PM ruling. ** See [`board_baseline_llvm_image_20260831.md`](board_baseline_llvm_image_20260831.md) and [`cyclic_s2_board_replication_20260831.md`](cyclic_s2_board_replication_20260831.md) for further details.
Date: 2026-08-14 (Asia/Shanghai)

## 1. Identity portal, environment and tool extension

### 1.1 Board ID Gate

Target address follows the latest `<TEST_BOARD_IP>:26101` for RPI 4. This round is not available
As a result, the triple identification door was not successfully implemented and no documents were delivered or executed on the board.

Original channel records:

```text
$ sdb connect <TEST_BOARD_IP>
connecting to <TEST_BOARD_IP>:26101 ...
failed to connect to <TEST_BOARD_IP>:26101

$ sdb devices
List of devices attached

$ sdb kill-server; sdb start-server; sdb connect <TEST_BOARD_IP>
error: protocol fault: no status
* Server is not running. Start it now on port 26099 *
* Server has started successfully *
connecting to <TEST_BOARD_IP>:26101 ...
failed to connect to <TEST_BOARD_IP>:26101
```

A web-only search shows that `.26` can be created, TCP 26101 can be created, but SSH 22 refuses to connect;
The SDB protocol handshake was not successful. Therefore, this report does not record glibc, MemTotal, governor,
Accompanies variables such as zram to avoid using historical environments as a cost-turning fact.

### 1.2 alloc_bench Extension

_Other Organiser

- `bench/alloc_bench/alloc_bench.c`
- `bench/alloc_bench/selftest.sh`
- `bench/alloc_bench/README.md`

Additional capacity:

|Item|Realization of the facts|
|---|---|
| `--release-duration SEC` |Spread release equally to specified time in cycle mode; `0` maintains instantaneous release|
| `--cycles N` |1-64 cycles;worker survives and retains each other over the cycle|
|Periodic parameters| `--cycle-rise`, `--cycle-peak`, `--cycle-valley` |
|Trim Time| `none`, `peak`, `fall-mid`, `valley`, `valley+N` |
|Size|Add an internal `medium-only`: 1/2/4/8/16 KiB etc.|
| JSON |schema is still `alloc_bench_v1_1`, with a cycle mode of `mode=cyclic`|
|Collections per cycle|Start/peak/ fall-mid/valley/trim stacking PD, release payload, trim return values/time-consuming, next cycle|
| M7 |Peak/ fall-mid/valley/posttrim Phase 4|
|Progressive evidence|JSON Output Release 25/50/75/100 %4 Time Checkpoints|

The non-cyclical call still left the v 1.1 a phase machine, the former JSON field and the one-time `idle-release` behaviour remained unchanged.

### 1.3 host and cross-build quality doors

```text
PASS build host
PASS A1 determinism
PASS A2 ASan+UBSan seven built-in profiles
PASS A3 RSS lower-bound sanity
PASS A4 JSON parse
PASS A5 armv7l ELF 32-bit ARM dynamic
PASS A6 burst-free-small fastbin residual
PASS A7a mixed idle-release retained free bytes
PASS A7b mixed idle-release idle-trim OS reclaim
PASS A8 new-profile determinism
PASS A9 v1 profile old-field compatibility
PASS A10 release orders and applicability instrumentation
A11_RELEASE_PROGRESS_NS=[100163219, 200128659, 300941627, 400954183]
PASS A11 cyclic progressive-release timing
SUMMARY PASS=13 FAIL=0
```

The extra cycle ASan+UBSan sprints are zero reports. Armv 7l product:

```text
ELF 32-bit LSB executable, ARM, EABI5, dynamically linked
interpreter /lib/ld-linux.so.3
NEEDED libpthread.so.0, libc.so.6
SHA-256 314201e1d570fa03740ca0bf9823a73c9fa2403621279646f2174ffeb401c680
```

## 2. S 2 image reproduction

### 2.1 Host calibration (non-board results)

Using `mixed`, 4, 512 objects/thread, rease 50 %, high order,
#Rise 3.4 s, peak 4.7 s, fall 19.7 s ran 1 without trim cycles:

|Indicators|Product board `ServiceA` portrait|host calibration|Status|
|---|---:|---:|---|
|Peak Valley/Release Scale|glibc head PD medium 6212 KiB| payload 6,390,240 B(6.094 MiB) |Close in number, different calibres.|
|Upwards| 3.406 s | 3.400188 s |Close.|
|Peak Belt| 4.682 s |4.7 s configuration value|Close.|
|Falling along| 19.683 s | 19.701299 s |Close.|
|Valley bottom trends|3464 - > 4252 kB (8 Round)|Multi-cycle observations not made on active panels|Unverified|

Most of the existing 1 MiB arena inspired pthread map to `other-anon`,
The round `glibc-heap PD` is start/peak/valley = 120/24/32 kB and cannot be used as a product portrait
Recreate the evidence. Full touch calibration, peak `other-anon PD` is 12,612 kB, complete live
payload . Formal judgement must be used armv 7 l Same caliber sample on board..

M 7 can be found in host calibration: cap - > valley rest increment 6,398,826 B, unsorted
Incremental 6,366,153 B; it only proves that controlled releases took place and did not replace PD drawings on board.

### 2.2 Re-emergence on board

2026-08-31 has been collected following the following freezing parameters after the pass of the identification door:

```text
--threads 4 --seed 20260814 --live-set 512 --idle-release 50
--release-order high --touch-full --cycles 8 --cycle-rise 3.4
--cycle-peak 4.7 --release-duration 19.7 --cycle-valley 20
--trim-at none --warmup 0
```

`mixed` runs with `medium-only` once, without changing the parameters based on the first round results.
Implementation rhythm and M7 bin release established, but neither internal nor external glibc-heap PD decreased; two tranches
peak-valley Medium  `-8 kB` , It’s not re-emerging.  `6212 KiB`  Medium number. Therefore, S 2
The general determination is not valid and the full result is [`cyclic_s2_board_replication_20260831.md`](cyclic_s2_board_replication_20260831.md).

## 3. S 3 timing scan

On the plate.  6  Grill x  3  Repeated not implemented. S 2  Core image contract not passed, S 3  Time out. PM
The decision is to accept the narrow term "synthetic bin presence" or to amend the S2 proxy. The original public parameters are the same as S2, but `--cycles 2` each time,
After recording the first trim in the second cycle, refault; st. `peak`, `fall-mid`,
`valley`, `valley+5`, `valley+20`, `none`.

|Timing| rep | A_ceiling |A / Peak Valley Difference|Trim time| next-cycle minflt/majflt | M7 rest/unsorted |
|---|---:|---:|---:|---:|---:|---:|
| peak | 1-3 |Not collected|Not collected|Not collected|Not collected|Not collected|
| fall-mid | 1-3 |Not collected|Not collected|Not collected|Not collected|Not collected|
| valley | 1-3 |Not collected|Not collected|Not collected|Not collected|Not collected|
| valley+5 | 1-3 |Not collected|Not collected|Not collected|Not collected|Not collected|
| valley+20 | 1-3 |Not collected|Not collected|Not collected|Not collected|Not collected|
| none | 1-3 |Not collected|Not collected|Not collected|Not collected|Not collected|

## 4. S 4

Since S 3 does not have input on board, the following derivatives cannot be calculated for this round:

- Recycle ratio vs trim timing curve;
- Best-time recovery ratio multiplied by product board `6212 KiB` (`6.07 MiB`) peak valley differential;
- Distinction between progressive release and existing instantaneous release curve.

A reference value for instantaneous release is `mixed / 50% / high = 53.55%`,
`medium-only / 50% / high = 50.60%`. 2026-08-31's new mirror is in BUILD_ID,
kelnel build, glibc RPM release, MemTotal and zram have all changed their capacity, so these values
Keep only history sanityrange, not as a contrast to the new mirror or through a threshold; S 4 must be first
New mirrors are running two reference cells. The historical values are not being added to the pending incremental release scans.

## 5. 2026-08-14 Initial failure, restriction and restoration of site

1. Blockpoint occurs before the plate identification door: SDB TCP port is accessible but protocol connection failed; SSH is closed.
2. No binary, script or data pushed to `.25` or `.26`, no load, no touch system application,
   service or permanent configuration.
3. host's range isna map layout is different from armv 7 l Tizen, host 3 categories only for exposure
   Caliber limit, not as a curve.
4. `malloc_info()` itself will be distributed for a short time; all calls will be at the phase boundary, workingker in waiting mode.
5. Periodic mode divides release into two and a half to sample in fall-mid; midpoint XML/ `/proc` collection time
   It will result in a complete drop of a few more packages than the configuration, and JSON will record the actual check points.

Resume site: No temporary documents or processes were produced on board, and therefore there were no leftovers on board.

## 6. Original file

2026-08-14 was only able to validate the provisional results (at `/tmp/cyclic-host-cal.*` and
`/tmp/cyclic-touch-cal.*`, which is not evidence on board.
Created as `board_results/cyclic_profile_replication_20260814/`; as of 2026-08-31,
This initial directory is not created. S 2 is only left locally
`board_results/cyclic_profile_replication_s2_20260831/`, publicly available and compact evidence
[`data/raw/cyclic_profile_replication_s2_20260831/`](../data/raw/cyclic_profile_replication_s2_20260831/).

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/cyclic_profile_replication.md)
