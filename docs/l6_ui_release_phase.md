> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# Real UI target release phase L 6 measurement

Date of collection: 2026-08-12 (host CST)/ 2026-08-13 (on board JST)

Board: RPI 4 test panel for current `<TEST_BOARD_IP>`

Channel: `sdb -s <TEST_BOARD_IP>:26101`, root mode
Original data root: `board_results/l6_ui_release_phase_20260812/`

The report records only the facts and the derivatives of the contract definition and does not make an online decision.

## 1. Environmental recognition

### 1.1 Identity Gate

Door of identity passed. Original:

```text
IDENTITY_OK
Linux localhost 6.12.80-arm-rpi4-v7l #1 SMP Tue Jul 28 02:41:25 UTC 2026 armv7l GNU/Linux
VERSION="11.0.0 (Tizen11.0/Unified)"
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
BUILD_ID=<TEST_IMAGE_B>
```

`/etc/os-release` does not contain `<PRODUCT_IMAGE>`, so this round is not a TV product board.

### 1.2 glibc, compost variable and graphic stack

|Item|Actual values|
|---|---|
| glibc RPM | `glibc-2.40-2.8.armv7l` |
| libc | GNU libc 2.40. GNU CC 14.2.0 |
| libc SHA-256 | `d5e36dd6339e95adedcbb01b655bc3df46d233fbba5d98f24105192eb8935015` |
|MemTotal / Initial MemAvailable| 3,976,480 / 3,406,732 kB |
| swap/zram | `/dev/zram0` 1,590,588 kB. Used 0 |
|Zram `mm_stat` First three| `4096 74 4096` |
| CPU |4 Nuclear, online `0-3`|
| governor |All four are `schedutil`, unmodified for the current round|
| compositor | `display-manager` active/running, MainPID 2600, `NRestarts=3050` |
| Wayland |`/run/wayland-0` exists|
|Initial target| AppUIA PID 2542. AppUIB PID 2743 |

glibc release corresponds to `2.40-2.8` for this round. History AppUIA/ AppUIB
Static data from another mirror, `<TEST_IMAGE_A>`, glibc `2.40-3.12` cannot be considered
Same mirroring.

### 1.3 LLDB minimum authentication

Temporary LLDB is 22.1.8. `sleep 300`

```text
SLEEP_PID=10268
(lldb) expr -t 5000000 -- (int)getpid()
(int) $0 = 10268
(lldb) expr -t 5000000 -- (int)malloc_trim(0)
(int) $1 = 1
(lldb) detach
Process 10268 detached
LLDB_RC=0
SLEEP_ALIVE_AFTER=1
```

The official `malloc_info` attach is used independently to execute `thread list` + `bt all`.
thread #1 stopped in AppUIB at Ecore `poll()` main cycle, stopped in AppUIA
`.NET` / Ecore `poll()` main cycle; there is no frame of malloc/free/realloc in the register.

## 2. M 7 caliber and action

`rest`  Remove  `malloc_info`  XML Endline of Global  `<total type="rest">` .  `unsorted`
Summation for each head `<unsorted total>`. Only significant idle bytes are observed that match release actions
Growth only confirms M 7 and allows trim. Controlled GStreamer reference, `rest` growth is about
2.15 MiB, `unsorted` Growth is about 1.7-2.0 MiB.

|Objective|Allocation/activity phase|Release Photo|Every round fresh.|
|---|---|---|---|
| AppUIB |Start the keyboard setting, ISE setting, Nui gadget viewer, share panel, account setting, 3 s; all three rounds of 5/5 entering running|`app_launcher -t`, wait for 10 s|Three rounds PID 19825 / 20607 / 21210|
| AppUIA |`tizen.syspopup` starts consecutively with 5 times, with different messages sent at different intervals 1 s; 5/5 returns the current round AppUIA PID|T 1 and `malloc_info` will wait for approximately 22 s extract T 2; gadget automatically closes during this period|Three rounds PID 22504 / 22907 / 23862|
| Chromium |`AppUIC -v -n file:///tmp/l6_ui_heavy_release.html`; page designer 5 s and enters after heavy, 30 s and navigating `about:blank#L6_UI_RELEASED`|Page Navigator Not Actual|No effective release phase, no entry n= 3/injection|

## 3. AppUIB

All three categories are Private_Dirty, units MiB.

