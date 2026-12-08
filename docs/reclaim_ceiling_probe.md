> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# Reclaim Ceeling Probe

Date: 2026-08-06 (collected at all UTC)
Nature of measurement: Real process recovery ceiling measurements; no changes in product configuration, no system services restarted.

## 1. Self-check and load

|Board|Channels|Forced identification.|Identified.|Result|
|---|---|---|---|---|
| RPI4 `.25` | sdb root |kernel contains `rpi4`, `os-release` contains `unified-dev`| `6.12.80-arm-rpi4-v7l`; Tizen 11 unified-dev; build `<TEST_IMAGE_A>` | PASS |
| TV `.26` |SSH root, no PTY|The kernel strict is equal to `6.12.60`, < PRODUCT_IMAGE > , rejecting `rpi4` / `unified-dev`| `6.12.60`; Tizen 10/TV; build `<PRODUCT_BUILD_ID>` | PASS |

The scripts on each plate are collected before the initial collection. RPI 4. `meta.txt` of each valid rotation starts with `IDENTITY_OK=RPI4_UNIFIED_DEV`; the original TV is `product_board/pull/identity.out`.

RPI 4 has a fixed load script of `board_results/reclaim_ceiling_probe_20260806/scripts/test_board_prepare_load.sh`. The order of each wheel is as follows, three rounds are repeated, and 60 s is set:

1. Front desk starts Chromium/EFL Browner, waiting for 3 s.
2. Front desk starts EFL account settings, waiting for 3 s.
3. Returns Appuib, waits for 3 s.
4. Request to restore the Browner, wait for 2 s, return to Appuib, wait for 2 s.

The real applications involved in the load include `.NET` AppuiA, AppuiB, Chromium/EFL Browners and EFL settings. There are no `input-keyevent`, `keyevent`, `xdotool` or `perf`, so it is not possible to carry out the rolling automatically, nor to obtain UI delays from input to initial frame; T 4's “response time” is only time-consuming for `app_launcher` to return.

The `/tmp` for RPI 4 is `noexec` and the former `/root` is read-only. The execution period temporarily mounts 64 MiB mpfs at the existing `/root` mount point; the `ROOT_READONLY_RESTORED` has been unmounted at the end, and the probe remains 0.

## 2. Tools and calibrations

Delivery:

- `bench/reclaim_probe/reclaim_probe.c`: `profile <pid>` and `pageout <pid> <class>`.
- `bench/reclaim_probe/Makefile`: host with armv 7 l construction.
- `bench/reclaim_probe/trim_via_gdb.sh`: gdb trim trigger with RPI 4 identity door.

host and armv 7 l _Other Organiser  `-std=c99 -O2 -Wall -Wextra -Werror`  Compiled.armv 7 l The product is dynamic link ARM EABI 5  ELF, Interpretor  `/lib/ld-linux.so.3` .RPI 4  root Pre-screen one-time  `sleep`  Process implementation  `process_madvise(MADV_PAGEOUT)`  Success. Return. errno  0 . Six effective rotations. T 2 /T 3  And all of it. errno  0 , All selected fields successfully called.

The classification follows the historical `parse_smaps.pl`: `glibc-heap` is `[heap]`, plus the initial address 1 MiB alignment, the length of which does not exceed 1 MiB, `rw-p` and the anonymity of no pathname; `other-anon` is the remaining anonymously written section; the rest is `file-backed`. The values are from `/proc/<pid>/smaps` `Private_Dirty` and `Rss`.

`B_glibc=T1-T2` Total Private_Dirty, `B_other=T2-T3` Total Private_Dirty. `successful_bytes` of `process_madvise` is the kernel ' s accepted virtual address length, not as actual displacement; it is actually moved out to sample Private_Dirty as a drop.

## 3. RPI 4 Core Contrast

