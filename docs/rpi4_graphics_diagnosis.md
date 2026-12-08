> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# RPI 4 Graphical environment diagnosis

- Date collected: 2026-08-12 (Asia/Shanghai)
- Target: `<TEST_BOARD_IP>:26101`
- Channel: `<USER_HOME>/tizen-studio/tools/sdb -s <TEST_BOARD_IP>:26101`
- Scope: Read-only query; no RPM installed/downloaded, no configuration modified, no service restarted, no temporary file written on board.
- Original evidence catalogue: `board_results/rpi4_graphics_diagnosis_20260812/`
- Publicly archived description: the original original complete is kept locally only in the host and is available as requested; the following documents are not referenced in links.

## 1 . Identity gate

Enforcement door:

```sh
kernel=$(uname -r)
case "$kernel" in *rpi4*) ;; *) exit 97;; esac
if grep -qi '<PRODUCT_IMAGE>' /etc/os-release; then exit 98; fi
```

Result: `IDENTITY_OK`.

```text
Linux localhost 6.12.80-arm-rpi4-v7l ... armv7l GNU/Linux
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
BUILD_ID=<TEST_IMAGE_B>
uid=0(root) ... groups=44(video),201(display),...
```

Evidence: `identity.txt`. Identification door passed and confirmed that it was not `<PRODUCT_IMAGE>` board.

## 2. Missing libraries and packages

### 2.1 `ldd` Full list of missing

Command:

```sh
ldd /usr/bin/enlightenment
ldd /usr/apps/AppQ/bin/runner
```

|Objective|Missing SONAME|Result|
|---|---|---|
| `/usr/bin/enlightenment` | `libEGL.so.1`, `libGLESv2.so.2` |Both. `not found`.|
| `/usr/apps/AppQ/bin/runner` | `libEGL.so.1`, `libGLESv2.so.2` |Both `not found`; appears in the runner's dependency package|

Except for these two SONAMEs, two `ldd` outputs have no other `not found`. For the full text, see `ldd_full.txt`.

For both missing libraries:

```sh
find / -name 'libEGL.so*' 2>/dev/null
find / -name 'libGLESv2.so*' 2>/dev/null
```

Both queries were inconclusive and were really missing, not the existing files did not enter the `ld.so` path. Only `libtpl-egl.so.1`, `libwayland-egl.so.1`, etc., are on the board adjacent to the ABI but cannot replace it. Evidence: `library_search.txt`.

`rpm -V enlightenment` also reports directly:

```text
Unsatisfied dependencies for enlightenment-0.20.0-tz11_2.26.0.armv7l:
    libEGL.so.1 is needed ...
    libGLESv2.so.2 is needed ...
```

Evidence: `target_rpm_requirements.txt`. The missing license/preload file in this document is not related to the failure of this dynamic link, but the original text has been retained.

### Status of the graphic package on 2.2

Filter command:

```sh
rpm -qa | grep -Ei 'mesa|egl|gles|drm|coregl|gl$|vulkan|wayland'
```

The full hit was as follows:

```text
ServiceV-mod-wayland-core-1.81.6-1.armv7l
building-blocks-sub1-domain_HALAPI-Drm-11.0.0-0.armv7l
building-blocks-sub2-domain_API-UI-Tizen_Core_Wayland-11.0.0-0.armv7l
hal-api-drm-1.0.5-1.armv7l
libdrm-2.4.131-1.3.armv7l
libtpl-egl-1.13.2-0.armv7l
libwayland-client-1.23.1-0.armv7l
libwayland-cursor-1.23.1-0.armv7l
libwayland-egl-1.23.1-0.armv7l
libwayland-egl-tizen-1.1.1-0.armv7l
libwayland-extension-client-1.3.82-0.armv7l
libwayland-extension-server-1.3.82-0.armv7l
libwayland-server-1.23.1-0.armv7l
libwayland-tbm-client-0.9.0-0.armv7l
libwayland-tbm-server-0.9.0-0.armv7l
```

Neither `coregl` nor `mesa` have been installed. Full filtering and related EFL/ TBM packages can be found in `rpm_graphics.txt`.

### 2.3 Official repository

The query is for two repositorys configured for workspace [`config/gbs.conf`](../config/gbs.conf):

```text
Tizen-Base/reference/repos/standard/packages/
Tizen-Unified/reference/repos/standard/packages/
```

Only `repomd.xml`, `primary.xml.gz` and `filelists.xml.gz` metadata were obtained, and no RPMs were obtained. Both SONAMEs have two data, but the file drops and duties are different:

|Package|Version|The actual file path|Board Status|Direct Dependency Status|
|---|---:|---|---|---|
| `coregl` | `0.4.0-0.armv7l` | `/usr/lib/libEGL.so.1`, `/usr/lib/libGLESv2.so.2` |Not installed|All direct capability is satisfied by bash/ glibc/ libdlog/ libgcc/ libtpl-egl on the current panel|
| `mesa` | `24.3.4-0.armv7l` |`/hal/lib/driver/libEGL.so.1`, `/hal/lib/driver/libGLESv2.so.2`, in addition to Gallum, Broadcom Vulkan, GBM driver|not installed; `/hal/lib/driver` and `/hal/lib/gbm` are empty|All direct capability is satisfied by glibc/libdlog/libdrm/libext/ libgcc/ libstdc++/libtbm/ libtpl-egl/trace/libssystemd/Wayland/zlib on the current board|

The `/usr/lib` file of `coregl` is directly filled with the `ldd` gap; `mesa` is in the HAL driver directory and is a VC 4 / V 3D backend candidate and cannot be matched with the current `/usr/lib` ABI by the installation of `mesa` alone.

The metadata evidence: `provider_dependency_summary.txt`, `rpi4_display_chain.txt`, `unified_filelists.xml.gz`. For comparison on board, see `coregl_board_requirements.txt` and `mesa_board_requirements.txt`.

### 2.4 Mirror Package Incomplete

Installed on board:

```text
building-blocks-sub2-Preset_boards-COMMON-Display-11.0.0-0.armv7l
```

However, the package states that it relies on `coregl`, `rpm -V` explicitly reporting `coregl` not satisfied. On the other hand, RPI 4 from the official warehouse shows that the backend package is not installed:

```text
building-blocks-sub2-Preset_boards-RPI4_HAL_Backend-Display-11.0.0-0.armv7l
  -> hal-backend-tbm-vc4-3.2.1-1.armv7l
  -> hal-backend-tdm-vc4-2.2.2-0.armv7l
  -> mesa-24.3.4-0.armv7l
```

There are `/hal/lib/libhal-backend-{tbm,tdm}-vc4.so*` files on the board, but `rpm -qf` shows no RPM owner; two back RPMs are not installed. Evidence: `image_composition_state.txt`, `display_building_blocks.txt`.

## 3. GPU, DRM and display connection

