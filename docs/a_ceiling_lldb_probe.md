> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# A_ceiling LLDB fact-finding report

Date: 2026-08-06 (UTC at all times on board)
Scope: RPI 4 `.25` only; no connection or operation TV `.26`. This task does not install a package and does not modify a permanent configuration.

## 1. Identity and S 1 capability verification

Each plate script carries out an identity claim prior to the initial collection.

```text
kernel=6.12.80-arm-rpi4-v7l
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
BUILD_ID=<TEST_IMAGE_A>
IDENTITY_OK_RPI4_UNIFIED_DEV
uid=0(root)
```

Original LLDB status on board:

```text
/usr/bin/lldb
MISSING:lldb-server
lldb: error while loading shared libraries: libclang-cpp.so.22.1: cannot open shared object file: No such file or directory
```

`/usr/bin/lldb` refers to a symbol link to `/opt/usr/home/owner/share/tmp/sdk_tools/lldb/bin/lldb`; `lldb-server` actually exists with the directory, but it also lacks the same running library. The RPM on the board is `lldb-22.1.8-19.1.armv7l` and only the LLVM/ Clang package has been installed.

In order to complete the temporary running capability validation, `clang-22.1.8-19.1.armv7l.rpm` and `libllvm-22.1.8-19.1.armv7l.rpm` were downloaded from the Tezen official Base Toolchain repository, and only the following two ARM EABI 5 `.so` were removed from the package to the temporary `/root/lldb-runtime` and the RPM installation was not implemented through the one-time `LD_LIBRARY_PATH` use:

```text
libLLVM.so.22.1       sha256 bdf79f73567deaa4cb5788a4b2ea8dce59460103782a9103c9a5111977d90de1
libclang-cpp.so.22.1 sha256 0dbb64ecc4fb5d3e8d040ab25beae622e7c8e55f559a00e8666498dc56df2938
lldb version 22.1.8
```

LLDB helps to confirm the units of `expression -t/--timeout` are microseconds; the official call is to use `-t 5000000`. One-time `sleep 300` validates the original extract:

```text
SLEEP_PID=11128
thread #1 ... __GI___clock_nanosleep_time64 ...
(lldb) expr -t 5000000 -- (int)getpid()
(int) $0 = 11128
(lldb) expr -t 5000000 -- (int)malloc_trim(0)
(int) $1 = 1
(lldb) detach
Process 11128 detached
LLDB_RC=0
SLEEP_CLEANED
```

S 1 determines that: attach, expression execution, symbol resolution and detach are all successful.

## 2. Fresh and injection records

Each round starts with `app_launcher -t` and then `app_launcher -s`, termination and start-up exit codes are 0 and PID changes are confirmed; then runs the former `test_board_prepare_load.sh` three-round application to switch and station 60 s. Six rounds of PID evidence are as follows:

|Objective| rep |Old PID|New PID| load rc |Rotation Status|
|---|---:|---:|---:|---:|---|
| AppUIA | 1 | 1004 | 1003 | 0 | COMPLETE |
| AppUIA | 2 | 1003 | 1028 | 0 | COMPLETE |
| AppUIA | 3 | 1028 | 12219 | 0 | COMPLETE |
| AppUIB | 1 | 915 | 15854 | 0 | COMPLETE |
| AppUIB | 2 | 15854 | 17051 | 0 | COMPLETE |
| AppUIB | 3 | 17051 | 18248 | 0 | COMPLETE |

`thread list` and `bt all` are executed after each attach. All six rounds select the thread #1; AppUIA selects the box `poll → ecore_main_loop → AppCore → Dali/C# binder` and AppUIB `poll → ecore_main_loop → AppCore → ui_app_main → runner`. There are no `malloc/free/calloc/realloc/arena` hits except for the `malloc_trim` command that was subsequently entered.

|Objective| rep |Selected Threads and Docks| trim_return |Expr Time Evidence| detach |LLDB All Original|
|---|---:|---|---:|---|---|---|
| AppUIA | 1 |# 1, `poll`, Ecore| 1 |Single timer N/A; full manual review session 39606.063 ms|Success| `test_board/runs/systemui/rep1/lldb_injection.txt` |
| AppUIA | 2 |# 1, `poll`, Ecore| 1 |Single timer N/A; no script interpreter; expr in host batch upper bound 250.707 ms|Success| `test_board/runs/systemui/rep2/lldb_injection.txt` |
| AppUIA | 3 |# 1, `poll`, Ecore| 1 |Time stamp package 319.429 ms|Success| `test_board/runs/systemui/rep3/lldb_injection.txt` |
| AppUIB | 1 |# 1, `poll`, Ecore| 1 |Time stamp package 323.866 ms|Success| `test_board/runs/AppUIB/rep1/lldb_injection.txt` |
| AppUIB | 2 |# 1, `poll`, Ecore| 1 |Time stamp package 317.407 ms|Success| `test_board/runs/AppUIB/rep2/lldb_injection.txt` |
| AppUIB | 3 |# 1, `poll`, Ecore| 1 |Time stamp package 331.190 ms|Success| `test_board/runs/AppUIB/rep3/lldb_injection.txt` |

