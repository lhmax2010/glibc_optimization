> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# L 6 GStreamer Real Release Phase Measurement Report

Date: 2026-08-11
Range: RPI 4 test plate `<TEST_BOARD_IP>` only; no TV product board connected or operated. No plate package installed, no permanent configuration modified.
Channel: `<USER_HOME>/tizen-studio/tools/sdb`, serial number `<TEST_BOARD_IP>:26101`, `sdb root on` after execution.

## 1. Identity, environment and materials

### 1.1 Identity Gate

```text
kernel=6.12.80-arm-rpi4-v7l
IDENTITY_KERNEL_PASS
IDENTITY_TV_GUARD_PASS
VERSION="11.0.0 (Tizen11.0/Unified)"
VERSION_ID=11.0.0
BUILD_ID=<TEST_IMAGE_B>
IDENTITY_GATE_PASS
IDENTITY_EXIT=0
```

The valid identity is RPI 4 test board, `<PRODUCT_IMAGE>` protection condition unachieved. The valid identity is `uid=0(root)`.

### 1.2 glibc

|Item|Actual|
|---|---|
| glibc | `glibc-2.40-2.8.armv7l` |
|libc version string| GNU libc 2.40, `Compiled by GNU CC version 14.2.0` |
|MemTotal / Initial MemAvailable| 8,117,404 / 7,509,112 kB |
| overcommit | `vm.overcommit_memory=0` |
| swap |`/dev/zram0`, 3,246,960 kB, initial Used = 0|
| zram `mm_stat` | `4096 74 4096 0 4096 0 0 0 0` |
| CPU |4 Nuclear, online `0-3`|
| governor |4 is certified as `performance`, unchanged for current round|
| THP |`/sys/kernel/mm/transparent_hugepage` does not exist|

This wheel mirror and glibc release is the same as `docs/l6_ffmpeg_swdecode_probe.md`, `docs/l6_tf_chromium_probe.md`; unlike `<TEST_IMAGE_A>` and glibc `2.40-3.12` of AppUIA/ AppUIB.

### 1.3 material

The original `/root/cabi.mp4` is 960 x 640, H. 264 Baseline, 30 fps, about 270.6 s, size 88,765,233 B. Both before and after collection SHA-256 are:

```text
f58743eaba12f47320c4d8ea0ea7f9418b91728335c74df0c352d9730f63dd48
```

Test tablet using libav software encoded path generation:

```text
gst-launch-1.0 -e filesrc location=/root/cabi.mp4 ! qtdemux name=d \
  d.video_0 ! queue ! h264parse ! avdec_h264 ! videoscale ! videoconvert ! \
  video/x-raw,format=I420,width=320,height=240,framerate=30/1 ! \
  identity eos-after=1800 ! avenc_mpeg4 ! mp4mux ! \
  filesink location=/root/l6gstprobe/small_320x240.mp4
```

Pipe Out  0 , Time-consuming  30.419  s.host  `ffprobe`  Review of the results of the MPEG- 4  Part  2  Simple,  320 x 240 , yuv 420 p, About  30  fps,  60.1  s,  1,802  Frame,  1,679,164 B . 320 x 240  YUV 420  Single frame  115,200 B , less than  128 KiB .

### 1.4 LLDB

Mirrors Unattended Runable  `lldb/lldb-server` .Temporary use of certified official for this round armv 7 l LLDB  22.1.8 ,  `libLLVM.so.22.1`  and  `libclang-cpp.so.22.1` , One-time pass  `LD_LIBRARY_PATH`  Run, not installed RPM.

One-time sleep minimum door passes:

```text
(lldb) expr -t 5000000 -- (int)getpid()
(int) $0 = 30487
(lldb) expr -t 5000000 -- (int)malloc_trim(0)
(int) $1 = 1
Process 30487 detached
LLDB_RC=0
SLEEP_ALIVE_AFTER=1
SLEEP_CLEANED
```

