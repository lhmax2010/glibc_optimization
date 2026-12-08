> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# L 6 Feasibility Survey Report

Date: 2026-08-07
Range: RPI 4 `.25` only; no connection or operation TV `.26`. This round does not call `malloc_trim`, `pageout`, does not install packages, does not restart service, does not modify a permanent configuration.
Channel: `<USER_HOME>/tizen-studio/tools/sdb`, `sdb root on`.

## 1. Self-inspection

Check the core content of `rpi4`, `/etc/os-release`, including `unified-dev`, for each collection stage; the first and final measurements are passed:

```text
<TEST_BOARD_IP>:26101 device rpi4
Switched to 'root' account mode
IDENTITY_OK
uid=0(root) gid=0(root) ...
Linux localhost 6.12.80-arm-rpi4-v7l #1 SMP Mon Jul 27 09:29:29 UTC 2026 armv7l GNU/Linux
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
BUILD_ID=<TEST_IMAGE_A>
```

Original identity and channel: `board_results/l6_target_feasibility_20260807/identity_and_channel.txt`.

`/tmp` is `noexec` and the bottom `/root` is read-only. For the running of the armv 7 l `profile`, the 64 MiB tmpfs are temporarily mounted in `/root` and only `reclaim_probe` is placed; the finish is unloaded. The smoke for PID 1 has successfully exported `reclaim_probe.v1` JSON.

## 2. Application list and candidate

Full `app_launcher -l` with 59 rows, original in `board_results/l6_target_feasibility_20260807/app_launcher_list.txt`. Mirrors do not have a name or appid application UI with video/ media/player; there is a browser, hidden WebView, library UG and boarded media test tool.

|Category|Appid/Tool|Executable Path|launchpad subprocess|This round of facts|
|---|---|---|---|---|
|Browser| `AppL` | `/usr/apps/AppL/bin/chrome_tizen` |Yes, Lord. PID  9098  PPID= 740 ,  740  is  `ServiceJ`|Can front desk start and maintain 60 s; multi-process|
|Hide WebView| `AppK` | `/opt/usr/globalapps/AppK/bin/efl_webview_app` |Yes, PDID 11625 = 740|Startable with `efl_webprocess` subprocesses; ANR appears at termination, see anomaly|
|Web Services| `AppM` | `/usr/bin/wrt-service` |Not started, no determination possible|`Nodisplay=1`, not a candidate for the front page of this round|
|Web Service Launcher| `AppN` | `/usr/bin/wrt-service-launcher` |Not started, no determination possible| `Nodisplay=1` |
|Figure UG| `attach-panel-gallery` | `/usr/ug/bin/attach-panel-gallery` |Quit 5 s after startup, not get PPPID|`app_launcher` gives PID 11544 but then `not running`|
|Camera UG| `attach-panel-camera` | `/usr/ug/bin/attach-panel-camera` |Not started|sifting only by image class name; no cameras are accessed in current cycle|
|NuI Graphical Candidate| `AppJ` | `/usr/apps/AppJ/bin/NUIGadgetViewer.dll` |Not started|`dotnet-nui`, only listed, not started in browser/play|
|Permanent UI| `AppQ` | `/usr/apps/AppQ/bin/runner` |Yes, PDID 960 = 740|Permanent process already in place, not restarting this round|
|Permanent UI| `AppX` |Manise is `AppUIA.dll`; running exe is `/usr/bin/dotnet-hydra-loader`|No, PDID 1013 = 869|Permanent process already in place, not restarting this round|
|Platform Play Test| `player_test` | `/usr/bin/player_test` |No, it's not an app|Automatically play through the Wayland Session Environment|
|GStreamer Test| `gst-launch-1.0` | `/usr/bin/gst-launch-1.0` |No, it's not an app|Command-line decoded play|

`pkginfo --appcontrol` does not list app-control entries for browsers, WebView, and libraries. The original candidate metadata are available from `candidate_metadata.txt` and `additional_candidate_metadata.txt`.

## 3. Browser Survey

### 3.1 Launch and Process Structure

_Other Organiser

```text
$ app_launcher -s AppL
... successfully launched pid = 9098 with debug 0
HOST_RC=0

[aul_app_lifecycle_get_state test] AppL
==> result: 0, state: RESUMED
```

Process tree is identified as a multi-process structure, not a single-process browser:

```text
chrome_tizen,9098
  `-chrome_tizen,9120 --type=zygote
      |-chrome_tizen,9166 --type=renderer
      |-chrome_tizen,9167 --type=renderer
      `-chrome_tizen,9194 --type=renderer
```

The complete `ps -ef`, PID/PPID/exe/cmdline and `pstree` are located in `browser_initial/`. This time there is only one visible start-up of the label, but the start-up produces 3 renderer; therefore, the renderer number machine cannot be interpreted as “a process per label”.

### 3.2 URL command line loaded

For `https://example.com/` implementation:

```text
$ app_launcher -s AppL __APP_SVC_URI__ https://example.com/
... successfully launched pid = 9098 with debug 0
RC=0

$ aul_test launch AppL __APP_SVC_URI__ https://example.com/
[aul_launch_app test] AppL
... test successful ret = 9098
RC=0

$ aul_test launch AppL \
    __APP_SVC_OPERATION__ http://tizen.org/appcontrol/operation/view \
    __APP_SVC_URI__ https://example.com/
... test successful ret = 9098
RC=0

$ aul_test open_content https://example.com/
... test successful ret = 0
RC=0
```

All four orders only prove AUL The request is successful. PID, Same zygote Same as  3  individual renderer. dlog No, I don’t.  `example.com`  `StartJob` ,  `DidFinishLoad`  or a title record. The web request that appears in the log is only for Chromium - My own. Google update/checkin/safebrowsing and  `ERR_NAME_NOT_RESOLVED`  Failed.

**URL Autoload determination: FAIL (unverified page loading)**. Return code 0 does not add success evidence as page. For the full text, see `browser_url_attempts.txt` and `browser_after_60s/dlog_filtered.txt`.

### 3.3 Memory Distribution

The unit is MiB, which is `Private_Dirty`. The classification calibration corresponds to the existing `reclaim_probe`.

|Time/PID|Role| glibc-heap | other-anon | file-backed |General PD|
|---|---|---:|---:|---:|---:|
|After Startup 9098| browser main | 18.426 | 8.992 | 10.039 | 37.457 |
|After Startup 9120| zygote | 0.219 | 0.215 | 0.191 | 0.625 |
|After Startup 9166| renderer | 1.898 | 2.133 | 0.520 | 4.551 |
|After Startup 9167| renderer | 4.477 | 19.273 | 0.688 | 24.438 |
|After Startup 9194| renderer | 1.848 | 1.316 | 0.461 | 3.625 |
|** Total after start-up**|5 Processes| **26.867** | **31.930** | **11.898** | **70.695** |
|** Total after additional 60 s**|Same 5 processes| **27.023** | **27.375** | **11.629** | **66.027** |

glibc-heap accounts for 38.00% of the aggregate PD; additional 60 s accounts for 40.93 %. glibc-heap has visible mass, but is not an absolute majority of process groups. This round does not present this blank/initial page data as a “page loaded” image because the URL page is unverified.

### 3.4 Front desk survival

The browser is launched at 12:12:29 KST; 12:13:43 and 12:14:43 are the same PID 9098 and `RESUMED`, all 5 processes still exist. Additional 60 s observation: **PASS, not system terminated**. This round has no reason for the browser termination to file; dlog is not available for LMK/OOM/fatal.

Check and execute `app_launcher -t AppL`, return 0, then `not running`.

## 4. Video-playing survey

### 4.1 medium and UI app-control

`lsblk` Confirms that the U-disk `/dev/sda1` is mounted on `/opt/media/USBDriveA1`. Read-only columns found:

```text
-r--r--r--  4102390  Argentina.mp4
-rw-rw-rw- 59938456  64687_VID_BM_MM_h265_fhd_seamless.mp4
```

This round does not contain a U-disk. `aul_test get_mime_file` identifies `Argentina.mp4` as `video/mp4`, but `get_default_app` returns `(null)`. The application list does not have a video player appid, so there is no implementable `app_launcher -s <video-appid>` target.

```text
$ aul_test open_file /opt/media/USBDriveA1/Argentina.mp4
... test successful ret = 0
$ aul_test open_content /opt/media/USBDriveA1/Argentina.mp4
... test successful ret = 0
$ aul_test open_content file:///opt/media/USBDriveA1/Argentina.mp4
... test successful ret = 0
```

