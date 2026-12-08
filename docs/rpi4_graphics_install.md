> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# RPI 4 installation log/mesa

- Date: 2026-08-12
- Target: `<TEST_BOARD_IP>:26101`
- Channel: `<USER_HOME>/tizen-studio/tools/sdb -s <TEST_BOARD_IP>:26101`
- Change scope: Install `coregl-0.4.0-0.armv7l`, `mesa-24.3.4-0.armv7l`; no other RPMs have been installed or upgraded, no whole machine or service restarted.
- Original evidence: `board_results/rpi4_graphics_install_20260812/`
- Publicly archived description: the original original complete is kept locally only in the host and is available as requested; the following documents are not referenced in links.

## 1. Identity doors and pre-install snapshots

### 1.1 Identity Gate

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

Evidence: `identity_gate.txt`.

### 1.2 RPM Rollback Baseline

Board execution:

```sh
rpm -qa | sort > /root/pre_install_rpm_list.txt
```

- Number of RPMs before installation: 1268
- Pre-installation list SHA-256: `9683274d4e66827f3da9c73b4fa83fb7865419857d3baaed768b791ec18e1983`
- _Other Organiser: `pre_install_rpm_list.txt`

The complete list of post-installation and pre-install list diff only:

```diff
+coregl-0.4.0-0.armv7l
+mesa-24.3.4-0.armv7l
```

Evidence: `rpm_list_diff.txt`, `post_install_rpm_list.txt`. This round can therefore be precisely limited to these two new RPMs; no rollbacks have been performed.

### 1.3 System Baseline

|Item|Pre-installation measurements|
|---|---|
| glibc | `glibc-2.40-2.8.armv7l` |
| libc SHA-256 | `d5e36dd6339e95adedcbb01b655bc3df46d233fbba5d98f24105192eb8935015` |
| MemTotal / MemAvailable | `3,976,480 / 3,736,808 kB` |
|Rootfs Space|Total 2.9 GB, 1.6 GB available|
| `coregl`, `mesa` |None installed|
|EGL/GLES Documentation|`/usr/lib` and `/hal/lib/driver` do not have `libEGL*`, `libGLESv2*`|
| `display-manager` |`activating/auto-restart`, main process `status=127`, `NRestarts=3042`|
| failed units |`0 loaded units listed`; this list does not count auto-restart unit as failed|

See `system_snapshot.txt` for full status.

## 2. RPM Access and Dependence Check

### 2.1 Downloader

Source: Tizen United Official repository configured for workspace [`config/gbs.conf`](../config/gbs.conf).

| RPM | URL | SHA-256 |Install dimensions after unpacking|
|---|---|---|---:|
| `coregl-0.4.0-0.armv7l.rpm` | `https://download.tizen.org/snapshots/TIZEN/Tizen/Tizen-Unified/reference/repos/standard/packages/armv7l/coregl-0.4.0-0.armv7l.rpm` | `8f6deea5b3f77918d1a2a6b5681fd803049911c5a533c297ac766517f6509af6` | 2,348,611 B |
| `mesa-24.3.4-0.armv7l.rpm` | `https://download.tizen.org/snapshots/TIZEN/Tizen/Tizen-Unified/reference/repos/standard/packages/armv7l/mesa-24.3.4-0.armv7l.rpm` | `cd6f5e48395ec28c89aa1b703d225078a6633eebad2514cc424d2837d48183c8` | 19,884,515 B |

host With Board SHA- 256  Unanimously. `rpm -Kv`  header SHA 256 /SHA 1 , payload SHA 256  and MD 5  Both.  `OK` . No output. GPG signature Item, so the current round only validates the completeness of the summary and there is no record of it. RPM GPG Signing Authentication.

RPM and the original version of the review are kept at `rpms/`.

### 2.2 Dependency and Services Pre-Check

For two actual RPM executions:

```sh
rpm -qpR <rpm>
rpm -qp --conflicts <rpm>
rpm -qp --obsoletes <rpm>
rpm -qp --scripts <rpm>
rpm -qpl <rpm>
```

Fact:

- Both RPMs do not have `Conflicts` and `Obsoletes`.
- `coregl` relies on glibc up to `GLIBC_2.34`, `mesa` up to `GLIBC_2.38`; glibc 2.40 has provided these Capability.
- The rest of the direct dependence is met by the existing balsh, libdlog, libdrom, libextpat, libgcc, libstdc++, libtbm, libtpl-egl, ttrace, libsystemd, Wayland, zlib on the board.
- The two packages did not declare the replacement or upgrading of glibc, GStreamer or its components.
- `coregl` scriptlet only maintains GLESv 1 symbol link; `mesa` post/ postun calls `/sbin/ldconfig`.

Pre-screening on board:

```sh
rpm -Uvh --test /root/coregl-0.4.0-0.armv7l.rpm \
  /root/mesa-24.3.4-0.armv7l.rpm
```

Result: `TEST_EXIT=0`, followed by `rpm -q glibc` which is still `glibc-2.40-2.8.armv7l`. Pre-check printing:

```text
warning: Plugin msm: hook tsm_post failed
```

The warning did not become a dependent/file conflict, and the pre-check exit code is still 0. Full original: `board_test_transaction.txt`.

## 3. Installation and Library Validation

### 3.1 Install Output

Implementation:

```sh
rpm -Uvh /root/coregl-0.4.0-0.armv7l.rpm \
  /root/mesa-24.3.4-0.armv7l.rpm
```

Key language:

```text
Updating / installing...
   1:mesa-24.3.4-0
   2:coregl-0.4.0-0
INSTALL_EXIT=0
```

`ldconfig` scriptlet during installation of `mesa` also prints:

```text
/sbin/ldconfig: Cannot lstat /lib/libgdbm.so.3.0.0: Permission denied
/sbin/ldconfig: Cannot lstat /lib/libLLVM.so.22.1: Permission denied
```

These two files exist before installation, `gdbm-1.8.3-1.9.armv7l` and `libllvm-22.1.8-2.1.armv7l`, respectively. Smack label is `User::Shell`. The service did not fail. The full output with the RPM progress control character can be found in `install_output.txt`.

### 3.2 Files and Loader

`rpm -V coregl mesa` has no output after installation. File own with landing point:

|Documentation| owner |
|---|---|
| `/usr/lib/libEGL.so.1`, `/usr/lib/libGLESv2.so.2` | `coregl-0.4.0-0.armv7l` |
| `/hal/lib/driver/libEGL.so.1`, `/hal/lib/driver/libGLESv2.so.2` | `mesa-24.3.4-0.armv7l` |

The contract order `ldconfig -p / grep -E 'libEGL|libGLESv2'` does not have output; Cache is readable and reports 1241 item. Actual dynamic loader certifies:

```text
## ldd enlightenment missing
NONE
## ldd AppUIB missing
NONE
## enlightenment resolved paths
libEGL.so.1 => /lib/libEGL.so.1
libGLESv2.so.2 => /lib/libGLESv2.so.2
```

`/lib -> usr/lib`, so the above path corresponds to `coregl` file. Full evidence: `library_verification.txt`, `final_health.txt`.

## 4. Compositor and application startup

No service implementation. After installation, the original `Restart=always` cycle will do its next attempt:

```text
Aug 12 23:20:49 ... status=127
Aug 12 23:21:00 ... Starting Display manager...
Aug 12 23:21:00 ... Started Display manager.
```

Post-installation status:

|Item|Actual|
|---|---|
| Enlightenment | PID 2600, `ActiveState=active`, `SubState=running`, `Result=success` |
|count|Stopped at `NRestarts=3050` and the follow-up snapshot didn't go on.|
| Wayland |Created `/run/wayland-0` socket and `/run/wayland-0.lock`|
| AppUIB |Visible  `app_launcher -s AppQ`  Quit  0 , Returning Run PID  2743 . Process Status sleeping,  21  threads|
| AppUIA |Visible  `app_launcher -s AppX`  Quit  0 , Returning Run PID  2542 . Process Status sleeping,  14  threads|
| failed units |Still 0 after installation|

dlog records the initialization of `COREGL`, `Driver GL version 3.2`, Appuib obtains anteactive DRM fd from VC 4 TBM backend from display servicer and creates 1920 x 1080 surface queue. Two previous HDMI connectors are disconected, but this round copositor does not refuse to start because of a physical output.

