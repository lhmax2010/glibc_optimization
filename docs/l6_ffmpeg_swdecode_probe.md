> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# ffmpeg softening L 6 action surface measurement report

Date: 2026-08-11
Range: RPI 4 test plate `<TEST_BOARD_IP>` only. No TV product board connected or operated. No package installed, no permanent configuration modified.
Channel: `<USER_HOME>/tizen-studio/tools/sdb`, equipment serial number `<TEST_BOARD_IP>:26101`, `sdb root on` after execution.

## 1. Identity, environment and materials

### Original identity code 1.1

```text
kernel=6.12.80-arm-rpi4-v7l
IDENTITY_KERNEL_PASS
IDENTITY_TV_GUARD_PASS
VERSION="11.0.0 (Tizen11.0/Unified)"
VERSION_ID=11.0.0
BUILD_ID=<TEST_IMAGE_B>
IDENTITY_GATE_PASS
EXIT=0
```

The valid identity is RPI 4; `<PRODUCT_IMAGE>` protection condition is not hit. The root identity is `uid=0(root)`.

### 1.2 glibc

|Item|Actual|
|---|---|
| glibc RPM | `glibc-2.40-2.8.armv7l`, Source RPM `glibc-2.40-2.8.src.rpm` |
| libc |`/usr/lib/libc.so.6` and `/lib/libc.so.6`, both 1,429,532 B|
|libc version string| GNU libc 2.40, `Compiled by GNU CC version 14.2.0` |
|MemTotal / Initial MemAvailable| 8,117,404 / 7,514,456 kB |
| overcommit | `vm.overcommit_memory=0` |
| swap |`/dev/zram0`, 3,246,960 kB, initial Used = 0|
| zram `mm_stat` | `4096 74 4096 0 4096 0 0 0 0` |
| CPU |4 Nuclear, online `0-3`|
| governor |4 is certified as `performance`, unchanged for current round|
| THP |`/sys/kernel/mm/transparent_hugepage` does not exist|

This wheel mirror and glibc release is the same as `docs/l6_tf_chromium_probe.md`; it is different from `<TEST_IMAGE_A>`, glibc `2.40-3.12` as measured by AppUIA/ AppUIB.

### 1.3 Decoding Tool and Alternative Path

There are no `ffmpeg`, `ffprobe`, and files search at `/usr` and `/opt` was not found. The original `ffmpeg -hwaccel none ... -f null -` command cannot therefore be executed. The following GSTreamer/ libav components are measured according to the alternative path allowed by the task:

```text
/usr/bin/gst-launch-1.0
GStreamer 1.24.11 avdec_h264
GStreamer 1.24.11 avdec_mpeg4
mpeg4videoparse
videoscale / videoconvert
avenc_mpeg4
mp4mux
```

Decoding line filaments specify `avdec_h264` or `avdec_mpeg4`, no hardware is automatically selected. Processes Maps record `ALLOCATOR_SO_NONE` and no tcmalloc, jemalloc, mimalloc or scido maps have been found.

### 1.4 Video material

Raw material is read only. Since there is no `ffprobe` on the plate, the original file is read in host `ffprobe` when it is drawn to a host; the original file on the plate is not changed.

|Documentation| codec/profile |Resolution|Frame Rate|Length|Frames|Size|
|---|---|---:|---:|---:|---:|---:|
| `/root/cabi.mp4` | H.264 Baseline, yuv420p | 960x640 | 30 fps | 270.600 s(container 270.744671 s) | 8,118 | 88,765,233 B |
|Temporary `small_320x240.mp4`| MPEG-4 Part 2 Simple, yuv420p | 320x240 |About 30 fps| 60.100 s | 1,802 | 1,679,164 B |

There are no x 264 encoder on the board, temporary small video software libav MPEG-4 encoder generation:

```text
gst-launch-1.0 -e filesrc location=/root/cabi.mp4 ! qtdemux name=d \
  d.video_0 ! queue ! h264parse ! avdec_h264 ! videoscale ! videoconvert ! \
  video/x-raw,format=I420,width=320,height=240,framerate=30/1 ! \
  identity eos-after=1800 ! avenc_mpeg4 ! mp4mux ! \
  filesink location=/root/l6ffmpeg_probe/small_320x240.mp4
```

Pipeline exits 0, execution time 30.355 s. Both SHA-256 before and after raw material collection is `f58743eaba12f47320c4d8ea0ea7f9418b91728335c74df0c352d9730f63dd48`.