## 2. `gst_loop_decode` Delivery and Construction

### 2.1 Delivery

- Source: `bench/gst_loop_decode/gst_loop_decode.c`
- `bench/gst_loop_decode/gst_loop_decode.armv7l`
- Source name SHA-256: `af7e2ca3eaa1da189fed247158a6c3d690a456d8f7c5caa9d29c4dc5cafefb27`
- Binary SHA-256: `f691077b718e73d9f281ffb1f08bf056fb4c4e1971ba571a227b0e9db959160e`
- ELF: 32 -bit ARM EABI 5, dynamic link, interpreter `/lib/ld-linux.so.3`, Build ID `55094dc680596cda84ee65038deff16c47066993`

CLI:

```text
gst_loop_decode <file> <cycles> <play_seconds> <null_seconds>
```

The program created `filesrc/qtdemux/queue/mpeg4videoparse/avdec_mpeg4/fakesink` visiblely, using `pad-added` to reconnect qtdemux video pad every time you return from NULL to PLAYING. Every time `gst_element_set_state` is confirmed by `gst_element_get_state(..., 30 * GST_SECOND)` blocking. For the first time, the PLAYING fixed 5 st 0 window; output `PLAYING_REQUEST/PLAYING_START/NULL_REQUEST/NULL_DONE/NULL_WAIT_START/CYCLE_DONE` time stamped per cycle; lastly, wait for a `null_seconds` window. SIGINT/ SIGTERM will move to NULL and clean up the Pipeline.

### 2.2 Development of Environmental Disposal

The facts on the table:

```text
MISSING:gcc
pkg-config --exists gstreamer-1.0 -> rc 1
/usr/include/gstreamer-1.0/gst/gst.h: missing
installed runtime: gstreamer-1.24.11-38.armv7l
```

It’s not on the board. dnf/tdnf/zypper/yum, So no attempt to use naked. RPM Change software status on board.host From workspace  `gbs.conf`  Configured Official Tizen Unified Warehouse downloads and only unpacks below devel RPM To temporary sysroot:

| host-only RPM | SHA-256 |
|---|---|
| `glib2-devel-2.80.5-0.armv7l.rpm` | `ed1d961371080299b643840806dbc26c5666ba9e56cd3b1d4d542b7d5a814f5f` |
| `gstreamer-devel-1.24.11-41.armv7l.rpm` | `8882e2d4ac8a9c0205c518cd0477dec345adcd281cac3f9c165bff5ceb9e6e8e` |

The head file is GStreamer 1.24.11; devel RPM release 41 is different from the one on the board runtime release 38. The link enters the actual `libgstreamer-1.0.so.0`, `libgobject-2.0.so.0` and `libglib-2.0.so.0`, and ultimately the NEDED of ELF is the three SONAME plus pthread/ libc.

The actual cross-compilation core commands are:

```text
armv7l-tizen-linux-gnueabi-gcc -std=c99 -O2 -g -Wall -Wextra -Werror \
  -I<temp>/usr/include/gstreamer-1.0 \
  -I<temp>/usr/include/glib-2.0 \
  -I<temp>/usr/lib/glib-2.0/include \
  -o bench/gst_loop_decode/gst_loop_decode.armv7l \
  bench/gst_loop_decode/gst_loop_decode.c \
  -L<temp>/usr/lib -Wl,-rpath-link,<temp>/usr/lib \
  -Wl,--allow-shlib-undefined \
  -l:libgstreamer-1.0.so.0 -l:libgobject-2.0.so.0 \
  -l:libglib-2.0.so.0 -pthread
```

The final two cycles of smoke are marked with two successive groups of PLAYING/NULL and exit 0, stderr is empty.

## 3. Phase validity evidence

All valid single-way orders are:

```text
/root/l6gstprobe/gst_loop_decode small_320x240.mp4 2 20 30
```

