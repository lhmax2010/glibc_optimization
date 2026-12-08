> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# L 6 Release phase verification and re-diagnosing of existing targets

Collection date: 2026-08-12 (on board JST)
Board: RPI 4 test panel for current `<TEST_BOARD_IP>`
Channel: `sdb`, start with `root on`
Data Root Directory: `board_results/l6_release_phase_scale_20260812/`

The report records only the derived amounts of factual findings and contract definitions and does not make an online decision.

## 1. Identity, environment and materials

### 1.1 Identity Gate

Door of identity passed. Original:

```text
IDENTITY_OK
6.12.80-arm-rpi4-v7l
VERSION="11.0.0 (Tizen11.0/Unified)"
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
BUILD_ID=<TEST_IMAGE_B>
```

`/etc/os-release` does not contain `<PRODUCT_IMAGE>`. Therefore, this round is not a TV product board.

### 1.2 glibc

|Item|Actual value|
|---|---|
| glibc RPM | `glibc-2.40-2.8.armv7l` |
|libc version| GNU libc 2.40 |
|Libc compiler| GNU CC 14.2.0 |
|MemTotal / Initial MemAvailable| 3,976,480 / 3,797,484 kB |
| swap/zram | `/dev/zram0` 1,590,588 kB. Used 0 |
| `vm.overcommit_memory` | 0 |
| CPU |4 Nuclear, online `0-3`|
| governor |4 is certified as `schedutil`, unmodified during current cycle|
| THP |`/sys/kernel/mm/transparent_hugepage` does not exist|

The MemTotal/Governor is different from the approximately 8 GiB / `performance` in the same BUILD_ID report in the previous round; this report retains the current round of measurements and replaces them with the old cosmopolitan variable.

### 1.3 Tools and Materials

- `gst_loop_decode.armv7l` SHA-256:`f691077b718e73d9f281ffb1f08bf056fb4c4e1971ba571a227b0e9db959160e`.
- Original material `/root/cabi.mp4`: 88,765,233 B, SHA-256 `f58743eaba12f47320c4d8ea0ea7f9418b91728335c74df0c352d9730f63dd48`; read-only.
- Regeneration material: 320 x 240, MPEG-4, 60.1, 1,802 frame, 1,679,164 B.
- LLDB uses a temporary running library; `getpid()` and `malloc_trim(0)` of `sleep 300` have succeeded, Trim returns 1 and is then normal detach.
- 8  Road commands: `gst_loop_decode small_320x240.mp4 2 20 40` , We’re going to split up.  1  s.

## 2 . Eight ways to get results.

### 2.1 phase sync

Final valid round to run 4 . 8  All roads are secured.  `PROCESS_READY` , First Round  `PLAYING_START`  And the first round.  `NULL_DONE`  tags;for refault The way.  1/2  Get another round.  `PLAYING_START` .T 1 b It’s actually on the road. PLAYING after + 13.020 ～ 13.059  s. All selected threads are stopped at  `gst_loop_decode.c:213`  PLAYING sleep.T 2   `/proc`  The portrait is on the road.  `NULL_DONE`  after + 5.010 ～ 5.027  s.All  8  Roads in. NULL Then we’ll go back and put it in..runner Exit code is  0 ,  8  Road trim He’s alive..

The three categories in the table are `glibc-heap / other-anon / file-backed`, units of MiB.