### 1.5 LLDB Environment

Mirror not brought  `lldb/lldb-server` .Provisional use of previously validated official armv 7 l LLDB  22.1.8  The file and the exact match.  `libLLVM.so.22.1` ,  `libclang-cpp.so.22.1` , One-time pass  `LD_LIBRARY_PATH`  Run, not installed RPM.

One-time sleep minimum door passes:

```text
frame #0: libc.so.6`__GI___clock_nanosleep_time64
(lldb) expr -t 5000000 -- (int)getpid()
(int) $0 = 19952
(lldb) expr -t 5000000 -- (int)malloc_trim(0)
(int) $1 = 1
Process 19952 detached
LLDB_RC=0
SLEEP_ALIVE_AFTER=1
SLEEP_CLEANED
```

## 2 . Phase 1 prescreening

The original film uses `avdec_h264`, and the small piece uses `avdec_mpeg4`, and the sink are `fakesink sync=false`. T 0 is a pause for SIGSTOP immediately after start-up; it is then decoded and sampled consecutively, and the last item is a successful program before process exit. The units are MiB `Private_Dirty`.

|Resolution|Points| glibc-heap | other-anon | file-backed |General PD|
|---|---|---:|---:|---:|---:|
| 960x640 | T0 | 0.667969 | 0.050781 | 0.121094 | 0.839844 |
| 960x640 | T1a | 1.195312 | 17.589844 | 0.500000 | 19.285156 |
| 960x640 | T1b | 1.230469 | 17.488281 | 0.500000 | 19.218750 |
| 960x640 |glibc Maximum `tail_13`| 1.406250 | 17.988281 | 0.500000 | 19.894531 |
| 960x640 |Before it's over, `tail_18`| 1.406250 | 18.054688 | 0.500000 | 19.960938 |
| 320x240 | T0 | 0.656250 | 0.050781 | 0.121094 | 0.828125 |
| 320x240 | T1a | 2.753906 | 0.925781 | 0.500000 | 4.179688 |
| 320x240 | T1b | 2.785156 | 1.019531 | 0.500000 | 4.304688 |
| 320x240 |End / Max. `tail_2`| 2.851562 | 1.019531 | 0.500000 | 4.371094 |

|Configure| T0 glibc PD |Max glibc PD|Growth|Freeze the door `>=1 MiB`|
|---|---:|---:|---:|---|
| 960x640 H.264 | 700,416 B | 1,474,560 B | 774,144 B(0.738281 MiB) |Not adopted|
| 320x240 MPEG-4 | 688,128 B | 2,990,080 B | 2,301,952 B(2.195312 MiB) |It's through.|

Phase 2 therefore only executes 320 x 240. The original film correctly runs 29.47 s, obtains 22 point; the small piece correctly runs 0.87 s, obtains 6 point, and both active pipe lines exit 0.

## 3. Phase II L 6 Measurement

### 3.1 phase

Each round of a `gst-launch-1.0` process is opened, using `fakesink sync=true` as a real-time soft fix. T 1 a/T 1b is about 5 s/ 15 s; SIGSTOP, T 2 is suspended at about 20 s. The structure maintains the process but there is no EOS or independent proof that decoder released DOB at T 2 in concentration; this is the current wheel-space calibration.

Each T 2 is followed by a separate `thread list + bt all`. None of the three rounds has been hit by `malloc/calloc/realloc/free/arena`; the selected thread 1 is:

```text
libc.so.6`__GI___poll
libglib-2.0.so.0`g_main_loop_run
gst-launch-1.0
```

Then call `malloc_info`, `fflush/fclose` and `malloc_trim(0)` at the same selected thread.

### 3.2 phase data

PD units are MiB. Fault is included in the cumulative process `minflt/majflt`; zram is listed in `orig_data_size/compr_data_size` MiB.

| rep |Points| glibc-heap | other-anon | file-backed |General PD| faults | zram orig/compr |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | T0 | 0.664062 | 0.050781 | 0.121094 | 0.835938 | 1205/0 | 0.003906/0.003906 |
| 1 | T1a | 2.843750 | 1.003906 | 0.500000 | 4.347656 | 2959/0 | 0.003906/0.003906 |
| 1 | T1b | 2.757812 | 1.003906 | 0.500000 | 4.261719 | 2963/0 | 0.003906/0.003906 |
| 1 | T2 | 2.761719 | 1.003906 | 0.500000 | 4.265625 | 2964/0 | 0.003906/0.003906 |
| 1 | T4 | 2.753906 | 1.007812 | 0.515625 | 4.277344 | 2969/0 | 0.003906/0.003906 |
| 2 | T0 | 0.652344 | 0.050781 | 0.121094 | 0.824219 | 1201/0 | 0.003906/0.003906 |
| 2 | T1a | 2.843750 | 1.003906 | 0.500000 | 4.347656 | 2959/0 | 0.003906/0.003906 |
| 2 | T1b | 2.753906 | 1.003906 | 0.500000 | 4.257812 | 2963/0 | 0.003906/0.003906 |
| 2 | T2 | 2.757812 | 1.003906 | 0.500000 | 4.261719 | 2964/0 | 0.003906/0.003906 |
| 2 | T4 | 2.750000 | 1.007812 | 0.515625 | 4.273438 | 2969/0 | 0.003906/0.003906 |
| 3 | T0 | 0.640625 | 0.050781 | 0.121094 | 0.812500 | 1197/0 | 0.003906/0.003906 |
| 3 | T1a | 2.843750 | 1.003906 | 0.500000 | 4.347656 | 2959/0 | 0.003906/0.003906 |
| 3 | T1b | 2.746094 | 1.003906 | 0.500000 | 4.250000 | 2962/0 | 0.003906/0.003906 |
| 3 | T2 | 2.750000 | 1.003906 | 0.500000 | 4.253906 | 2963/0 | 0.003906/0.003906 |
| 3 | T4 | 2.742188 | 1.007812 | 0.515625 | 4.265625 | 2967/0 | 0.003906/0.003906 |

### 3.3 `A_ceiling`

`A_ceiling` takes the glibc-heap Private_Dirty of T 2 to T 4 according to the contract. T 3 contains attach, logback, `malloc_info`, flush/flose, trim and detach, not the `malloc_trim` function's own independent time.

| rep | `A_ceiling` | A / T2 glibc |Total PD Decline| trim_return |T 3 Injected|
|---:|---:|---:|---:|---:|---:|
| 1 | 0.007812 MiB(8,192 B) | 0.2829% | -0.011719 MiB | 1 | 1.03 s |
| 2 | 0.007812 MiB(8,192 B) | 0.2833% | -0.011719 MiB | 1 | 1.09 s |
| 3 | 0.007812 MiB(8,192 B) | 0.2841% | -0.011719 MiB | 1 | 1.03 s |
|Medium| **0.007812 MiB(8,192 B)** | **0.2833%** | **-0.011719 MiB** | 1 | **1.03 s** |

Three rounds. glibc-heap Net decrease is  8 KiB .T 4  `other-anon`  Increase  4 KiB ,  `file-backed`  Increase  16 KiB , So, in general, PD - Yeah. T 2  High  12 KiB . Tables keep original symbols, without putting totals PD Replace the change with the glibc-heap Recycled. Three rounds. zram  `mm_stat`  It’s not growing., swap Used Hold on.  0 .

### 3.4 `malloc_info` Distribution

XML collects it before T 2, trim. Fast/rest uses XML's final global `<total>`; unsorted for the sum of hisap `<unsorted total=...>`.

| rep | arena | fast count/bytes | rest count/bytes | unsorted count/bytes | fast/(fast+rest) | unsorted/rest | system current bytes |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 96 / 2,328 | 273 / 520,769 | 8 / 6,328 | 0.4450% | 1.2151% | 3,915,776 |
| 2 | 8 | 229 / 5,536 | 328 / 512,720 | 5 / 1,621 | 1.0682% | 0.3162% | 3,911,680 |
| 3 | 8 | 81 / 1,968 | 266 / 508,434 | 9 / 22,569 | 0.3856% | 4.4389% | 3,903,488 |

`malloc_info` XML does not export tcache residency, and this round does not speculate from XML on tcache bytes. `rest` contains more than unsorted, and the table does not equate the two.

## 4. Ratio to target

|Objective|glibc recovery rate or prescreen distribution|Mirror / glibc|Comparable facts|
|---|---:|---|---|
|Current round 320 x 240 libav|0.2833 % Median| `<TEST_IMAGE_B>`, `2.40-2.8` |T 2 is a real-time decoded pause that is not certified for EOS release|
| Chromium |0.196 % Median| `<TEST_IMAGE_B>`, `2.40-2.8` |Co-image; release phase is not independently validated|
| TensorFlow Lite float |No trim; in reasoning 22.293/23.035 MiB PD is located in the other-anon (96.78 %)| `<TEST_IMAGE_B>`, `2.40-2.8` |mirror image; prescreening 1 MiB glibc growth door|
| AppUIA | 4.48% | `<TEST_IMAGE_A>`, `2.40-3.12` |Different mirrors;historical complete static measurements|
| AppUIB | 5.03% | `<TEST_IMAGE_A>`, `2.40-3.12` |Different mirrors;historical complete static measurements|
|History GStreamer Video|not trim; playing 90.14 % Total PD in other-anon| `<TEST_IMAGE_A>` |different mirrors;EOS post-process exit|

The above is a parallel of original values and calibrations and does not refer to data from different mirrors or phases as direct A/B.

## 5. Failed, restricted and restored site

- There is no ffmpeg/ffprobe on the board, and the current round is a Gstreamer libav fallback, not a ffmpeg CLI process, as specified; the process framework itself is also included in the Glib/GStreamer allocation for the process.
- The first time the video was coded because  `/usr/bin/time`  Missing exit  127 , Encoding line is not activated. After removing the non-existent time packaging, the line is retested and exited  0 . Could not close temporary folder: %s.
- The first runner of the original pre-screening was triggered by a PDETOKEN error at `008` because the POSIX sh function overwhelms the global counter. The gst PID was terminated alone and the directory failed to be fully preserved; only correct the collector variable name to restart the process and effectively run again to exit 0.
- T 2 is the SIGSTOP pause point, not the proven DPB centralized release point; therefore no independent picture of the "decoded segment ended but the process survived" was obtained.
- `glibc-heap` is the historical proxy of `[heap]` plus 1 MiB, not allocator ownship.
- T 3 only obtains complete injection envelopes and does not acquire the independent time-consuming `malloc_trim` function.
- Three rounds. dmesg alert grep Only hit the engine.  21  s `oom_control is deprecated`  and uptime  83955  s Old sdbd  `oom_adj`  records;no new entries around current cycle LMK, OOM or fatal Okay..

Closing evidence:

```text
DELETE_EXIT=0
TEMP_DIR_ABSENT
NO_GST_LAUNCH
NO_LLDB
===lldb_runtime_residual===
```

Temporary video, runner, `reclaim_probe`, LLDB and running library have been deleted. Original `/root/cabi.mp4` still exists, size is unchanged from SHA-256.

## 6. Original list of documents

For a complete list of 202 documents, see:

- `board_results/l6_ffmpeg_swdecode_20260811/raw_file_manifest.tsv`

Main catalogues and derivative tables:

- `board_results/l6_ffmpeg_swdecode_20260811/stage0/`: Identity, environment, glibc, tools, material metadata, transcodes and LLDB smoke original; copy of original material with read-only pullbacks.
- `board_results/l6_ffmpeg_swdecode_20260811/stage1/original_960x640/`: Effective primary film prescreening 22 point.
- `board_results/l6_ffmpeg_swdecode_20260811/stage1/small_320x240/`: A valid small film prescreening 6 point.
- `board_results/l6_ffmpeg_swdecode_20260811/stage1/original_960x640_failed1/`: Runner counter failed in original language.
- `board_results/l6_ffmpeg_swdecode_20260811/stage1/prescreen_values.tsv`, `prescreen_gate_summary.txt`: Pre-screening values and door calculations.
- `board_results/l6_ffmpeg_swdecode_20260811/stage2/small_320x240_rep{1,2,3}/`: T 0 / T 1 a/T 1 b/T 2 / T 4, complete LLDB inn and injection output, malloc_info XML, dmesg and clean-up evidence.
- `board_results/l6_ffmpeg_swdecode_20260811/stage2/phase_values.tsv`, `derived_values.tsv`, `malloc_info_values.tsv`: Phase 2 original values and derivatives.
- `board_results/l6_ffmpeg_swdecode_20260811/scripts/`: Two collections actually sent to execute.
- `board_results/l6_ffmpeg_swdecode_20260811/precleanup_evidence.txt`, `cleanup_evidence.txt`, `original_asset_integrity.txt`: Evidence of completeness of end-of-life and original material.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/l6_ffmpeg_swdecode_probe.md)