Per round T 1 b About the first round. PLAYING after  13  s. T 2  Strict first round  `NULL_DONE`  after  5  s.Three rounds.  `NULL_DONE`  It’s all here.  `NULL_REQUEST`  Post-Annual  2 ms  The program continues to survive..

The following classification changes occurred with the freezing and synchronization; positive numbers indicate an increase in T 2 over T 1 b:

| rep | glibc-heap T1b→T2 | other-anon T1b→T2 | file-backed |General PD T 1 b t 2|glibc/ other paragraph T 1 b ⁇ T 2|Freeze the door.|
|---:|---:|---:|---:|---:|---|---|
| 1 | +614,400 B(+0.585938 MiB) | -630,784 B | 0 | -16,384 B | 4/18 → 6/16 |Not passed: glibc PD not decreased|
| 2 | +610,304 B(+0.582031 MiB) | -622,592 B | 0 | -12,288 B | 4/18 → 6/16 |Not passed: glibc PD not decreased|
| 3 | +610,304 B(+0.582031 MiB) | -622,592 B | 0 | -12,288 B | 4/18 → 6/16 |Not passed: glibc PD not decreased|

As defined by the task freeze, the glibc-heap PD of T 1  ⁇ T 2 has not declined in three rounds, and the single-way phase authentication condition has not been established. Therefore, the 8 road of S 4 has not been pre-opened and the multiple-road survey has not been activated.

The same follow-up was that the glibc-heap PD of T 2  ⁇ T 4 had fallen by 1,425,408 B and the trim returned 1; the data were included in the next section, but were not used to rewrite the results of the above-mentioned freeze.

## 4. Single-circuit core data

### 4.1, each image.

PD is MiB. Faault is the cumulative `minflt/majflt`; MemAvailable kB unit.

| rep |Points| glibc-heap | other-anon | file-backed |General PD| faults | MemAvailable |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | T0 | 1.078125 | 0.058594 | 0.496094 | 1.632812 | 1662/0 | 7,480,028 |
| 1 | T1a | 2.191406 | 1.695312 | 0.496094 | 4.382812 | 2625/0 | 7,468,424 |
| 1 | T1b | 2.199219 | 1.597656 | 0.496094 | 4.292969 | 2629/0 | 7,459,428 |
| 1 | T2 | 2.785156 | 0.996094 | 0.496094 | 4.277344 | 2634/0 | 7,472,064 |
| 1 | T4 | 1.425781 | 0.523438 | 0.511719 | 2.460938 | 2634/0 | 7,431,828 |
| 1 | T5 | 1.921875 | 2.015625 | 0.511719 | 4.449219 | 3152/0 | 7,467,600 |
| 2 | T0 | 1.078125 | 0.058594 | 0.496094 | 1.632812 | 1662/0 | 7,464,176 |
| 2 | T1a | 2.191406 | 1.683594 | 0.496094 | 4.371094 | 2622/0 | 7,470,344 |
| 2 | T1b | 2.195312 | 1.582031 | 0.496094 | 4.273438 | 2625/0 | 7,503,328 |
| 2 | T2 | 2.777344 | 0.988281 | 0.496094 | 4.261719 | 2631/0 | 7,464,620 |
| 2 | T4 | 1.417969 | 0.519531 | 0.511719 | 2.449219 | 2631/0 | 7,435,484 |
| 2 | T5 | 1.921875 | 2.015625 | 0.511719 | 4.449219 | 3153/0 | 7,468,580 |
| 3 | T0 | 1.078125 | 0.058594 | 0.496094 | 1.632812 | 1662/0 | 7,472,876 |
| 3 | T1a | 2.191406 | 1.691406 | 0.496094 | 4.378906 | 2624/0 | 7,479,040 |
| 3 | T1b | 2.191406 | 1.589844 | 0.496094 | 4.277344 | 2626/0 | 7,464,352 |
| 3 | T2 | 2.773438 | 0.996094 | 0.496094 | 4.265625 | 2632/0 | 7,481,588 |
| 3 | T4 | 1.414062 | 0.531250 | 0.511719 | 2.457031 | 2632/0 | 7,439,164 |
| 3 | T5 | 1.925781 | 2.011719 | 0.511719 | 4.449219 | 3149/0 | 7,477,180 |