| rep |Points| glibc-heap | other-anon | file-backed | total |
|---:|---|---:|---:|---:|---:|
| 1 | T0 | 9.594 | 17.445 | 3.227 | 30.266 |
| 1 | T1 | 9.055 | 15.824 | 3.227 | 28.105 |
| 1 | T2 | 9.055 | 16.418 | 3.250 | 28.723 |
| 2 | T0 | 10.145 | 16.816 | 3.227 | 30.188 |
| 2 | T1 | 9.770 | 15.457 | 3.227 | 28.453 |
| 2 | T2 | 9.605 | 15.742 | 3.250 | 28.598 |
| 3 | T0 | 9.594 | 17.422 | 3.227 | 30.242 |
| 3 | T1 | 9.051 | 15.805 | 3.227 | 28.082 |
| 3 | T2 | 9.059 | 16.406 | 3.250 | 28.715 |

### 3.1 M 7 Evidence

| rep | T1 rest | T2 rest |rest increment| T1 unsorted | T2 unsorted |Unsorted increment| M7 |
|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 1,788,739 | 1,761,181 | -27,558 | 20,138 | 78,578 | +58,440 |Not confirmed|
| 2 | 1,792,925 | 1,759,329 | -33,596 | 452,052 | 63,233 | -388,819 |Not confirmed|
| 3 | 1,776,931 | 1,746,015 | -30,916 | 17,471 | 68,155 | +50,684 |Not confirmed|

All three rounds of the global rest drops, and no idle byte growth is observed. None of the three rounds was called under the M7 contract
`malloc_trim(0)`, hence `A_ceiling`, recycling ratio, `trim_return` and T 4-T 5 costs
Both n/a.

## 4. AppUIA

The three categories are Private_Dirty, units of MiB. The following table is a summary of the clean re-testing of M7.
None of the three rounds.

| rep |Points| glibc-heap | other-anon | file-backed | total |
|---:|---|---:|---:|---:|---:|
| 1 | T0 | 5.395 | 12.238 | 2.047 | 19.680 |
| 1 | T1 | 5.395 | 12.246 | 2.047 | 19.688 |
| 1 | T2 | 5.395 | 12.250 | 2.070 | 19.715 |
| 2 | T0 | 5.449 | 12.238 | 2.047 | 19.734 |
| 2 | T1 | 5.449 | 12.246 | 2.047 | 19.742 |
| 2 | T2 | 5.449 | 12.250 | 2.070 | 19.770 |
| 3 | T0 | 5.395 | 12.242 | 2.047 | 19.684 |
| 3 | T1 | 5.395 | 12.250 | 2.047 | 19.691 |
| 3 | T2 | 5.395 | 12.254 | 2.070 | 19.719 |

### 4.1 M 7 Evidence

| rep | T1 rest | T2 rest |rest increment| T1 unsorted | T2 unsorted |Unsorted increment| M7 |
|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 2,082,798 | 2,089,929 | +7,131 | 429,978 | 430,371 | +393 |Not confirmed|
| 2 | 2,153,726 | 2,160,632 | +6,906 | 429,919 | 430,247 | +328 |Not confirmed|
| 3 | 2,083,458 | 2,090,535 | +7,077 | 429,290 | 429,778 | +488 |Not confirmed|

Three rounds of action are used in the original version as 5 times `test successful ret = < AppUIA PID>`.
T 1-T 2 Growth is hundreds of bytes unsorted and about 7 KiB rest, which does not constitute a reference release phase
MiB class idle byte growth. Most audits do not confirm M 7, no trim for three rounds, so it's official
`A_ceiling` and the price is n/a.

## 5. Chromium

### 5.1 page authenticity door

Officially read only PID 25408 and renderer PID 25440. Loading original:

```text
ewk_view_url_set(...): url: file:///tmp/l6_ui_heavy_release.html
LoadProgressChanged(...): progress : 0.1
LOAD_PROGRESS_1=0
RELEASE_NAVIGATION_VERIFIED=0
```

37 s does not contain `LoadProgress=1`, `DidFinishLoad`, `L6_UI_HEAVY` or
`about:blank#L6_UI_RELEASED` evidence. App-control rehearsal is the other way back to PID, but it is not the only way to get to the PID.
However, the URL is actually loaded as `http://<LAUNCH_TOKEN>/`, not the specified file.

### 5.2 Reads only pictures

All three categories are Private_Dirty, units MiB.

|Process|Points| glibc-heap | other-anon | file-backed | total |
|---|---|---:|---:|---:|---:|
| main 25408 | P12 | 11.070 | 5.047 | 9.320 | 25.438 |
| main 25408 | P37 | 11.070 | 5.047 | 9.320 | 25.438 |
| renderer 25440 | P12 | 0.996 | 1.273 | 0.457 | 2.727 |
| renderer 25440 | P37 | 0.996 | 1.273 | 0.457 | 2.727 |

The three types of Private_Dirty at the two-hour point are identical. Because neither the heavy page nor the blank navigation has occurred,
Chromium did not have an auditable T 1/T 2, let alone M 7; no nominal value was injected or given under the contract.

## 6. Core results versus comparison