|Road.| T0 | T1b | T2 | T4 | `A_ceiling` | A/T2 glibc | trim_return |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.078 / 0.059 / 0.496 | 2.199 / 1.590 / 0.496 | 2.777 / 1.000 / 0.512 | 1.430 / 0.527 / 0.520 | 1.347656 MiB | 48.5232% | 1 |
| 2 | 1.078 / 0.059 / 0.496 | 2.195 / 1.590 / 0.496 | 2.781 / 1.000 / 0.512 | 1.414 / 0.516 / 0.520 | 1.367188 MiB | 49.1573% | 1 |
| 3 | 1.078 / 0.059 / 0.496 | 2.195 / 1.590 / 0.496 | 2.777 / 1.000 / 0.512 | 1.410 / 0.520 / 0.520 | 1.367188 MiB | 49.2264% | 1 |
| 4 | 1.078 / 0.059 / 0.496 | 2.195 / 1.594 / 0.496 | 2.785 / 1.000 / 0.512 | 1.422 / 0.523 / 0.520 | 1.363281 MiB | 48.9481% | 1 |
| 5 | 1.078 / 0.059 / 0.496 | 2.191 / 1.582 / 0.496 | 2.777 / 0.992 / 0.512 | 1.406 / 0.527 / 0.520 | 1.371094 MiB | 49.3671% | 1 |
| 6 | 1.078 / 0.059 / 0.496 | 2.195 / 1.582 / 0.496 | 2.777 / 0.992 / 0.512 | 1.414 / 0.512 / 0.520 | 1.363281 MiB | 49.0858% | 1 |
| 7 | 1.078 / 0.059 / 0.496 | 2.195 / 1.598 / 0.496 | 2.781 / 1.000 / 0.512 | 1.426 / 0.527 / 0.520 | 1.355469 MiB | 48.7360% | 1 |
| 8 | 1.078 / 0.059 / 0.496 | 2.199 / 1.582 / 0.496 | 2.777 / 0.992 / 0.512 | 1.410 / 0.523 / 0.520 | 1.367188 MiB | 49.2264% | 1 |

The 8 road `A_ceiling` totals ** 11,431,936 B (10.902344 MiB)**. The one-way range is 1.347656 – 1.371094 MiB; the recovery ratio is 48.5232 % – 49.3671 %.

### 2.2 M 7 phase confirmation evidence

`rest` takes `malloc_info` global endline `<total type="rest">`; `unsorted` is the sum of each heap `<unsorted total>`. The positive increase represents an increase of T 2 over T 1 b.

|Road.| T1b rest | T2 rest |rest increment| T1b unsorted | T2 unsorted |Unsorted increment| M7 |
|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 379,006 | 2,531,183 | +2,152,177 | 4,505 | 1,818,811 | +1,814,306 |Growth observed|
| 2 | 383,255 | 2,535,444 | +2,152,189 | 5,174 | 1,851,263 | +1,846,089 |Growth observed|
| 3 | 379,265 | 2,532,585 | +2,153,320 | 10,932 | 1,855,528 | +1,844,596 |Growth observed|
| 4 | 385,737 | 2,540,931 | +2,155,194 | 5,445 | 1,915,435 | +1,909,990 |Growth observed|
| 5 | 369,800 | 2,522,588 | +2,152,788 | 2,948 | 1,805,834 | +1,802,886 |Growth observed|
| 6 | 373,757 | 2,521,389 | +2,147,632 | 9,517 | 2,019,537 | +2,010,020 |Growth observed|
| 7 | 390,860 | 2,534,920 | +2,144,060 | 8,062 | 1,970,889 | +1,962,827 |Growth observed|
| 8 | 377,715 | 2,526,837 | +2,149,122 | 2,580 | 1,717,325 | +1,714,745 |Growth observed|

8  Road arena All of them.  8 .T 1 b/T 2  Global fastbin Separately  2,016 – 5,544 B  and  2,400 – 2,600 B .  `malloc_info`  XML Do Not Export tcache Presence.T 1 b XML The selected inn is confirmed PLAYING. T 2  XML It’s right next to the road. trim, Because the serial injection is in each other  `NULL_DONE`  after + 14.251 ～ 14.958  s, Still  40  s NULL window. T 2   `/proc`  The portrait is strict. + 5  s Point, not the same moment..

### 2.3 system-level sampling

