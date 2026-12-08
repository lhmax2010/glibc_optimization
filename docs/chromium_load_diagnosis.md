> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# Chromium Page Loading Diagnosis

- Date: 2026-08-13
- Board: RPI 4 Test Board `<TEST_BOARD_IP>:26101`
- Channel: `<USER_HOME>/tizen-studio/tools/sdb -s <TEST_BOARD_IP>:26101`
- Range: diagnostic only; no package installed, no permanent configuration modified, no service restart, no L 6/trim measurement
- Chromium Package: `chromium-efl-1.1.144-1.armv7l`, Operational Log Report Chromium `144.0.7559.132`
- Original evidence: `board_results/chromium_load_diagnosis_20260813/`
- Publicly archived description: the original original complete is kept locally only in the host and is available as requested; the following documents are not referenced in links.

## 1. Identity and environment

The ID script implements the three-fold assertion of the kernel, architecture and product mirrors in the contract, with the exit code 0:

```text
IDENTITY_OK
Linux localhost 6.12.80-arm-rpi4-v7l ... armv7l GNU/Linux
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
BUILD_ID=<TEST_IMAGE_B>
glibc-2.40-2.8.armv7l
uid=0(root) ... context="User::Shell"
```

Evidence: `identity_environment.txt`.

|Environment item|Actual|
|---|---|
| `display-manager` |`active/running`, MainPID `2600`, full `NRestarts=3050`|
| Wayland |`/run/wayland-0` exists; `/run/user/5001/wayland-0 -> /run/wayland-0`|
| HDMI | `HDMI-A-1=disconnected`, `HDMI-A-2=disconnected` |
| EGL/GLES |`libEGL.so.1.5`, `libGLESv2.so.2.0` installed, `ldd` no `not found`|
|Chromium entrance|`AppUIC`, `efl_webview_app` and `mini_browser` are all in `/usr/apps/AppK/bin/`|

Evidence of environment and dynamic links: `stage0/`, `binaries_ldd.txt`.

## 2. Q 2 Layer result

Each layer is run by an independent `AppUIC -v -n <URL>` process and captures the complete `dlogutil -v time '*:V'`. Original direct startup of the unmanned environment variable is exactly the way you called it.

|Layer|Request| `ewk_view_url_set` | LoadProgress |First error/result|
|---|---|---|---|---|
| L1 | `about:blank` |`view: 0`, URL accepts|No echo|`XDG_RUNTIME_DIR is invalid or not set`, followed by `EGL_NOT_INITIALIZED`|
| L2 | `data:text/html,...` |wrapper to `http://data:text/html,...`, `view: 0`|No echo|Same L 1; no effective `data:` navigation is formed on the floor|
| L3 |Very simple `/tmp` file|`view: 0`, URL accepts|No echo|Same L 1|
| L4 |A small number of DOM files|`view: 0`, URL accepts|No echo|Same L 1|
| L5 |Heavy File|`view: 0`, URL accepts|No echo|Same as L 1; no page tags appear|

** The first tier of failure is L 1 `about:blank`.** The original shell started before content, file I/O and the network, and was unable to build an effective EWK view because of the lack of Wayland Runtime environment. Thus, the failure of L 3-L 5 cannot be attributed to the complexity of the page.

Original log by layer: `L1/`, `L2/`, `L3/`, `L4/`, `L5/`.

### 2.1 XDG Contrast Second Card

Only temporary settings for processes:

```sh
XDG_RUNTIME_DIR=/run/user/5001 WAYLAND_DISPLAY=wayland-0 AppUIC -v -n <URL>
```

Then L 1 and L 3 create a non-zero view and begin navigation and reach `LoadProgress=0.1`, but renderer then failed because `/dev/shm` failed to write FATAL:

```text
ewk_view_url_set ... view: 0x..., url: about:blank
LoadProgressChanged ... progress : 0.1
Creating shared memory in /dev/shm/.org.chromium.Chromium.* failed: Permission denied (13)
Unable to access(W_OK|X_OK) /dev/shm: Permission denied (13)
FATAL ... Try 'sudo chmod 1777 /dev/shm' to fix.
```

Evidence: `L1_xdg/dlog_full.txt`, `L3_xdg/dlog_full.txt`. This contrasts accurately with the historical "Clinded in 0.1".

## 3. Q 1 Key Timeline

For example, L 1, the time of the plate is `+0900`:

|Time|Events|
|---|---|
| 22:02:40.065 |Original startup call `ewk_init`|
| 22:02:40.068 |Wayland, `XDG_RUNTIME_DIR is invalid or not set`.|
| 22:02:40.493 | `eglInitialize Default failed: EGL_NOT_INITIALIZED` |
| 22:02:40.528 |`ewk_view_url_set(view: 0, about:blank)`; no progress return thereafter|
| 22:07:00.977 |XDG Contrast: `ewk_view_url_set(view: 0x80004995, about:blank)`|
| 22:07:01.037 | `LoadProgressChanged: 0.1` |
| 22:07:01.038 | `DidStartNavigation` |
| 22:07:01.145 |REDER PID 9216 Create `/dev/shm` object rejected|
| 22:07:01.183 |renderer FATAL; no `DidFinishLoad` or progress growth in capture window|

The same renderer PID 9216 in T 02 / T 07 / T 12 / T 17 / T 22 / T 27 has been in `R` and has not been reconstructed repeatedly; it is not a healthy rendering, but FATAL has not been able to exit in time and finally shut down with the father process. Evidence: `process_timeline.txt`.

## 4. Q 3 Permissions and Sandboxes

### 4.1 page file is not the first permission card point

|Documentation|Unix Permissions| Smack label |XDG Contrast Results|
|---|---|---|---|
| `/tmp/chromium_diag_l3.html` | `0777 root:root` | `System` |After 0.1, `/dev/shm` FATAL|
| `/opt/usr/home/owner/chromium_diag_l3.html` | `0777 root:root` | `User::Shell` |0.1 followed by the same `/dev/shm` FATAL|

Change the file directory and label did not change the error. Evidence: `file_permissions.txt`, `L3home_xdg/`. No `getfattr` on board, Smack label obtained by `ls -Z`.

### 4.2   `/dev/shm`  Unix Permissions Correct, Smack Insufficient write permissions

```text
/dev/shm: drwxrwxrwt root root System::Run
mount: tmpfs (rw,nosuid,nodev,noexec)
capacity: 1.9G, used 252K
User::Shell System::Run rxl
User::Pkg::AppK System::Run rwxat
```

And so... Chromium in log  `chmod 1777`  Common hints are not applicable to this board: the directory is already available  1777 .The main process to be directly started is UID  0 ,  `User::Shell`  And keep all of them. capabilities. It creates test files.renderer Still UID  0 / `User::Shell` , But...  `CapEff=0` ,  `NoNewPrivs=1` , I can’t borrow it. capability Over. Smack, and  `User::Shell -> System::Run`  No rules.  `w` .

Renderer command line contains `--no-sandbox`, `Seccomp=0`; Chromium Sandbox refused in the log. The actual refusal here is Smack/MAC access `/dev/shm`, not Chromium secccomp Sandbox.

Evidence: `shm_smack.txt`, `smack_rules_probe.txt`, `smack_and_l5.txt`, `process_security.txt`.

## 5. Q 4 Rendering and Synth

|Inspection|Result|
|---|---|
|Enderer Survive/ Restart|XDG contrast to create 1 renderer; catch period does not change PID but does not advance after `/dev/shm` FATL|
|EGL/GPU Map|Main process map `libEGL.so.1.5`, `libGLESv2.so.2.0`, `libdrm`, `libtbm`, Wayland EGL; renderer map Wayland EGL, DRM, TBM|
| HDMI disconnected |Not a decisive card; completing XDG after EGL failed to initialize and creating 1920 x 1079 Wayland history|
| `AppUIC --help` |Only exposure of wrapper options such as inspect/ gui-level/help|
| `--disable-gpu` |`AppUIC: unrecognized option '--disable-gpu'`; then went to 0.1 and died from `/dev/shm`|
| `--headless` |wrapper refused; result is as above|
| `--use-gl=swiftshader` |wrapper refused; result is as above|

`libchromium-impl.so` does have `disable-gpu`, `headless`, `use-gl`, SwiftShader strings, but AppUIC wrapper does not transmit parameters for this round and cannot be identified with internal strings to support these switches.

Evidence: `L1_xdg/maps_gpu_9166_T07.txt`, `switches/`, `impl_switches.txt`.

## 6 . Q 5 Alternative entrance