|Objective| M7 |Release phase `A_ceiling`|Recovery rate| trim_return |Cost/cost|
|---|---|---:|---:|---:|---|
| AppUIB |3/3 Unrecognized| n/a | n/a | n/a |n/a, not trim|
| AppUIA |3/3 Unrecognized| n/a | n/a | n/a |n/a, not trim|
| Chromium main/renderer |Page Loading and Release Navigation Unverified| n/a | n/a | n/a |n/a, not trim|

|Objective|Release phase of this round|History Still|Controlled GStreamer base|Comparability|
|---|---:|---:|---:|---|
| AppUIB |n/a, M 7 not confirmed| 0.438 MiB / 5.03% |About 49 %|Historical values from `<TEST_IMAGE_A>` / glibc 2.40-3.12; current round is toolchain_20260728 / 2.40-2.8|
| AppUIA |n/a, M 7 not confirmed| 0.219 MiB / 4.48% |About 49 %|Ibid.|
| Chromium |n/a, page not passed| 0.019531 MiB / 0.196% |About 49 %|History Chromium data from different mirrors; not loaded on this round page|

Controlled GStreamer 49 % from BUILD_ID, glibc `2.40-2.8`
`docs/l6_release_phase_scale.md`; this is a parallel caliber and does not replace the ratio with the UI target.

## 7. Failed, deviation and limitation

1. The first implementer for AppUIB tried to write `malloc_info` XML to `/root`. The expression is in
   Run under `<USER>` target access, `fopen` returns the empty pointer and then the LLDB expression triggers SIGEV;
   The LLDB original is that the process has been restored to the state before the expression was executed. The wheel was aborted at T1, not reached T2, not
   Trim; then `/tmp` sets, copys back to the catalogue of evidence and removes it immediately. Original evidence is stored in
   `runs/AppUIB/rep1_attempt1/`.
2. AppUIA Initial Autogates the small positive fluctuations of `8-40 B` unsorted with about `4 KiB` rest
   Two rounds of `trim_return=1`, glibc
   Classification PDs are down 368,640 B, but M 7 is not valid, so all calls and values are cancelled and not counted
   Formal form. Original evidence is stored in `runs/systemui/rep{1,3}_attempt_auto_gate/`. Official three rounds
   Change to host audit, none injected.
3. Chromium read-only scripts could not be covered by the POSIX `sh` function after core data was taken
   Writes your own directory to the final dmesg/ DONE tag; process cleansing and `health_after.txt` have been completed first.
   Then independently confirm that there are no Choromium, Compositor activity, so the page and P12/P 37 data
   Retain; the question of completeness at the end of the script is recorded as abnormal.
4. AppUIB's five external apps confirmed running before T 1; one of them was self-contained at the time of cleanup
   Quits, so there are only four successful triminate originals per round. Eventually, it is not in app status.
5. None of the three targets passed M 7, so T 4 / T 5 is not in compliance; no real UI release can be given
   The trim of the phase stops, minflt/majflt, zram swaps or utime/stime costs.
6. Six official UI dmesg alert files were empty; no LMK/OOM/fatal was observed.

## 8.

Original text:

```text
ROOT_TEMP_ABSENT
TMP_L6_UI_COUNT=0
glibc-2.40-2.8.armv7l
active
MainPID=2600
Result=success
NRestarts=3050
AppQ (21210)
AppX (23862)
Swap: 1590588 0 1590588
```

`/root/l6uirelease` and `/tmp/l6_ui*` have all been deleted. Temporary LLDB run library, script, HTML
Neither XML will remain on board; no package installed, no permanent configuration changes. Zram is still Used 0 at close.
`NRestarts` of copositor is the same opening as 3050.

## 9. Original list of documents

- Environment and LLDB: `board_results/l6_ui_release_phase_20260812/stage0/`
- Access check and rehearsal: `board_results/l6_ui_release_phase_20260812/prescreen/`
- AppUIB Official three rounds: `board_results/l6_ui_release_phase_20260812/runs/AppUIB/rep{1,2,3}/`
- AppUIA Official three rounds: `board_results/l6_ui_release_phase_20260812/runs/systemui/rep{1,2,3}/`
- Chromium Official Read Only Recitation: `board_results/l6_ui_release_phase_20260812/runs/chromium/blocked_attempt/`
- Endurance: `runs/AppUIB/rep1_attempt1/`, `runs/systemui/rep{1,3}_attempt_auto_gate/`
- Implementation: `board_results/l6_ui_release_phase_20260812/scripts/`
- End evidence: `board_results/l6_ui_release_phase_20260812/post/cleanup.txt`
- A complete list of the original files of 291 SHA-256:
  `board_results/l6_ui_release_phase_20260812/raw_file_manifest.sha256`

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/l6_ui_release_phase.md)