|Points| MemAvailable | swap used |Zram `mm_stat` First three|
|---|---:|---:|---|
| PRE_START | 3,743,580 kB | 0 | `4096 74 4096` |
| PRE_TRIM | 3,726,268 kB | 0 | `4096 74 4096` |
| POST_TRIM | 3,693,760 kB | 0 | `4096 74 4096` |
| POST_REFAULT | 3,712,188 kB | 0 | `4096 74 4096` |

PRE_TRIM  ⁇  POST_TRIM The real change of MemAvailable from - 32,508 kB; POST_TRIM  ⁇  POST_REFAULT is + 18,428 kB. The system points cover a wall window by attach/sampled, and do not attribute this fluctuation to the net benefit of the system of 8 circuit trim. The total decrease in glibc PD at the process classifier is listed separately in 2.1.

## 3. Target release phase re-diagnosis already available

|Objective|This round of construction actions|Survival/page evidence| M7 |Release phase `A_ceiling`|Historical static figures|
|---|---|---|---|---:|---:|
| AppUIA |`app_launcher -s AppX`, toggle and return|Start returning PID 23200; 8 s is not in app status; `dotnet-hydra-loader` crash-manager report appears in the same window|Unable to collect|n/a, not injected| 0.219 MiB, 4.48% |
| AppUIB |`app_launcher -s AppQ`, to open application and return|PID 24276 is missing because of `libEGL.so.1` when loaded, rotated from LAUNCHING to DYING|Unable to collect|n/a, not injected| 0.438 MiB, 5.03% |
| Chromium (`AppUIC`) |Local heavy page to navigate to `about:blank`|The main process survives but is blocked by `Wait for the server to be ready`; no `/run/wayland*`, no renderer, no `ewk_view_url_set` / LoadProgress|Unable to collect|n/a, not injected|Nominal 0.019531 MiB, 0.196 %|

The key failure is:

```text
/usr/apps/AppQ/bin/runner: error while loading shared libraries:
libEGL.so.1: cannot open shared object file: No such file or directory

/usr/bin/enlightenment: error while loading shared libraries:
libEGL.so.1: cannot open shared object file: No such file or directory

ERR<28657>: ... _ecore_wl2_display_wait() Wait for the server to be ready.
ls: cannot access /run/wayland*: No such file or directory
```

AppUIA/AppuiB historical values are from `<TEST_IMAGE_A>`, glibc `2.40-3.12`; Chromium historical nominal values are from the current round with BUILD_ID/glibc, but release phase was unverified at that time. Historical values are only recorded in parallel and are not mixed with the current round 8 data into mirror A/B.

## 4.

### 4.1 Injecting Window and Lock Stopping Agent

8  All roads selected. thread  1 , The top of the pavilion is  `clock_nanosleep` . The courtyard is not here.  `malloc/free/realloc`  Path. All processes are in T 2 /T 4  It’s all in the state.  `S` .

|Road.|Full LLDB package|MI+trim Time Window within LLDB|utime increment|stime increment|
|---:|---:|---:|---:|---:|
| 1 | 1.28 s | 0.284 s | 0 | 0 |
| 2 | 1.17 s | 0.255 s | 0 | 0 |
| 3 | 1.20 s | 0.269 s | 0 | 0 |
| 4 | 1.26 s | 0.345 s | 0 | 0 |
| 5 | 1.17 s | 0.252 s | 0 | 0 |
| 6 | 1.20 s | 0.268 s | 0 | 0 |
| 7 | 1.22 s | 0.273 s | 0 | 0 |
| 8 | 1.31 s | 0.270 s | 0 | 1 tick |

The complete package is surrounded by `/proc/uptime` LLDB process; the internal window is obtained twice by `platform shell date`, but contains `malloc_info`, flush/flose and `malloc_trim`, not an independent delay in the call of `malloc_trim` in production. The target is also debugger stop time includes attach, review, command assignment and detach.

### 4.2 again PAYING