All zram `orig_data_size/compr_data_size` samples were 4,096/4,096 B, swap Used maintained 0.

### 4.2 T 2  ⁇ T 4 and again PLAYING

`A_ceiling` is the contract arithmetic calculator T 2 glibc-heap PD minus T 4 glibc-heap PD. Since Section 3 has not been passed, only the derivative is recorded in the table and is not a substitute for the phase.

| rep |T 1 bT 2 glibc natural decline| `A_ceiling` | A/T2 glibc | trim_return | T4→T5 refault min/maj |T 3 Injected|
|---:|---:|---:|---:|---:|---:|---:|
| 1 | -0.585938 MiB | 1.359375 MiB | 48.8079% | 1 | 518/0 | 1.01 s |
| 2 | -0.582031 MiB | 1.359375 MiB | 48.9451% | 1 | 522/0 | 1.03 s |
| 3 | -0.582031 MiB | 1.359375 MiB | 49.0141% | 1 | 517/0 | 1.03 s |
|Medium| **-0.582031 MiB** | **1.359375 MiB** | **48.9451%** | 1 | **518/0** | **1.03 s** |

“Natural Decline is negative T 2  Higher T 1 b.T 3  Package contains attach, Inn Backtrace,  `malloc_info` , flush/fclose, trim and detach, No, it’s not.  `malloc_trim`  The function is independent and time-consuming.

Three rounds. attach Formerly executed  `thread list + bt all` , All threads are paired.  `malloc/calloc/realloc/free/arena`  All hits.  0 .Selected thread  1  Stopped  `clock_nanosleep → sleep_seconds` , Three-round post-injection process still alive; second round PLAYING marker and T 5  All obtained, then SIGTERM Make the procedure go back. NULL, Output STOPPED And clean up..

## 5 . Multiple ways of running.

|Planned|Execute Status|Reason|Data|
|---|---|---|---|
|8 road, staggered 1 s, all NULLs then one by one|Not implemented|T 1 b ⁇ T 2 glibc-heap PD has not fallen, not satisfied S 4 front door| n/a |

Therefore, 8 Road A_ceiling is not aggregated, nor are zram/MemAvailable data distributed.

## 6. `malloc_info` Distribution

XML collects it before T 2, trim. Fast/rest uses XML's final global `<total>`; unsorted for the sum of hisap `<unsorted total=...>`.

| rep | arena | fast count/bytes | rest count/bytes | unsorted count/bytes | fast/(fast+rest) | unsorted/rest | system current bytes |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 77 / 2,192 | 268 / 2,551,308 | 148 / 2,101,140 | 0.0858% | 82.3554% | 3,764,224 |
| 2 | 8 | 77 / 2,192 | 264 / 2,535,464 | 134 / 1,808,478 | 0.0864% | 71.3273% | 3,747,840 |
| 3 | 8 | 77 / 2,192 | 274 / 2,538,818 | 129 / 1,774,809 | 0.0863% | 69.9069% | 3,751,936 |

`malloc_info` does not export tcache residency, does not speculate from XML on the tcache bytes. `rest` contains more than unsorted, and the two are not mixed.

## 7.