Since `gdb` does not exist on the board, all T 1 rounds are clearly recorded as `SKIPPED: gdb unavailable; malloc_trim was not called`. Thus `A_ceiling` is **N/A (undetermined)** and cannot be recorded as a trim gain for natural changes from T0 to T1.

The following table shows the median of three rounds per target. The median is MiB; the ratio is taken with the same round T 0 total Private_Dirty as the denominator.

|Objective|Process/achievement|T 0 Total Private_Dirty| A_ceiling | B_glibc |B_glibc %| B_other |B_other ratio|T 1 T 3 zram increment (orig/mem/swap-used)| T4 refault(min/maj) |T 3  ⁇ T 4 zram for Agent|T 4 command time-consuming|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AppUIA | PID 1004, `dotnet-hydra-loader` | 2.930 | N/A | 0.375 | 12.80% | 0.074 | 2.56% | 1.129 / 0.211 / 1.000 | 99 / 230 | 1.000 MiB | 34.186 ms |
| AppUIB | PID 915, native EFL runner | 6.379 | N/A | 0.168 | 2.63% | 0.855 | 13.41% | 1.641 / 0.523 / 1.500 | 123 / 129 | 0.500 MiB | 32.436 ms |

`zram orig`  yes  `/sys/block/zram0/mm_stat`  `orig_data_size` ,  `zram mem`  yes  `mem_used_total` ,  `swap-used`  From  `/proc/swaps` .T 3 →T 4  . To replace the proxy to take  `orig_data_size`  Declines; these are system-level simultaneous counters, not target process exclusive counters.

### Original Quest

|Objective| rep | T0 PD MiB | B_glibc MiB | B_other MiB |zram orig incremental MiB| refault min/maj |zram to Agent MiB| T4 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AppUIA | 1 | 10.125 | 2.781 | 4.844 | 6.789 | 248 / 260 | 1.000 | 33.200 |
| AppUIA | 2 | 2.930 | 0.375 | 0.059 | 1.129 | 99 / 230 | 1.000 | 37.160 |
| AppUIA | 3 | 2.902 | 0.332 | 0.074 | 1.043 | 86 / 222 | 0.750 | 34.186 |
| AppUIB | 1 | 29.688 | 7.863 | 16.441 | 21.219 | 123 / 129 | 0.750 | 31.551 |
| AppUIB | 2 | 6.148 | -0.063 | 0.645 | 1.145 | 106 / 103 | 0.250 | 32.436 |
| AppUIB | 3 | 6.379 | 0.168 | 0.855 | 1.641 | 130 / 133 | 0.500 | 33.505 |

The `B_glibc=-0.063 MiB` of AppUIB rep 2 is the measured net change of the total Private_Dirty in T 1  ⁇ T 2 window for 10 seconds, the original value is retained and not amputated to 0.

### Each target is a fact.

- AppUIA: glibc trim route missing due to gdb; the median for `B_glibc+B_other` is 0.434 MiB Private_Dirty, of which `B_other` median is 0.074 MiB; T 0 total Private_Dirty median is 2.930 MiB.
- AppUIB:glibc trim Routes due gdb Missing undetected; medium page route moved out  1.023 MiB   Private_Dirty , of which  `other-anon`   0.855 MiB . T 0  Total  Private_Dirty  Medium is  6.379 MiB .

PAGEOUT moves the pages to zram, which does not release the total memory of the system that these pages occupy. The table above also shows changes in raw zram data volume, compressed physical occupancy, and swap-used to distinguish between the RSS/ Private_Dirty decline and the net memory change of the system.

## 4 . TV `.26`

Top-5 is sorted from `smaps_rollup` during collection. `glibc-heap` Private_Dirty is the malloc_trim theory that touches the upper edge of the zone and is not equivalent to the bytes that have been released and that are trim.