Original evidence: `compositor_after_install.txt`, `app_launch_verification.txt`.

## 5. S 4 returns confirmed

### 5.1 version and co-variant

|Item|Historical Monography|Current round|
|---|---|---|
| BUILD_ID | `<TEST_IMAGE_B>` |Same|
| glibc | `2.40-2.8.armv7l` |Same|
| GStreamer | `1.24.11-38.armv7l` |Same|
| MemTotal | 8,117,404 kB | 3,976,480 kB |
| governor | `performance` |`schedutil` (maintain pre-install value, unmodified)|

Libc SHA-256 is:

```text
d5e36dd6339e95adedcbb01b655bc3df46d233fbba5d98f24105192eb8935015
```

The glibc RPM and binary are unchanged.

The temporary LLDB 22.1.8 sleep door passes through: `getpid()` returns the correct PID, `malloc_trim(0)=1`, and the sleep remains alive after decagram. Evidence: `lldb_smoke.txt`.

### 5.2 Singleway 320 x 240 Release phase

Reuse previous round of same SHA- 256  `gst_loop_decode` ,  `reclaim_probe` ,  320 x 240  MPEG- 4  Materials and  `single_rep.sh` , Run Quit  `0` , None program stderr, LMK/OOM/fatal dmesg Hit..

|Points| glibc-heap PD | other-anon PD | total PD |
|---|---:|---:|---:|
| T0 | 1,130,496 B | 61,440 B | 1,712,128 B |
| T1a | 2,297,856 B | 1,773,568 B | 4,591,616 B |
| T1b | 2,306,048 B | 1,671,168 B | 4,497,408 B |
|T 2 NULL| 2,916,352 B | 1,044,480 B | 4,481,024 B |
|T 4 trim after| 1,495,040 B | 557,056 B | 2,588,672 B |
|T 5 and PLAYING| 2,019,328 B | 2,113,536 B | 4,669,440 B |

Derivative value:

```text
A_ceiling = 2,916,352 - 1,495,040
          = 1,421,312 B
          = 1.355469 MiB
A / T2 glibc-heap = 48.7360%
trim_return = 1
T4 -> T5 faults = 523 minor / 0 major
LLDB injection envelope = 1.08 s
```

`1.355469 MiB / 48.7360%`  Falling in the historical recurrence window given by the contract  `1.35-1.37 MiB /  49%`  . Complete data: `regression/` , I’m not saying that.  `derived.txt` .

## 6.

- `rpm --test` appears once in `Plugin msm: hook tsm_post failed` but exits 0; the actual installation service does not print the warning again.
- The actual `ldconfig` installed is the `Permission denied` of two libraries that existed before the installation and are marked `User::Shell`. EGL/GLES is not in `ldconfig -p` output, but both `ldd`, Enlightenment, COREGL and its applications have been deciphered and used.
- Downloading addresses are mobile `reference` URLs; this report saves actual RPMs and SHA-256 and cannot be followed by assuming the same URLs only.
- The current panel RAM/governor, unlike the historical regression environment, has been recorded in section 5; no changes have been made to governor in pursuit of historical figures.
- The first front desk sdb runs away before T 5, but the plate runner keeps running and eventually generates `DONE: EXIT=0`; all phase files have a continuous time line without running or aggregating data.

## 7.

- Retain installation status on board: `coregl-0.4.0-0.armv7l`, `mesa-24.3.4-0.armv7l`.
- RPM, LLDB, probe, video copy, result catalogue and temporary soft link to `/root` have been removed and validated item by item.
- No `/root/cabi.mp4`, `/lib/libLLVM.so.22.1` or other existing files that existed before installation were deleted.
- The pre/post-install RPM list, two original RPMs, SHA-256 and all measurements are kept in host; for the list of documents, see `raw_manifest.tsv`.
- After cleaning, Enlightenment is still active, Appuib/ Appuia PID is still alive and glibc is still `2.40-2.8.armv7l`. Evidence: `cleanup.txt`.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/rpi4_graphics_install.md)