|Item|The facts.|
|---|---|
|Board|`Raspberry Pi 4 Model B Rev 1.5`, DT compatible for `raspberrypi,4-model-b`, `brcm,bcm2711`|
|DRM Node|`/dev/dri/card0`, `/dev/dri/card1`, `/dev/dri/renderD128` exists|
|KMS/Show Drive|`card0`  sysfs driver is  `vc4-drm` , DRM name is  `vc4`|
|3 D driver|`card1` and ysfs diver for `renderD128` are `v3d` and DRM name is `v3d`|
|Current DRM client|Two client tables with headers and no user-state for open devices|
| HDMI |`HDMI-A-1=disconnected`, `HDMI-A-2=disconnected`; currently no monitor connection|
| kernel log | `dmesg | grep -iE 'vc4|v3d|drm|gpu'` . ` / proc/modules ' is not matched. The kernel configuration is not readable, so it is not possible to distinguish between the built-in and the module; sysfsdiver binding and the device node to prove that the driver is currently bound and created.|

Evidence: `hardware_drm.txt`, `hardware_detail.txt`.

The conclusions are limited to hardware-side facts: the GPU/DRM node is bound to VC 4 / V 3D; “No GPU” is not valid. There are currently both HDMI unconnected and user-type EGL/Mesa packages missing two separate facts.

## 4. Compositor Status & Expectation Environment

### 4.1 Run state

|Item|Status|
|---|---|
| `display-manager.service` |`activating (auto-restart)`; `ExecStart=/usr/bin/enlightenment` exits, `status=127` per approximately 10 s; `NRestarts=1689` at sampling|
| `display-manager-monitor.service` |Activate, run `/usr/bin/enlightenment_mon.sh`|
| `enlightenment.service` |does not exist; unit is `display-manager.service`|
| `weston.service` / `weston` |unit does not exist, nor does the command exist|
| Wayland socket |`/run/wayland-0` does not exist; only suspended soft links for `/run/user/5001/wayland-0 -> /run/wayland-0`|

State: `compositor_status.txt`, `display_manager_journal.txt`. `journalctl` records only 127, with no printout for SONAME; missing SONAME is not dependent on independent confirmation by `ldd` and RPM of the same ELF.

### 4.2 Start-up approach and environment

unit is `/usr/lib/systemd/system/display-manager.service`, no drop-in:

```ini
[Service]
Type=notify
EnvironmentFile=/etc/sysconfig/enlightenment
ExecStartPre=-/usr/bin/keymap_update.sh
ExecStart=/usr/bin/enlightenment
ExecStartPost=/usr/bin/bash -c "/usr/bin/touch $XDG_RUNTIME_DIR/.wm_ready; echo $MAINPID > $XDG_RUNTIME_DIR/enlightenment.pid"
Restart=always
RestartSec=10
```

Key environment:

```text
E_CONF_PROFILE=tizen-common
XDG_RUNTIME_DIR=/run
XDG_CACHE_HOME=/run
XDG_DATA_DIRS=/usr/local/share:/hal/share
ECORE_DRM_TTY=/dev/tty1
ECORE_DRM_DEVICE_USER_HANDLER=1
ECORE_EVAS_FORCE_SYNC_RENDER=1
ECTOR_BACKEND=default
TBM_DISPLAY_SERVER=1
HOME=/var/lib/enlightenment
```

No `LD_LIBRARY_PATH` has been set. `ExecStartPost` was never executed, so `/run/.wm_ready` and `/run/enlightenment.pid`, monitor only continues to see display servicer not in place. There is also `/etc/isu/enlightenment/system-services/display-manager.service` template, but the current `FragmentPath` proves that it is not an active unit. For complete unit, sysconfig, monitor scripts and ISU templates, see `compositor_config.txt` and `compositor_detail.txt`.

## 5. Warehouse availability and dependence chain

|Candidate level|Official warehouse bags|Version|This panel is missing|Reliance on chain facts|
|---|---|---:|---|---|
|Public EGL/GLES ABI| `coregl` | `0.4.0-0.armv7l` |Yes.|All current direct runtime capacity satisfied; installation of dimensions metadata approximately 2.35 MB|
| RPI4 GPU driver | `mesa` | `24.3.4-0.armv7l` |Yes.|All current direct runtime capacity satisfied; installation of dimensions metadata approximately 19.88 MB|
|RPI 4 backend package| `building-blocks-sub2-Preset_boards-RPI4_HAL_Backend-Display` | `11.0.0-0.armv7l` |Yes.|Dependence on `mesa`, `hal-backend-tbm-vc4`, `hal-backend-tdm-vc4`|
| VC4 TBM backend | `hal-backend-tbm-vc4` | `3.2.1-1.armv7l` |RPM missing, n nud file exists and does not own|Direct runningtime capacity exists|
| VC4 TDM backend | `hal-backend-tdm-vc4` | `2.2.2-0.armv7l` |RPM missing, n nud file exists and does not own|Direct runningtime capacity exists|

No other missing direct relying packages were found; “Fulfilled” here is based on `rpm --whatprovides` capacity on the board. Note that `gbs.conf` uses a mobile `reference` repository, and the Base package in metadata is not exactly the same as the Release on the board; this time only proves that candidate packages and reliance on Capability are available, no execution requests, and no reference repository is linked to 2026-07-28 mirrors.

## 6. Repair candidate (not implemented)

|Candidates|Pack up.|Known dependency problems|Boundary|
|---|---|---|---|
|Restoration of Public ABI| `coregl-0.4.0-0.armv7l` |No additional missing Capability|It’s a direct supplement.  `/usr/lib/libEGL.so.1`  and  `libGLESv2.so.2` , But I’ll do it alone. ABI No proof. VC 4  Hardware render chain complete|
|Restore RPI 4 package composition|`coregl` + `building-blocks-sub2-Preset_boards-RPI4_HAL_Backend-Display`, which brings into `mesa`, `hal-backend-tbm-vc4`, `hal-backend-tdm-vc4`|Current direct runtime capacity exists; formal package services verification needs to be performed on a fixed snapshot matching the mirror|Consistency with the repository's declared COMMON Display + RPI 4 HAL layer; existing file without own backend should be processed and overwhelm behaviour cannot be assumed|
|Software Rendering (GPU scene only)|No independent `llvmpipe` / `swrast` / `softpipe` package found; only `mesa` checked out in the warehouse|Whether or not to include software in the Mesa buildr, metadata cannot be determined|VC 4 / V 3 D bound, "no GPU" premise not valid; HDMI disconected cannot be repaired by software rendering|

Candidatures are not for installation commands. This round does not carry out any candidate, nor does it validate the start-up results of a patch.

## 7 . Negative facts

- The guess that the missing library is more than `libEGL` is ruled out: the complete `ldd` missing collection coincides with `libEGL.so.1` and `libGLESv2.so.2`.
- Two SONAMEs are not simply missing: the complete `find` is not documented.
- `libwayland-egl`, `libtpl-egl` has been installed but does not provide two missing SONAMEs.
- Not "No GPU/DRM": VC 4 / V 3D has been bound and has been render node.
- No, Weston is occupying display:Weston commands and unit does not exist.
- No active Wayland sock; entries in the user directory are just soft links pointing to an object that does not exist.
- There is no evidence that the installation of `mesa` alone will add `/hal/lib/driver` to the normal `ld.so` search path.
- No independent software rasher package was found, and no proof from metadata that the current Mesa package is built-in to llvmpipe was found.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/rpi4_graphics_diagnosis.md)