Timetamping packages are the margin values of `platform shell date +%s%N` executed before and after LLDB, including LLDB command assignments and second shell start times, not pure `malloc_trim` CPU time. LLDB is compiled without script language support and therefore cannot use the embedded Python single clock.

## 3. T 0 / T 1 ' / T 2 Full sample

PD, Rss, Pss and zram are all kB. `zram orig/mem` is `orig_data_size` and `mem_used_total` of `mm_stat`. Full number of subparagraphs, various Rss/PDs, `free` six fields, `smaps_rollup`, zram nine fields and original `/proc/<pid>/stat` can be found in `all_points.tsv` and the round tables.

| target | rep | point | glibc PD kB | other PD kB | file PD kB | total PD kB | Rss/Pss kB | minflt/majflt | zram orig/mem kB | MemAvailable kB |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AppUIA | 1 | T0 | 5900 | 12252 | 2396 | 20548 | 49592/31986 | 19507/228 | 20776/12860 | 6725908 |
| AppUIA | 1 | T1' | 5556 | 12256 | 2420 | 20232 | 49244/31669 | 19510/228 | 20776/12860 | 6717204 |
| AppUIA | 1 | T2 | 5556 | 12260 | 2420 | 20236 | 48104/30949 | 19645/228 | 20776/12860 | 6716672 |
| AppUIA | 2 | T0 | 4976 | 5988 | 2396 | 13360 | 42776/24910 | 14647/34 | 20776/12860 | 6719780 |
| AppUIA | 2 | T1' | 4784 | 5992 | 2420 | 13196 | 42584/24747 | 14650/34 | 20776/12860 | 6723088 |
| AppUIA | 2 | T2 | 4784 | 5996 | 2420 | 13200 | 41444/24027 | 14785/34 | 20776/12860 | 6723132 |
| AppUIA | 3 | T0 | 4996 | 5980 | 2396 | 13372 | 42776/24897 | 14521/0 | 20776/12860 | 6721384 |
| AppUIA | 3 | T1' | 4772 | 5984 | 2420 | 13176 | 42548/24701 | 14523/0 | 20776/12860 | 6715392 |
| AppUIA | 3 | T2 | 4772 | 5988 | 2420 | 13180 | 41408/23981 | 14658/0 | 20776/12860 | 6714764 |
| AppUIB | 1 | T0 | 9804 | 18144 | 3252 | 31200 | 63852/49396 | 67078/54 | 288/404 | 6781072 |
| AppUIB | 1 | T1' | 9380 | 18240 | 3276 | 30896 | 63532/49087 | 67416/54 | 288/404 | 6722452 |
| AppUIB | 1 | T2 | 9380 | 18240 | 3276 | 30896 | 63532/49087 | 67416/54 | 288/404 | 6722520 |
| AppUIB | 2 | T0 | 9312 | 18820 | 3252 | 31384 | 64036/49579 | 67227/0 | 288/404 | 6770732 |
| AppUIB | 2 | T1' | 8844 | 18672 | 3276 | 30792 | 63428/48983 | 67420/0 | 288/404 | 6761556 |
| AppUIB | 2 | T2 | 8844 | 18764 | 3276 | 30884 | 63520/49075 | 67485/0 | 288/404 | 6721536 |
| AppUIB | 3 | T0 | 8836 | 19352 | 3252 | 31440 | 64092/49635 | 67223/0 | 288/404 | 6698696 |
| AppUIB | 3 | T1' | 8388 | 19336 | 3276 | 31000 | 63636/49191 | 67488/0 | 288/404 | 6740560 |
| AppUIB | 3 | T2 | 8388 | 19340 | 3276 | 31004 | 63640/49195 | 67489/0 | 288/404 | 6741296 |

Six rounds. T 0 →T 1 ' zram The nine fields are always the same word for word.,  `orig_data_size`  and  `mem_used_total`  The difference is...  0 .Not observed trim Yeah. zram Growth attribution.

## 4. Core results compared to PAGEOUT

below is the median number of three rounds per target. `A_ceiling`  As per contract glibc-heap Category  Private_Dirty  T 0 →T 1 ' Decline; total PD Decline Independent List. `B_glibc`  Use of the same target as in the previous report PAGEOUT rep 1  Fresh original value, not front wheel PAGEOUT Middle after impact.