|Objective| PID |General PD MiB| glibc-heap PD MiB |Total PD| other-anon PD MiB |Total PD|
|---|---:|---:|---:|---:|---:|---:|
| `AppProcB` | 2556 | 33.090 | 15.066 | 45.53% | 11.668 | 35.26% |
| `AppProcD` | 562 | 37.102 | 10.816 | 29.15% | 21.570 | 58.14% |
| `ServiceE` | 572 | 19.023 | 7.730 | 40.64% | 3.840 | 20.18% |
| `AppProcA` | 3772 | 13.102 | 4.898 | 37.39% | 4.785 | 36.52% |
| `ServiceD` | 1048 | 7.746 | 2.121 | 27.38% | 2.594 | 33.48% |

Shell Equivalent Image was successful and has no stderr. The external armv 7 l probe was sent to `/root` and executed only `profile 2556`: exit code 0, binary output is consistent with shell output by field. TV did not perform pageout, did not gdb inject, did not restart or terminate the process; `gdb=MISSING`. Cleanup returned `TV_TEMP_CLEAN`.

## 5. Failed items and method limits

- **A route undetermined**: RPI 4 and TV do not have gdb. No gdb mandate skips and no other injections are used.
- **Less effective target than planned**:Four goals tried, only AppUIA and AppUIB Completed  3/3 .Chromium Twice.  60  s The life cycle of the application terminated during the static period, all of which T 0  Before driver rc  21 ,  `TARGET_PID_NOT_FOUND`  Quit, not executed pageout.
- **Settings are scrapped **: both have been completed to T 3, but T 4 failed with `app_launcher` rc 255 and `aul_test resume` rc 250, both of which are 32 and therefore do not enter the core table.
- ** History of consecutive cycles**: Appuia or Appuib has not been restarted. The same three-wheel load of applications is re-executed in each round, but the low presence after the 1 PAGEOENT continues to the next round; this is directly visible in the original T 0 values of AppUIA and AppUIB. The median number of three rounds is still taken under the contract and the median number of the 1 is not replaced.
- **Interactive coverage limited**: application switching, restoration and return completed; input injection tool is missing on board, not rolling. T 4 only measures application management command confirmation to be time-consuming, not UI front frame.
- **Category is a close signature**: 1 MiB alignment anonymous segment is a historical compatibility caliber, does not prove that each hit leg is owned by glibc arena, and does not distinguish between the GC, JIT, and Rivival subcategories within `other-anon`.
- **zram and fault are not process exclusive**: zram counter is system-wide; `minflt/majflt` comes from target `/proc/<pid>/stat`, but may also have target backstage activity in the response window.
- **Security check**: PID for six active rotations T 0 – T 4 is unchanged and the process is alive; the LMK/OOM/fatal/segfault baseline and review per step is 0. First time from default cwd unmount `/root` returns busy and succeeds after the `/` retest; this failure is preserved and the original text is restored.

## 6. Original file

- Tool source code and product: `bench/reclaim_probe/`
- Fixed load and collected script: `board_results/reclaim_ceiling_probe_20260806/scripts/`
- RPI 4 valid rotation: `board_results/reclaim_ceiling_probe_20260806/test_board/runs/systemui/rep{1,2,3}/`, `test_board/runs/AppUIB/rep{1,2,3}/`
- RPI 4 failed: `test_board/runs/browser/`, `test_board/runs/settings/`
- RPI 4 Source Table: `test_board/derived_metrics.tsv`
- RPI 4 Restored evidence: `test_board/final/pre_cleanup.txt`, `cleanup.txt`, `cleanup_retry.txt`
- Original image of TV shell: `product_board/pull/top5.tsv`, `product_board/pull/top5_profiles.jsonl`
- TV binary enforceability: `product_board/binary_profile.out`, `product_board/binary_profile.rc`
- TV Clean-up Evidence: `product_board/cleanup.stdout`, `product_board/cleanup.rc`
- List of full documents: `board_results/reclaim_ceiling_probe_20260806/raw_files_manifest.txt`

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/reclaim_ceiling_probe.md)