|Access.|Request/actual URL|Progress|Result|
|---|---|---|---|
|`efl_webview_app file:///tmp/L3` Runs directly|L 3 URL actually requested| 0.1 |Same `/dev/shm` FATL as AppUIC|
|`mini_browser` Runs directly|Fixed `http://www.google.com/`| 0.1 |`ERR_NAME_NOT_RESOLVED`, followed by `/dev/shm` FATAL; not reached 1.0|
| `app_launcher -s AppK __APP_SVC_URI__ <L3>` |**Practised as ** `http://` + launchpad 's first token| 0.1 -> 0.7 -> 1.0 |`DidFinishLoad`, but not the requested L3 page|
|Idem request L 5|** Actual remains** launchpad| 0.1 -> 0.8 -> 1.0 |`DidFinishLoad`, no L5 page tag|

The app process contrasts with UID 5001, Smack label is `User::Pkg::AppK`, render capabilities remain 0; the domain has `rwxat` for `System::Run` and therefore does not have a `/dev/shm` error. This proves that under the HDMI status, Chromium renderer and synthesis paths can advance to `DidFinishLoad` and also validate the Smack attribution.

But...  `efl_webview_app`  Will launchpad First position parameter injected  `<LAUNCH_TOKEN>`  Consider it URL, No consumption  `__APP_SVC_URI__`  bundle.So, there’s a lot of money in the bank. appid The entrance cannot be used as a specified page drive. `app_launcher -t`  That’s right. demo app Back  `Failed to terminate ... (-6)` , This round will only follow that test. PID Send  `SIGTERM` , Process and subprocess exit.

Evidence: `direct_efl/`, `direct_mini/`, `app_efl/`, `app_efl_heavy/`.

## 7. Conclusions and directions for resolution

** The card point is in the context of the startup before the content is loaded, not the heady page itself.** There are two serial problems running AppUIC directly from root/sdb shell:

1. Shell does not have `XDG_RUNTIME_DIR`, resulting in the initialization of Wayland/EGL, EWK view being 0.
2. Temporary Completion XDG after, renderer Here.  `User::Shell`  and zero capability Run, Smack It’s not allowed.  `System::Run`  Marked  `/dev/shm` , So all the irrelevants are in the navigation.  0.1  FATAL.

The proposed course of solution is limited to the following diagnostic findings and is not implemented during the current round:

- `/dev/shm` Unix Mode should not be modified; it is 1777. The test entry should be run through the registered context to get the correct Wayland environment and `User::Pkg::AppK` Smack domain.
- An entry is needed to correct app-control URI** in this application. You can modify/replace the current demo entry parameter processing, or provide a registered and signed diagnosis wrapper; the existing `efl_webview_app` appid path is misreading launchpad token.
- No need to solve physics HDMI: The correct application domain is set up at HDMI dichotomy and completes a navigation.
- GPU/headless switches are not the current first fix; AppUIC wrapper currently rejects these switches, and `/dev/shm` Smack was the earliest certainty failure after XDG amendment.

## 8. Failed, restricted and restored site

- L 2 has been rewritten by AppUIC wrapper as `http://data:...` and therefore cannot be used as a valid data-scheme test; L 1 has independently proved that the failure occurred before the file/network.
- `mini_browser` encountered both DNS `ERR_NAME_NOT_RESOLVED` and `/dev/shm` FATAL and could not judge the capacity of normal web pages from this round.
- App framework `DidFinishLoad` corresponds to the error page of launchpad token URL, not L 3 / L 5; the report does not embed it as a page loaded successfully.
- No changes have been made to the Smack rules, `/dev/shm` privileges or any durable environment. No restorative operations such as "Temporary Switching Smack Label" have been tested.
- The original `dlog` contained a small amount of `SDBD_TRACE` of its own command, and the time lines listed in the conclusions excluded these self-noises.

After clearance:

```text
NO_PROCESS:AppUIC
NO_PROCESS:efl_webview_app
NO_PROCESS:mini_browser
NO_PROCESS:efl_webprocess
REMOTE_WORKDIR_REMOVED
display-manager: active, MainPID=2600, NRestarts=3050
AppUIB/AppUIA: running
```

Evidence: `cleanup_and_health.txt`, `final_verify.txt`.

## 9. Original list of documents

Original directory consists of 526 files, approximately 120 MiB:

- Identity/environment: `stage0/`
- Packages, entrances, pre-checks: `prescreen/`
- L 1 -L 5 vs. XDG/ Catalogue: `layers/`
- Complete `dlog` per layer, process time line, renderer security/maps: above-mentioned layer subdirectories
- Smack and `/dev/shm`: `security/`, `permissions/`
- GPU/headless/software switch: `switches/`
- host side ELF string and map evidence: `rendering/`
- Alternative entrance: `entries/`
- Collect script and test HTML: `scripts/`
- Clean-up and final health check: `cleanup/`

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/chromium_load_diagnosis.md)