|Objective| A_ceiling glibc PD |Total PD Decline| trim_return | refault min/maj |T 2 command time-consuming|B_glibc Fresh Top| A/B |Against the facts|
|---|---:|---:|---|---:|---:|---:|---:|---|
| AppUIA | 0.219 MiB | 0.191 MiB | 1 / 1 / 1 | 135 / 0 | 33.447 ms | 2.781 MiB | 7.87% | A < B |
| AppUIB | 0.438 MiB | 0.430 MiB | 1 / 1 / 1 | 1 / 0 | 30.131 ms | 7.863 MiB | 5.56% | A < B |

Quantities per rotation:

|Objective| rep |glibc PD Decline|Total PD Decline|glibc recycling account T 0 glibc PD|Total recovery account T 0 Total PD| refault min/maj | T2 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| AppUIA | 1 | 0.336 MiB | 0.309 MiB | 5.83% | 1.54% | 135 / 0 | 34.228 |
| AppUIA | 2 | 0.188 MiB | 0.160 MiB | 3.86% | 1.23% | 135 / 0 | 31.459 |
| AppUIA | 3 | 0.219 MiB | 0.191 MiB | 4.48% | 1.47% | 135 / 0 | 33.447 |
| AppUIB | 1 | 0.414 MiB | 0.297 MiB | 4.32% | 0.97% | 0 / 0 | 30.005 |
| AppUIB | 2 | 0.457 MiB | 0.578 MiB | 5.03% | 1.89% | 65 / 0 | 30.366 |
| AppUIB | 3 | 0.438 MiB | 0.430 MiB | 5.07% | 1.40% | 1 / 0 | 30.131 |

Both objectives meet `A_ceiling ≤ B_glibc`; no reverse attributions for interpretation are present during this cycle.

### Each target is a fact.

- AppUIA:Real process.  `malloc_trim(0)`  reclaim glibc-heap  Private_Dirty  Medium  0.219 MiB , Zen. T 0  glibc Pocket Private Dirty Pages  4.48 %, I’m a total private dirty page.  1.47 %.
- AppUIB:Real process.  `malloc_trim(0)`  reclaim glibc-heap  Private_Dirty  Medium  0.438 MiB , Zen. T 0  glibc Pocket Private Dirty Pages  5.03 %, I’m a total private dirty page.  1.40 %.

## 5. Failures and limitations

- No target hangs, expression timeout, dectach failed or retryed; six rounds of target survive after operation, application manager is running.
- The initial LLDB RPM lacks operational dependencies; it cannot run until using the two temporary shared libraries of the exact official RPM. The RPM database on the board is unchanged.
- S 1  First time sleep Command tries to use an outer layer that does not exist on the plate  `timeout` , So, in LLDB attach Before rc  127  Quit, sleep cleared; confirm LLDB Self  `expression -t`  Run back and through..
- AppUIA rep 1 does not have a single extr time; rep 2 gets `Embedded script interpreter unavailable` when trying to embed Python. rep 3 and AppUIB are used before and after shell times, the difference contains the cost of the command assignment.
- T 0  ⁇ T 1 ' also contains process disturbances in LLDB expression execution itself. A small number of sections and non-glibc PD changes can be observed in the rounds; a net decrease in the glibc-heap category is reported as contracted, without replacing the total PD with glibc recovery.
- The difference between `refault_cost` takes T 2 -T 1 ' . T 0  ⁇ T 1 ' ' s increase in value consists mainly of the cost of the attach/express, which is not included in the value.
- T 2 is a time-consuming return of `app_launcher -s` and is not a UI delay entered into the visible frame.
- `glibc-heap` remains the historical proxy of `[heap]` plus 1 MiB alignment, not allocator ownship.
- Six rounds of Fatal baseline and end check are 0; no LMK, OOM, SIGSEGV or signal 11.
- Temporary `/root` tmpfs have been offloaded, and the probe, script and running library are left with 0. The bottom `/root` directory mode after unloading is `dr-xr-x---`, but root writes the probe successfully; test file has been deleted immediately, not executed.

## 6. Original list of documents

- S 1 Dependence and sleep authentication: `board_results/a_ceiling_lldb_20260806/s1/`
- Complete sampling per round: `board_results/a_ceiling_lldb_20260806/test_board/runs/{systemui,AppUIB}/rep{1,2,3}/`
- Original LLDB round: `lldb_injection.txt` in each of the above-mentioned rounds
- Quantification by rotation: `board_results/a_ceiling_lldb_20260806/derived_metrics.tsv`
- Summary of three full-point fields: `board_results/a_ceiling_lldb_20260806/all_points.tsv`
- Recovery of on-site evidence: `board_results/a_ceiling_lldb_20260806/test_board/pre_cleanup.txt`, `cleanup.txt`
- Text of provisional execution: `board_results/a_ceiling_lldb_20260806/scripts/`
- List of all documents by item: `board_results/a_ceiling_lldb_20260806/raw_files_manifest.txt`

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/a_ceiling_lldb_probe.md)
