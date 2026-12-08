> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# TensorFlow and Chromium L 6 Action Point Measurement

Date: 2026-08-07
Target board: RPI 4 `.25` (`<TEST_BOARD_IP>`)
Product board `.26`: not connected, not operated
Taking root directory: `board_results/l6_tf_chromium_20260807/`

## 1 . Phase zero: Environmental review

### 1.1 Identity Gate

Compulsory identity checks are carried out:

```text
IDENTITY_OK_RPI4
Linux localhost 6.12.80-arm-rpi4-v7l #1 SMP Tue Jul 28 02:41:25 UTC 2026 armv7l GNU/Linux
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
BUILD_ID=<TEST_IMAGE_B>
TZ_BUILD_PROJECT=Tizen-Unified-Toolchain
```

The kernel contains `rpi4`, `os-release` does not contain `<PRODUCT_IMAGE>`. This round does not use mirror variant names as an exclusion.

### 1.2 glibc identity versus history

```text
glibc-2.40-2.8.armv7l
Source RPM  : glibc-2.40-2.8.src.rpm
GNU C Library (GNU libc) stable release version 2.40.
Compiled by GNU CC version 14.2.0.
```

This round release `2.40-2.8` is different from the `2.40-3.12` used in historical AppUIA/AppUIB measurements; the mirror image of the historical report is `<TEST_IMAGE_A>` and the current round is `<TEST_IMAGE_B>`. The two sets of data are distinct mirrors and cannot be directly classified as mirror A/B.

### 1.3 Assets

TensorFlowLite entry is `/usr/bin/tflite_benchmark_model`, package version `tensorflow2-lite-util-2.18.0-1.armv7l`. Model directory exists and is read-only:

|Documentation|Bytes|
|---|---:|
| `Llama-3.2-1B-Instruct-Q4_0.gguf` | 773025824 |
| `Llama-3.2-1B-Instruct-Q4_K_M.gguf` | 807694368 |
| `inception_resnet_v2.tflite` | 120996332 |
| `inception_v4.tflite` | 170674020 |
| `mobilenet_v1_1.0_224.tflite` | 16901128 |
| `mobilenet_v1_1.0_224_quant.tflite` | 4276352 |
| `nasnet_mobile.tflite` | 21361452 |
| `squeezenet.tflite` | 5006664 |

The platform Chromium appid is `AppK`, packaged as `chromium-efl-1.1.144-1.armv7l`, and the operating log echoes Chromium `144.0.7559.132`. The old appid `AppL` does not exist. The platform package also provides `efl_webview_app`, `mini_browser` and `AppUIC`.

### 1.4 Covariator

|Item|Actual|
|---|---|
| MemTotal | 8,117,408 kB |
|Initial MemAvailable| 6,980,516 kB |
| `vm.overcommit_memory` | 0 |
| swap |`/dev/zram0`, 3,246,960 kB, initial Used = 0|
| zram `mm_stat` | `4096 74 4096 0 4096 0 0 0 0` |
| CPU |4 Nuclear, online `0-3`|
| governor |4 = all `schedutil`|
| THP |`/sys/kernel/mm/transparent_hugepage` does not exist|

### 1.5 LLDB

Mirrors are not self-enabled to `lldb`. The official `lldb-22.1.8-19.1.armv7l.rpm` file and exact version `libLLVM.so.22.1` and `libclang-cpp.so.22.1` are all stored in 256 MiB temporary `/root` tmpfs, no RPM installed and no RPM database modified.

```text
lldb version 22.1.8
```

One-time `sleep 300` minimum door pass:

```text
frame #0: libc.so.6`__GI___clock_nanosleep_time64
(lldb) expr -t 5000000 -- (int)malloc_trim(0)
(int) $0 = 1
Process 6375 detached
LLDB_RC=0
SLEEP_CLEANED
```

`malloc_info`'s persistent variable, `fflush`, `fclose` is separately validated on a single sleep, and is deleted after producing 582 byte XML, `LLDB_RC=0`

## 2 . Phase 1 prescreening

### 2.1 TensorFlow Lite

`ldd /usr/bin/tflite_benchmark_model` lists only `libm`, `libstdc++`, `libgcc_s`, `libc` and loader; running Maps also does not appear tcmalloc, jemalloc, mimalloc or scido, recorded as `ALLOCATOR_SO_NONE`.

The first round uses Quant MobileNet, 1, 10 times warmup, and continued multiple rounds of reasoning:

```text
--graph=/opt/usr/home/model/mobilenet_v1_1.0_224_quant.tflite
--num_threads=1 --num_runs=100000 --min_secs=60 --max_secs=120
--run_delay=0.001 --warmup_runs=10
```

The second round, which was adapted to specifications, used the float MobileNet, 4 threads and more warmup, to create a small and medium distribution cumulative:

```text
--graph=/opt/usr/home/model/mobilenet_v1_1.0_224.tflite
--num_threads=4 --num_runs=100000 --min_secs=45 --max_secs=90
--run_delay=0.001 --warmup_runs=20
```

|Load|Points| glibc-heap PD | other-anon PD | total PD |glibc growth|
|---|---|---:|---:|---:|---:|
| quant, 1 thread |Commencing pause| 0 MiB | 0.027 MiB | 0.098 MiB | - |
| quant, 1 thread |Logic 2/10/25 s| 0.180 MiB | 1.879 MiB | 2.168 MiB | 0.180 MiB |
| float, 4 threads |Commencing pause| 0 MiB | 0.027 MiB | 0.098 MiB | - |
| float, 4 threads |Logic 3/15 s| 0.633 MiB | 22.293 MiB | 23.035 MiB | 0.633 MiB |

** Pre-screened: not passed.** Both rounds of glibc-heap growth are smaller than the freeze door 1 MiB; the second round of growth is mainly in `other-anon`. As a result, TensorFlow is not in phase II and is not injected into the process LLDB, `malloc_info` or `malloc_trim`.

### 2.2 Chromium

App control path based on:

```text
app_launcher -s AppK __APP_SVC_URI__ https://example.com/
... launch failed
aul_test launch ...
... test failed
aul_test open_content https://example.com/
... test successful ret = 0
```

`open_content` returns 0, but the process memory and dlog do not show the target URL being loaded. Platform `mini_browser` still requests `http://www.google.com/` even if the URL is given. The same package `AppUIC` supports `[URL]` parameters, with the following direct entry success:

```text
/usr/apps/AppK/bin/AppUIC file:///tmp/l6_chromium_heavy.html
[INFO:...ewk_view.cc: ewk_view_url_set(151)] ... url: file:///tmp/l6_chromium_heavy.html
```

The main process is `AppUIC`, zygote `efl_webprocess`, renderer `efl_webprocess`. The main process and renderer front desk live 65 s. `/dev/uinput` exists and is `crw------- root root`, which is only detected, unachieved or injected by input.

A valid prescreened portrait of the main process:

|Points|Main process glibc-head PD|Main process(s)| renderer glibc-heap PD | renderer other-anon PD |
|---|---:|---:|---:|---:|
|After startup 1 s| 3.133 MiB | 3.602 MiB |Renderer has not yet appeared.|Renderer has not yet appeared.|
|After URL 8 s| 9.926 MiB | 5.539 MiB | 1.043 MiB | 1.242 MiB |
|After URL 15 s| 9.969 MiB | 5.551 MiB | 1.043 MiB | 1.242 MiB |
|35 s after nominal release| 9.969 MiB | 5.551 MiB | 1.043 MiB | 1.242 MiB |
| 65 s | 9.969 MiB | 5.551 MiB | 1.043 MiB | 1.242 MiB |

** Numerical pre-screening: passed. ** Main process glibc-heap from 1 s to 15 s grew 6.836 MiB, exceeding 1 MiB door, thus entering phase II.

**Phase validation correction: incomplete.** EWK Explicitly accept local URLand create renderer, But the logs only appear.  `LoadProgressChanged ... 0.1` , Not present load-finished or on the page  `L6_HEAVY`  /  `L6_RELEASED`  hash Tag. T 1  To Noise T 2  The memory also remains unchanged.  4 K TBM buffer  `TBM_ERROR_OUT_OF_MEMORY` , Not the kernel. OOM/LMK.So the next section of the data is in the name of a fixed clock. T 0 -T 5 , Could not close temporary folder: %s.