|Road.| T4→T5 minflt | majflt |utime/ stime increment|zram increment|
|---:|---:|---:|---|---:|
| 1 | +519 | 0 | +14 / +2 ticks | 0 |
| 2 | +525 | 0 | +15 / +2 ticks | 0 |

T 5 is about 5 s sampling after the second round of `PLAYING_START`. Both paths swap Used keep 0, zram `mm_stat` unchanged. The calibration does not apply frame time or end-to-end response time, but process/ CPU tick proxy.

## 5. Failure, restrictions and anomalies

- AppUIA, AppUIB, Chromium did not confirm M 7, and therefore did not inject trim under the contract and did not fill out the nominal release phase recovery.
- The graphic environment lacks `libEGL.so.1`, constant network network; no mirrors or patches are modified during this cycle.
- run 1  T 1 b/T 2   `/proc`  Point is actually about + 17  s/+ 13 ～ 14  s. run 2  Amendments T 1 b, But before  5  Road T 2  Still + 6.1 ～ 10.8  s. run 3  `/proc`  Time series compliance, but serial T 1 b LLDB ♪ Has fallen into the NULL.All three rounds of evidence of deviations were retained, and the master table was only used run 4 .
- Run 4 ensures that each route T 1 b XML is in PLAYING, running the most adjacent LLDB sessions in parallel at the time 1 s is staggered; this increases the CPU/debugger disturbance during the collection period. T 1 b `/proc` was collected before attach.
- `malloc_info` will be distributed by itself; T 1 b/ T 2 is used to call the same sequence, but may still disturb the allocator state.
- `glibc-heap` uses `[heap]` plus 1 MiB alignment anonymous segment agent, not allocator ownship.
- dmesg does not appear for this round to add LMK, OOM, billed program, Fatal or SIG 11. The three rows of the grep command are only for the start-up period `oom_control/oom_adj is deprecated` text.
- Normal `app_launcher -t AppK` returns `-6`; the process exits after sending TERM to PID 25398, which is started in the current round and is still alive.

## 6.

```text
TEMP_ROOT_ABSENT
TEMP_ROOT2_ABSENT
gst_loop_decode:NONE
reclaim_probe:NONE
lldb:NONE
lldb-server:NONE
AppUIC:NONE
efl_webprocess:NONE
PID25398_GONE
```

`/root/l6scaleprobe` and `/root/l6scaleprobe2`, transcoded products, temporary Chromium HTML, LLDB run library and XML have been deleted. `/root/cabi.mp4` has not been modified. After cleaning, app status only `AppV` already existed before the task.

## 7. Original file

- Environment and LLDB: `board_results/l6_release_phase_scale_20260812/stage0/`
- Final validity 8 Route Sample: `board_results/l6_release_phase_scale_20260812/multi/run4/lane{1..8}/`
- Consisting System Point: `board_results/l6_release_phase_scale_20260812/multi/run4/system_*.txt`
- M7 XML:`board_results/l6_release_phase_scale_20260812/multi/run4/lane{1..8}/malloc_info_{T1b,T2}.xml`
- I’m gonna give you a little detail.: `board_results/l6_release_phase_scale_20260812/multi/{phase_values,malloc_info_values,derived_values}.tsv`
- Time-series deviation wheel: `board_results/l6_release_phase_scale_20260812/multi/run{1,2,3}/`
- Runner with anomaly: `board_results/l6_release_phase_scale_20260812/multi/run4/{run_record,dmesg_before,dmesg_after,dmesg_alerts}.txt`
- Target detection: `board_results/l6_release_phase_scale_20260812/{systemui_start,systemui_failure_evidence,AppUIB_start,chromium_start,chromium_current_profile,chromium_direct_probe}.txt`
- Clear evidence: `board_results/l6_release_phase_scale_20260812/{cleanup,cleanup_app_verify,cleanup_app_fallback}.txt`, `multi/run4_cleanup.txt`
- Complete list: `board_results/l6_release_phase_scale_20260812/raw_file_manifest.txt`

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/l6_release_phase_scale.md)
