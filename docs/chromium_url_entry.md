> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# Chromium specifies the URL driver path

Status: ** Non-durable driver path available; B 1 app-control bindle path not established, B 2 channel service established**

Date of record: 2026-08-13; root of original evidence: `board_results/chromium_url_entry_20260813/`.

The report records only the facts, derived amounts and feasibility conclusions of the mandate requirements and does not make an online determination.

## 1. Identity and environment

The triple identification door shared with the A line passes through:

```text
kernel=6.12.80-arm-rpi4-v7l
arch=armv7l
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
BUILD_ID=<TEST_IMAGE_B>
glibc-2.40-2.8.armv7l
```

Display-manager complete with PID 2600, active/runing, `NRestarts=3050`; Wayland socket
`/run/wayland-0` exists. Initial AppUIB/ AppUIA PID is 21210/23862. Not on board
`lldb`; B 4 was reviewed without `gdb`.

Chromium package is `chromium-efl-1.1.144-1.armv7l`, Source RPM field is
`chromium-efl-1.1.144-1.src.rpm`; running log report Chromium `144.0.7559.132`.

## 2. B 1: ID app-control key

### 2.1 Static fact

Actual reality is `/usr/share/packages/AppO`. It is registered
`AppK`, exec is `efl_webview_app`, but no statement
App-control operation, uri or mime node.

The results of `strings` are:

- `efl_webview_app` does not have app-control/bundle getter; the matches are EWK's own URI, mime, policy API.
- `AppUIC` and `mini_browser` link app-control library, but no evidence of a string that consumes launch roundle URI was found.
- `libchromium-impl.so` contains generic `app_control_get_extra_data`, `appsvc_get_uri` and others API; this does not prove that demo intry uses them.

|Check the face.| operation | URI | mime/extra data |Facts|
|---|---|---|---|---|
| package manifest |Undeclared|Undeclared|Undeclared|Only ui-application exec/label/privileges|
| `efl_webview_app` strings |Not Seen|♪ I don't see ♪|♪ I don't know ♪|EWK Page Replay Relevant Strings Only|
| `AppUIC` / `mini_browser` strings |No evidence of consumption|No evidence of consumption|No evidence of consumption|Only confirm link app-control related library|
| `libchromium-impl.so` |Universal API|Universal API|Universal API|Library capacity, not demo entry call for evidence|

The accessable Tizen `tizen_src` source snapshot presents the decisive reality:

```text
app.c:435    ewk_set_arguments(argc, argv)
app.c:454    ecore_getopt_parse(...)
app.c: 455-462 The first remaining argv without starting '-' is stdup as start_url
app.c:583    set_url_from_user_input(view, start_url)
```

The entry does not read app-control bookle, so the first position parameter injected into launchpad will be earlier than
`__APP_SVC_URI__` values become URLs.

### 2.2 Dynamic Attempt

Assign URL Both.  `file:///tmp/chromium_url_entry_simple.html` .Table progress= 1  and
DidFinish does not mean that the specified file is finished if the actual URL is token, which is the DNS error page.

|Try| shell exit |Actual `ewk_view_url_set` URL| progress / DidFinish |Specify URL Loading|
|---|---:|---|---|---|
| `app_launcher -s ... __APP_SVC_URI__ URL` | 0 | `http://<LAUNCH_TOKEN>` |1 / Yes|Yes|
| operation/view + URI + text/html | 0 |Same token|1 / Yes|Yes|
|`aul_test launch` Same standard|89; internal tool printing success PID 32601|Same token|1 / Yes|Yes|
| `aul_test open_content FILE` | 0 |No Chromium URL records, no testing process|None|Yes|
| `app_launcher -e ... __APP_SVC_URI__ URL` | 0 |Same token|1 / Yes|Yes|
| `launch_app ... __APP_SVC_URI__ URL` | 0 |Same token|1 / Yes|Yes|

Token path is accompanied by:

```text
[NETWORK ERROR] Failing url : http://<LAUNCH_TOKEN>/
Error code : -105 Error message : net::ERR_NAME_NOT_RESOLVED
```

So B 1 does not find a key combination that `efl_webview_app` will consume. It is not a key spelling problem, but rather a problem.
The demo entry's argv treatment.

## 3. B 2: Launch AppUIC in the official domain

### 3.1 Detection of existing mechanisms

There are `systemd-run`, `runuser` and `launch_app`, there are no `setpriv`, `run-as`
or `smackexec`. No call was made to `chsmack`, and no Smack rules or files were modified.

Only perform identity and `/dev/shm` temporary writing probes:

```text
runuser: failed to establish user credentials: Failure setting user credentials
RUNUSER_EXIT=1

systemd-run --wait --pipe --collect --uid='<USER>' --gid=users ...
uid=5001(<USER>) gid=100(users) ... context="System::Privileged"
attr_current=System::Privileged
shm_write=PASS
Finished with result: success
SYSTEMD_RUN_EXIT=0
```

Test file deleted on the spot, without a transion unit having been executed.

### 3.2 AppUIC specifies URL measurements

Use existing platform service, without unit file:

```text
systemd-run --no-block --collect --unit=chromium-url-entry-AppUIC \
  --uid='<USER>' --gid=users -p SupplementaryGroups=display \
  -E XDG_RUNTIME_DIR=/run/user/5001 -E WAYLAND_DISPLAY=wayland-0 \
  -E HOME=/opt/usr/home/owner \
  /usr/apps/AppK/bin/AppUIC -v -n \
  file:///tmp/chromium_url_entry_simple.html
```

Key language:

```text
ewk_view_url_set ... url: file:///tmp/chromium_url_entry_simple.html
LoadProgressChanged ... progress : 0.1
DidFinishLoad
LoadProgressChanged ... progress : 1
```

Process Facts: Main Process PID 1345, Renderer PID 1376, all UID 5001, GID 100,
`CapEff=0`, `attr_current=System::Privileged`; renderer `NoNewPrivs=1`. unit
active, After Stop  `could not be found` , That means he didn’t stay. persistent/transient unit.

**B 2  Decision: Available designations URL Driver Path.** This decision only covers the current RPI 4  Test mirrors
The existing `systemd-run` + `System::Privileged` implementation area does not extrapolate product mirrors or login access models.

## 4. B 3: demo app change cost (static assessment)

B 2 has been successful and therefore B 3 has not been implemented. Only host static assessment was performed while waiting on A line:

- Official `tizen_src` repository accessible; source snapshots obtained are 75 MiB, SHA-256
  `ebd1b85791addad8ad9d40e9790b4fd614ac43aea4e597c08990b7a3127364d4`.
- SRPM URLs that correspond exactly to the plate are accessible, but the Content-Length is
  7,226,509,561 byte; not downloaded, not constructed, not signed, not installed.
- Code changes for `efl_webview_app/app.c` limited to start-up parameter/bundle consumption: only the first currently selected
  No application-control Lifecycle handler found in the source-code snapshot.
- The Tizen app Lifecycle block of `AppUIC/main.cc:290-310` is closed by `TIZEN_APP` condition;
  `AppUIC/BUILD.gn:34-38` also commented on the define and stated that it was required.

So the code change itself is a local entry process, and complete delivery still requires the construction, construction, construction, construction and operation of the Chromium-EFL large SRPM
Since B 2 has provided ready-made paths, no unquantified hourly estimate of working hours is available for this round.

## 5. B 4: re-page to about:blank Quick Verify

### 5.1 phase evidence

Generate 12,000 DOM node and 32 512 x 512 canvas, bitle
`Chromium URL Entry Heavy Probe`, 20 s is followed by `location.href="about:blank"`.

```text
ewk_view_url_set ... file:///tmp/chromium_url_entry_heavy.html
Set title: Chromium URL Entry Heavy Probe
DidFinishLoad
LoadProgressChanged ... progress : 1

Set location to url[about:blank]
Set title: about:blank
DidFinishLoad
LoadProgressChanged ... progress : 1
```

This also validates the actual resolution of the specified heavy page and `about:blank` release actions actually occur.

### 5.2, two dots.

Classification value Private_Dirty, in KiB:

|Process|Phase| glibc-heap | other-anon | file-backed | total PD |
|---|---|---:|---:|---:|---:|
|Main Process PID 2376| heavy | 11,144 | 5,676 | 9,608 | 26,428 |
|Main Process PID 2376| blank + 10 s | 11,144 | 5,712 | 9,600 | 26,456 |
| renderer PID 2419 | heavy | 2,348 | 78,632 | 472 | 81,452 |
| renderer PID 2419 | blank + 10 s | 2,444 | 53,576 | 472 | 56,492 |

Navigation Post-Variance: main process glibc-heap `0 KiB`, renderer glibc-heap `+96 KiB`;
Another-anon `-25,056 KiB`. The visible PD release from this page load is occurring at the ender
Other-anon, not glibc-heap.

### 5.3 malloc_info Limit

The board does not exist for `lldb`, `gdb`, and AppUIC does not export external `malloc_info`. This task
T 1 / T 2 malloc_info, M 7 state
`NOT_COLLECTED_NO_INJECTION_INTERFACE`; M 7 cannot be replaced by PD changes alone.

## 6. Conclusions, restrictions and rehabilitation of the scene

1. B 1 is not available for key: all book combinations are loaded token instead of URI.
2. The chansient `systemd-run` path for B 2 can be driven by position parameters AppUIC, specify local pages and
   Follow-up `about:blank` has actual URL and DidFinish/process=1.
3. B 4 has proven content loading/release phase to be tectonic; renderer PD drops on this heavy page are mainly
   Other-anon. M 7 has not been validated due to the lack of non-persistent collection interface.
4. All Chromium testing processes have been closed; three tests are non-existent.
5. `/root/chromium_url_entry` and two `/tmp/chromium_url_entry_*.html` have been deleted.
6. Final display-manager PID 2600, `NRestarts=3050`, Appuib/ AppUIA PID
   21210/23862 is still in; dmesg does not match OOM/LMK/fatal.

## 7. Original list of documents

- Common identity environment: `board_results/l6_applicability_curve_20260813/stage1/shared_environment.txt`
- B 1 human/help/strings/RPM: `board_results/chromium_url_entry_20260813/b1_static/`
- B 1 Six Dynamic Attempts: `board_results/chromium_url_entry_20260813/dynamic/<attempt>/`
- B 2 Field Probe: `dynamic/b2_domain_probe/`
- B2 AppUIC:`board_results/chromium_url_entry_20260813/b2_AppUIC/`
- B 3 Source code and warehouse evidence: `board_results/chromium_url_entry_20260813/b3_source/`
- B 4 Heavy Page, Log and Image: `board_results/chromium_url_entry_20260813/b4_phase/`
- Run scripts and tests HTML: `board_results/chromium_url_entry_20260813/run_*.sh`,
  `chromium_url_entry_*.html`
- Final clean-up: `board_results/chromium_url_entry_20260813/final/l6_combined_cleanup_evidence.txt`,
  `final/l6_final_verify_exact.txt`

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/chromium_url_entry.md)