|Target/phase|glibc T 2  ⁇ T 4 recycling ratio| A_ceiling |Mirror / glibc|The caliber facts|
|---|---:|---:|---|---|
|This round after GStreamer NULL|48.9451 % Median| 1.359375 MiB | `<TEST_IMAGE_B>`, `2.40-2.8` |T 1 bQT 2 glibc PD has not declined, has not frozen phase doors|
|Previous GStreamer Pause|0.2833 % Median| 0.007812 MiB |Same image, same glibc|Decoder buffer is still active while SIGSTOP|
| Chromium |0.196 % Median| 0.019531 MiB |Same image, same glibc|Release phase not independently validated|
| TensorFlow Lite | n/a | n/a |Same image, same glibc|Not prescreened 1 MiB glibc growth door|
| AppUIA | 4.48% | 0.219 MiB | `<TEST_IMAGE_A>`, `2.40-3.12` |Different mirrors, historical static measurements.|
| AppUIB | 5.03% | 0.438 MiB | `<TEST_IMAGE_A>`, `2.40-3.12` |Different mirrors, historical static measurements.|

The above is a parallel of the original values and the calibrations collected and does not refer to data from different mirrors or without the phase door as direct A/B.

## 8. Failed, restricted and restored site

- Most devel RPM was first unpacked with more than one layer of relative path, `rpm2cpio` could not find the file and did not produce a valid sysroot; the package was successfully re-resolved after fixing the host path without impact on the plate.
- The first version gives the single quote from `g_shell_quote()` to GStreamer parser, filesrc, which tries to open the path with the single quote, and the real exit code from smoke is 4. It is renamed filesrc and passed after the path is set by `g_object_set(location=...)`.
- parse-launch Delay pad Linked version in second cycle qtdemux  `not-linked` , It’s a one-way trip. rep 1  Quit  91  and complete archiving.  `pad-added`  After the chain, two cycles. smoke and official  3/3  Quit All  0 .
- T 1 b  ⁇ T 2 is also subject to a change in glibc/other sub-section; the report retains the various PDs, paragraphs and total PDs and does not replace a change in one category with a change in total.
- `glibc-heap` is the historical proxy of `[heap]` plus 1 MiB, not allocator ownship.
- Three rounds. dmesg alert The file is identical, only the starter is included.  21  s `oom_control is deprecated`  and uptime  83955  s Old sdbd  `oom_adj`  rows;no new additions in current cycle LMK/OOM/fatal Okay..

The evidence is restored on board:

```text
DELETE_EXIT=0
TEMP_DIR_ABSENT
NO_GST_LOOP
NO_LLDB
===residual===
===packages===
gstreamer-1.24.11-38.armv7l
gstreamer-utils-1.24.11-38.armv7l
```

Temporary transcoders, programs, probes, and LLDB run libraries have been deleted. The original size and SHA-256 remain unchanged. host-only devel sysroot, download RPM and repository metada have also been deleted and the directory does not exist.

## 9. Original list of documents

The complete list contains the path to the original/derived files of 122:

- `board_results/l6_gst_release_phase_20260811/raw_file_manifest.tsv`

Main path:

- `board_results/l6_gst_release_phase_20260811/stage0/`: Identity, environment, glibc, material, devel disposal, construction, LLDB and all smoke originals.
- `board_results/l6_gst_release_phase_20260811/single/rep{1,2,3}/`: Official three rounds T 0 / T 1 a/T 1 b/T 2 / T 4 / T 5, marker, full LLDB output, malloc_info XML, dmesg and clean-up evidence.
- `board_results/l6_gst_release_phase_20260811/single/failed_dynamic_relink_rep1/`: Full original of failed qtdemux heavy chain for the second cycle.
- `board_results/l6_gst_release_phase_20260811/single/phase_values.tsv`, `derived_values.tsv`, `malloc_info_values.tsv`, `median_summary.txt`: original and derived.
- `board_results/l6_gst_release_phase_20260811/scripts/single_rep.sh`: Actual execution runner.
- `board_results/l6_gst_release_phase_20260811/precleanup_evidence.txt`, `cleanup_evidence.txt`, `host_temp_cleanup_evidence.txt`: restoration of evidence on the scene.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/l6_gst_release_phase_probe.md)