## 3. Phase 2 formal measurements

The Chromium main process is only at this stage. Each round is opened with `AppUIC`; the T 2 independently carries out `thread list`, `bt all` and the selected threadbar. The three rounds selected thread 1 are all stopped at `poll -> libecore -> ecore_main_loop_begin`, the allocator frame hit number is 0 and then call `malloc_info` and `malloc_trim`.

### 3.1 Core Data

PD units are MiB. `A_ceiling` has dropped glibc-heap PD from T 2 to T 4 by contract; because release phase has not been independently validated, the table is also marked as "nominal value".

| rep | T0 glibc/other | T1a glibc/other | T1b glibc/other | T2 glibc/other | T4 glibc/other | T5 glibc/other |Nominal A_ceiling| A/T2 glibc | trim_return | T4->T5 min/maj |LLDB Injecting Convey|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.434 / 0.676 | 9.941 / 5.961 | 9.941 / 5.961 | 9.941 / 5.961 | 9.922 / 5.449 | 9.922 / 5.449 | 0.019531 | 0.196% | 1 | 0 / 0 | 2590 ms |
| 2 | 1.469 / 1.148 | 9.902 / 5.875 | 9.926 / 5.879 | 9.926 / 5.879 | 9.914 / 5.348 | 9.914 / 5.348 | 0.011719 | 0.118% | 1 | 0 / 0 | 2600 ms |
| 3 | 1.906 / 1.523 | 10.113 / 5.270 | 10.152 / 5.273 | 10.152 / 5.273 | 10.109 / 5.246 | 10.109 / 5.246 | 0.042969 | 0.423% | 1 | 0 / 0 | 2550 ms |
|Medium| 1.469 / 1.148 | 9.941 / 5.875 | 9.941 / 5.879 | 9.941 / 5.879 | 9.922 / 5.348 | 9.922 / 5.348 | **0.019531** | **0.196%** | 1 | 0 / 0 | 2590 ms |

Total  Private_Dirty  T 2 ->T 4  The drop is on the other side.  0.507812 ,  0.519531 ,  0.046875 MiB , Medium  0.507812 MiB .This total contains  `other-anon`  and LLDB/ `malloc_info`  The resulting classification changes, no substitute glibc-heap caliber.  `A_ceiling` .

Three rounds of zram `mm_stat` have not increased, swap Used maintains 0. T 4 to T 5 are all minft/ majflt 0/0; as the page light action tag is not validated, this value difference can only be recorded as a nominal T5 observation and cannot be used as an interactive feedback.

### 3.2 Inserts original extract

Three return rounds agreed:

```text
(lldb) thread select 1
frame #0: libc.so.6`__GI___poll
...
frame #9: libecore.so.1`ecore_main_loop_begin
(lldb) expr -t 5000000 -- (int)malloc_trim(0)
(int) $3 = 1
(lldb) detach
```

“LLDB Injecting Package” is calculated by `/proc/uptime`, consisting of attach, logback trace, `malloc_info`, flush/flose, `malloc_trim` and detach, which are not `malloc_trim` functions.

## 4. `malloc_info` Distribution

XML collects it in front of T 2, Trim.

| rep |arena| tcache | fastbin bytes | unsorted bytes | rest bytes | system current bytes | fast/system | unsorted/system | rest/system |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8 |Not visible| 944 | 86666 | 1041107 | 14307328 | 0.00660% | 0.60575% | 7.27674% |
| 2 | 8 |Not visible| 560 | 8954 | 1169391 | 14446592 | 0.00388% | 0.06198% | 8.09458% |
| 3 | 8 |Not visible| 408 | 11292 | 759091 | 14032896 | 0.00291% | 0.08047% | 5.40937% |

`malloc_info` XML does not export tcache residency, so the current round cannot give tcache bytes from XML. `fastbin` takes the last line of the global `<total type="fast">`; `unsorted` asks for a sum of hisap `<unsorted total=...>`; `rest` takes the global `<total type="rest">` and it contains more than unsorted.

## 5.

|Objective|glibc recovery ratio|Mirror|Comparability|
|---|---:|---|---|
| AppUIA | 4.48% | `<TEST_IMAGE_A>`, glibc `2.40-3.12` |Historical integrity static measurement|
| AppUIB | 5.03% | `<TEST_IMAGE_A>`, glibc `2.40-3.12` |Historical integrity static measurement|
| Chromium |0.196 % Median| `<TEST_IMAGE_B>`, glibc `2.40-2.8` |Different mirrors and release phase unverified; fact only, not direct A/B|
| TensorFlow | n/a | `<TEST_IMAGE_B>`, glibc `2.40-2.8` |Not prescreened, not trim|

## 6. Failures and limitations

- TensorFlow did not reach the 1 MiB glibc-heap growth gate in either round, and phase II was contracted to skip.
- The app control URL for `AppK` failed or was not actually navigated; the `AppUIC` direct URL entry for the same platform package was eventually used.
- `mini_browser`'s location URL parameter is ignored and loaded, and therefore its run-off is not used for data.
- The first direct-browser sample tracked `setsid` wrapper PID; the actual process was found to be repeated after the fork layer, and the wrong rotation was kept but not included in the table.
- Chromium EWK accepts URLs and creates renderer, but only goes to load project 0.1; neither reloading, release, nor light activity tags are obtained on the page. Thus the notion of Phase 2 T 2 is not equal to the proven centralized release point.
- The platform log appears 4 K TBM history operation; three rounds of dmesg do not add LMK, kernel OOM, SIGEGV or material signature. The three lines of `dmesg_alerts.txt` are only the initial `oom_control/oom_adj is deprecated` text.
- `glibc-heap` is a copy of `[heap]` plus historical 1 MiB alignment anonymous segment proxy, not allocator ownship.
- `malloc_info` itself is allocated; it is executed outside the counting window and before trim, but may still disturb T 2 - >T 4.
- LLDB attach and expressions create faults/magnification changes; the report is based only on a net decrease in glibc-heap PD `A_ceiling`.
- T 5 does not have verifiable page light activity, so 0/0 value is only observed.

## 7.

`CLEANUP_ALIVE=0` is recorded for all three rounds. The XML and HTML residual count for `/tmp` is 0, and the name and size of the model file is maintained.

First unmount  `/root`  tmpfs Because of one round stdin Test the legacy.  `sh -s`  PID  13222  Still by  `/root`  is cwd And back  `target is busy` .The shell Starts at current round  20:18 , PPID= 1 . Untouched before present ttyS 0  login bash PID  1060 .End of present-day legacy shell after:

```text
ORPHAN_GONE
UMOUNT_RC=0
ROOT_TMPFS_ABSENT
L6TFPROBE_ABSENT
TARGETS
TMP
```

No `AppUIC`, `mini_browser`, `efl_webprocess` or `lldb` process, no `/root/l6tfprobe`, temporary LLDB run library unmounted with tmpfs.

## 8. Original file

The complete list of documents by document is `board_results/l6_tf_chromium_20260807/raw_file_manifest.txt`, for a total of 160.

- `stage0_environment.txt`, `stage0_lldb_setup.txt`, `stage0_lldb_minimal_retry.txt`: Identity, glibc, competitor and LLDB door.
- `tf_tool_identity.txt`, `tf_pre2/`, `tf_pre3/`: TF entrance, dispenser and two rounds of pre-screening.
- `chromium_identity.txt`, `chromium_pre/`: appid, process tree and app control attempt.
- `chromium_ub_pre2/`: A valid Chromium numerical prescreen.
- `chromium_stage2/rep1/` ,  `rep2/` ,  `rep3/` :T 0 -T 5 , Complete LLDB Output, XML, dmesg And clean up the evidence..
- `chromium_stage2/derived.tsv`: point-by-point mechanical extraction value.
- `stage2_final_logs_and_precleanup.txt`: URL, renderer, load protocol and anomaly log.
- `cleanup_action*.txt`, `cleanup_verification*.txt`, `cleanup_holder_identity.txt`: Unmount failed location and eventual restoration of evidence.

This report records only factual and derivative measurements and does not include online or resuscitating decisions.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/l6_tf_chromium_probe.md)