After three calls `app_launcher -S` does not add an apid, process scans do not add a player. **UI Play app-control determines: FAIL**; successful returns only represent accepted requests.

### 4.2 available as an alternative player

Command detection:

|Tools|Status|
|---|---|
| `gst-launch-1.0` |Existence|
| `player_test` |Existence|
| `player_audio_test` / `player_es_push_test` |Existence|
| `gst-play-1.0` |Missing|
| `mediaplayer` |Missing|

`player_test`  Directly from Normal sdb shell Report on startup  `failed to connect display, err -12` .Re-enabled Front Office  `<USER>`  Session  `WAYLAND_DISPLAY=wayland-0` ,  `XDG_RUNTIME_DIR=/run/user/5001` ,  `ELM_ENGINE=wayland_egl`  , you can create windows and complete the platform player Process:

```text
*** input mediapath.
1. After player_create() - Current State : 1
change surface type to OVERLAY
[Player_Test] video_changed_cb!!!! 720 x 480, 30, 0
After player_prepare() - Current State : 2
player_start returned [0]
player_stop returned [0]
After player_unprepare() - Current State : 1
```

Full, remnant input stream and output can be found in `video_player_test/transcript.txt`. Therefore ** command-driven play of the panel test tool: PASS**, but it is not a product player appid.

Validation of GStreamer path:

```text
gst-launch-1.0 -e playbin \
  uri=file:///opt/media/USBDriveA1/64687_VID_BM_MM_h265_fhd_seamless.mp4 \
  video-sink='fakesink sync=true' audio-sink='fakesink sync=true'

Pipeline is PREROLLED ...
Setting pipeline to PLAYING ...
Got EOS from element "playbin0".
Execution ended after 0:00:15.109185417
Setting pipeline to NULL ...
Freeing pipeline ...
```

This path completes the re-use/decode and runs by the media clock, but does not represent the UI display path using fakesink.

### 4.3 Image before/mind/after stop

Unit MiB `Private_Dirty`.

|Path/time| PID | glibc-heap | other-anon | file-backed |General PD|Status|
|---|---:|---:|---:|---:|---:|---|
|`player_test` created and played before| 10877 | 0.313 | 0.207 | 1.582 | 2.102 | player state 1 |
|`player_test` playing| 10877 | 0.313 | 0.227 | 1.582 | 2.121 | `player_start returned [0]` |
|`player_test` stop after| 10877 | 0.313 | 0.227 | 1.582 | 2.121 | `player_stop returned [0]` |
|`media-server` Before playing| 443 | 0.656 | 0.480 | 1.047 | 2.184 |Permanent|
|`media-server` playing| 443 | 0.656 | 0.480 | 1.047 | 2.184 |Permanent|
|`media-server` stop after| 443 | 0.656 | 0.480 | 1.047 | 2.184 |Permanent|
|Gstreamer decoded| 10553 | 8.465 | 84.273 | 0.750 | 93.488 | playbin PLAYING |
|After GStreamer EOS|does not exist| n/a | n/a | n/a | 0 retained |Quit Normal|

Platform  `player_test`  glibc-heap At three.  0.313 MiB , other-anon Growth only  0.020 MiB .  `media-server`  Three dots by field.  `/proc/<pid>/smaps`  The data only confirms that the play buffer is not reflected in both processes glibc-heap The uncounted portion of the private dirty page cannot be further asserted on the sole basis of the current round of data as DMA-buf.

84.273 MiB (90.14% total PD) is playing the GStreamer decoder process, which falls on either-anon, glibc-head as 8.465 MiB (9.05%). The process EOS exits without leaving behind a stopover status for its call trim.

** Decoded between buffer zones: ** The observed mass user growth is at `other-anon`, not glibc-heap; the platform player path does not show a substantial increase in the three types of PD in the imaged process.

## 5. Enter automation capability

Device nodes exist: `/dev/input/event0..3`, `/dev/input/mice`, and root-only `/dev/uinput`. However, no ready input injection commands are available in the mirror:

|Path|Result|
|---|---|
| `evtest` | MISSING |
| `sdb-shell-input` | MISSING |
| `uinput-tool` | MISSING |
| `input` |MISSING; `sdb shell input --help` Original `/bin/sh: input: command not found`|
| `xdotool` / `wtype` / `ydotool` |Filename scan failed.|
| `efl_util` | MISSING |
|Ecore/ Evas Input Test Tool|Filename scan failed; image conversion tool only `ecore_evas_convert`|
|sdb own input sub-command|`sdb help` list only generic `shell`, no input/key/event sub-command|
| `efl_debug` |Exists, but connection debug daemon failed; not a validated input entry|

**Input automated determination: There is no ready-to-use input injection tool.** The existence of `/dev/uinput` only confirms the existence of a kernel node, and no new input procedures have been prepared or injected into this round.

## 6. Feasibility determination

|Candidates|Automatedly driven|Whether glibc stacks are memory subjects|Fit as L6 complementary target|Blocking the facts.|
|---|---|---|---|---|
|Chromium Browser `AppL`|** No.**: Autostart/stop, but URL loading is not confirmed and no injection tool is entered|** No: ** No: Process group glibc-heap 38.00 % (60 s after 40.93 %); visible but not more than half|** No (current environment)**|Unable to manufacture and validate the "Specifically distributed " phase; only initial page portraits are available for this round|
|Hide WebView `AppK`|** No.**|No portrait|** No.**|Start parameters as abnormal URLs; termination request ANR appears and cleared by AMD status 9|
| Gallery UG `attach-panel-gallery` |** No.**|No portrait|** No.**|No app-control entries; 5 s exit after independent startup|
|Product UI Video Player|** No.**| n/a |** No**|Mirrors without video player appid/default app; `aul_test open_*` not started|
|Platform `player_test`|** Yes**: screate/preparate/play/stop|** No: ** glibc-heap only 0.313 MiB, no growth before and after play|** No**|No mass glibc stacks formed for L6 recovery|
| GStreamer `gst-launch-1.0` |** Yes**|** No.**: playing 90.14 % Total PD in other-anon, 9.05 % in glibc-heap|** No**|EOS post-process exit, no post-stop trim hour; and not glibc-heap|

This table answers only whether the candidate for this round has a recyclable driver and glibc function, and does not include `malloc_trim` retrometry or go-live judgement.

## 7.

- The `app_launcher -t` that hides WebView `AppK` returns `-6`; the `aul_test terminate_app_async` returns 0 but AMD records `Application is Not Responding` after the expiry of time, and the final process is status 9. The candidate is marked as not available and has not continued to search.
- First unmounted temporary  `/root`  tmpfs Back  `target is busy` .We’ve got a trail to the ship. PID  11832   `aul_test terminate_app_async AppK`  Still by  `/root`  is cwd. Unmounted after aborting the search order.
- dmesg does not add LMK, OOM, billed project, segfault or fatal signature at the end of the wheel; only `oom_control is deprecated` and existing `oom_adj is deprecated` tips are available.
- End-of-service validation: three activated appids are `not running`; `chrome_tizen`, `efl_webview_app`, `efl_webprocess`, `player_test`, `gst-launch-1.0` all absent; `ROOT_TMPFS_ABSENT`, `PROBE_ABSENT`.

## 8. Original evidence

Original directory: `board_results/l6_target_feasibility_20260807/`

Full list of files and bytes: `manifest.txt`.

- Identity/channel: `identity_and_channel.txt`
- Full application list: `app_launcher_list.txt`
- Command, medium, tool baseline: `baseline_capabilities.txt`
- App/pkg metadata: `candidate_metadata.txt`, `additional_candidate_metadata.txt`
- Browsers: `browser_start.txt`, `browser_initial/`, `browser_url_attempts.txt`, `browser_60s_survival.txt`, `browser_after_60s/`, `browser_cleanup.txt`
- Video app-control: `video_entry_probe.txt`, `video_appcontrol_attempts.txt`
- GStreamer:`video_gst_play.log`, `video_profiles/`
- Platform player: `video_player_test/transcript.txt`, `video_player_test/before_play.txt`, `video_player_test/during_play.txt`, `video_player_test/after_stop.txt`
- Input capability: `input_automation_deep_probe.txt`
- Alteration/recovery: `other_candidate_launches.txt`, `other_candidate_dlog.txt`, `webview_cleanup.txt`, `root_busy_diagnosis.txt`, `final_cleanup.txt`, `final_verification.txt`

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/l6_target_feasibility.md)
