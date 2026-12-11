# Product TV allocator A/B trial

## Initial run under the original identity rule

The initial run stopped at image identification. TV-A reported a different OS build identifier from both the archived identity and Task 9 C0. All 22 SHA-256 comparisons matched, including the loader, libc and the 20 libraries selected in Task 4. There are 20 distinct files because the loader and libc also occur in the ranked set. The protocol requires both the build and the binary checks to pass. [Current receipt](evidence/identity.json) · [Task 9 comparison](../task9/product_checks.md)

| Preflight check | Result |
| --- | --- |
| Archived build identifier compared with Task 9 C0 | Match |
| Current build identifier compared with Task 9 C0 | Mismatch |
| Loader and libc SHA-256 | 2 of 2 matched |
| Task 4 ranked library SHA-256 | 20 of 20 matched |

The only device-shell operations read the build identifier and computed file hashes. The session ended before service inventory, the first reboot or any configuration change. No trial drop-ins or temporary files were created. The original configuration remained in place. The targeted disconnect succeeded and the device was absent from the host transport list afterward. [Read-only preflight](evidence/preflight.py) · [Session outcome](evidence/identity.json)

### Initial measurement coverage

| Planned state | Idle samples | OTT samples |
| --- | ---: | ---: |
| Original configuration | 0 of 3 | 0 of 3 |
| Eager release disabled for selected services | 0 of 3 | 0 of 3 |
| Restored configuration | 0 of 3 | 0 of 3 |

System Pss, selected-service Pss and Private_Dirty, CPU time and fault rates are unavailable in all six cells. Neither the effect of disabling eager release nor restoration drift can be estimated. The stop occurred before critical-service checks or verification of process tunables. [Trial protocol](../task19/tv_allocator_ab_plan.md)

## Repeat on the accepted reference build

The PM accepted TV-B as the reference for the allocator comparison. TV-B is the same build observed during the initial Task 20 run. Its build identifier differs from the Task 4 / Task 9 reference. The loader, libc and all 20 ranked library digests match the archive. The revised gate requires the loader and libc digests to match. The private record contains the exact build string. The public receipt records its alias and SHA-256 fingerprint. [Accepted reference](evidence/reference_b.json) · [Identity check](evidence/preflight.py)

The original service inventory contained five failed units, F01–F05. All eight designated critical services were active and running before the stock reboot request. Three were selected for the allocator comparison: S01 (media), S02 (audio) and S03 (resource management). A redundant service-property query had previously timed out and the session disconnected. On resumption the eight states were confirmed from the unit inventory. [Baseline and service aliases](evidence/allocator_trial.json)

### Stock reboot and stopping point

The TV received the stock reboot request. The SDB client returned zero and produced no output. After reconnecting to the target, the driver reread the kernel boot ID 80.2 seconds after the request and found it identical to the pre-request value. The stock reboot check therefore failed. The driver stopped and disconnected before changing configuration or starting the idle timer. The cause of the unchanged boot ID was not established. [Reboot check and disconnect](evidence/allocator_trial.json)

| State | Scene | Captures | System Pss, KiB | Selected Pss, KiB | Selected Private_Dirty, KiB | Busy ticks | Busy ticks/s | Faults/s | Major faults/s |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| stock | idle | 0 | — | — | — | — | — | — | — |
| stock | OTT | 0 | — | — | — | — | — | — | — |
| off | idle | 0 | — | — | — | — | — | — | — |
| off | OTT | 0 | — | — | — | — | — | — | — |
| restored | idle | 0 | — | — | — | — | — | — | — |
| restored | OTT | 0 | — | — | — | — | — | — | — |

Dashes indicate missing observations. No OTT readiness prompt was issued, no service inherited an experimental setting, and no drop-in or temporary file was created on the TV. Its original configuration was retained. An independent post-restoration drift measurement requires a completed stock and restored sample series.

### Product decision

Keep the current allocator default. This repeat provides no estimate of the memory cost, CPU benefit or page-fault effect of disabling eager release. A confirmed transition to a fresh stock boot is the first outstanding requirement. The comparison of long-running services requires matched idle and OTT series and verified tunable inheritance. Lifecycle-triggered trim would require a separate measurement. [Sampling and restoration procedure](../task19/tv_allocator_ab_plan.md)

## Service-only trial on TV-B

The first required stock operation, `systemctl daemon-reload`, returned **Access denied** with remote exit status 1. The host reconnected to TV-B, confirmed its online status in the SDB device list, and retried the same operation once. The manager returned the same diagnostic and exit status. The trial stopped before any service restart, drop-in write or OTT prompt. The host verified the targeted disconnect. [Aliased session evidence](evidence/service_restart_trial.json)

At entry, the kernel boot ID differed from the preceding trial and uptime was 112.05 seconds. Neither the systemd job list nor the scheduled-shutdown record indicated a pending shutdown or reboot. A boot had occurred between observations; its cause is unknown. The private record retains the boot ID and uptime. The public receipt contains its SHA-256 fingerprint. The loader and libc matched the archive. All eight monitored critical services were running, the failed-unit set remained F01–F05, and the three trial drop-ins were absent. [Boot, identity and service checks](evidence/service_restart_trial.json)

This design compares S01–S03 after service restarts under idle and matched OTT playback. It excludes the boot process. No service restarts were issued and the original configuration remained in place. No device scratch files required cleanup.

| State | Scene | Captures | System Pss, KiB | Selected Pss, KiB | Selected Private_Dirty, KiB | Busy ticks | Busy ticks/s | Faults/s | Major faults/s |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| stock | idle | 0 | — | — | — | — | — | — | — |
| stock | OTT | 0 | — | — | — | — | — | — | — |
| off | idle | 0 | — | — | — | — | — | — | — |
| off | OTT | 0 | — | — | — | — | — | — | — |
| restored | idle | 0 | — | — | — | — | — | — | — |
| restored | OTT | 0 | — | — | — | — | — | — | — |

The empty cells supply no estimate of selected-service or system memory changes, CPU time, fault rates or restoration drift. Retain the existing allocator default. A repeat requires a device session that can reload the system manager and restart S01–S03 under the approved policy. [Evidence conversion](evidence/service_stop.py) · [Measurement definitions](evidence/compare.py)

## Service-only repeat with a UID check

The first and only device-shell command was `id`. It returned UID 5001; the required UID was 0. The trial stopped immediately. The host disconnected from TV-B and verified its absence from the transport list. No privilege change, reboot, service restart or configuration write occurred. [Session receipt](evidence/uid_check.json)

All six idle and OTT measurement cells remain empty. This session provides no estimate of memory, CPU, fault rates or restoration drift. The earlier manager reload denial remains a separate observation; this UID check does not establish its cause. The next attempt requires the on-site operator to enable SDB root mode and the first shell identity check to confirm UID 0.

## Stock service restarts with verified UID 0

The shell reported UID 0 on the initial connection and again on the recovery connection. The stock systemd manager reload succeeded, so the trial used **service restarts**. The condition for switching to operator-initiated whole-TV reboots did not occur. The service method measures the selected main processes and the corresponding whole-system idle and OTT states after their restart. Its scope excludes boot. [Command outcomes](evidence/service_run.json)

| Stock operation | Observation |
| --- | --- |
| Critical-service baseline | All eight monitored services were running. The recorded failed-unit set was F01–F05. |
| S01 and S02 | Both restart commands succeeded. The driver verified a new main-process identity for each. |
| S03 | The manager reported a timeout and the restart command returned status 1. |
| Recovery | All three trial drop-ins were already absent. The stock manager reload succeeded. After reconnecting and verifying UID 0, the driver retried S03 once. The same timeout and exit status recurred. |
| Device disposition | The driver stopped and verified targeted disconnect. No trial drop-in was written. S03 recovery remains unverified. The operator was asked to restart the TV with its remote control. |

The trial ended before the stock idle settling period. All six measurement cells have zero samples. The tuned and restored states were never entered, and the driver issued no TV reboot or SDB privilege change. Neither the service-level nor system-level memory, CPU, fault-rate or restoration-drift effects can be estimated. The evidence supports retaining the existing allocator default. [Session evidence](evidence/service_run.json) · [Receipt extraction](evidence/service_run.py)

## Whole-TV reboot trial

The trial used a whole-TV reboot under the original configuration. It stopped at the stock service check. S01–S03 denote the media, audio and resource-management service main processes. The service-only restart results above belong to a separate trial. At entry all eight critical services were running, the failed set was F01–F05, the three trial drop-ins were absent, and the loader and libc hashes matched the accepted reference. [Whole-TV session evidence](evidence/whole_tv_trial.json)

| Boot requested | Boot ID changed | Seconds to verification | Critical services at last check | Failed units at last check |
| --- | --- | ---: | ---: | --- |
| stock | True | 120.31 | 7 of 8 | F01, F02, F03, F04, F05 |

The host first attempted serial-selected connections. Where the selector could not resolve an offline target, the PM authorized a host-level connection command addressed solely to TV-B. Device-shell operations and privilege changes retained the explicit target selector. The receipt records each transport outcome. [Whole-TV session evidence](evidence/whole_tv_trial.json)

### Memory, CPU and faults

Memory entries give the median and range across three complete sweeps. System Pss covers readable processes. Selected-service totals sum the three verified main processes in each sweep. Busy CPU ticks exclude idle and I/O-wait ticks. Rates use elapsed time across the two intervals between sweeps. Faults include major faults. Dashes denote unavailable comparisons. [Calculation](evidence/compare.py)

| State | Scene | Captures | System Pss, KiB | Selected Pss, KiB | Selected Private_Dirty, KiB | Busy ticks | Busy ticks/s | Faults/s | Major faults/s |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| stock | idle | 0 | — | — | — | — | — | — | — |
| stock | OTT | 0 | — | — | — | — | — | — | — |
| off | idle | 0 | — | — | — | — | — | — | — |
| off | OTT | 0 | — | — | — | — | — | — | — |
| restored | idle | 0 | — | — | — | — | — | — | — |
| restored | OTT | 0 | — | — | — | — | — | — | — |

### Stop and restoration

The new boot ID was verified, but the critical-service check did not reach eight running services within the three-minute wait. The host made 34 service checks over 177.6 seconds. The last inventory showed S01 (C04) as `inactive/dead`. S02 and S03 were both `active/running`. S01 was absent from the failed-unit set, which remained F01–F05. The trial stopped before the stock idle and OTT captures. The on-site operator was asked to restart the TV with the remote control. [Whole-TV session evidence](evidence/whole_tv_trial.json)

The trial ended before writing any experimental configuration. No service inherited an experimental assignment, and no configuration rollback was required.

The final identity check verified ordinary privileges after root mode was disabled. The host confirmed targeted disconnect. [Whole-TV session evidence](evidence/whole_tv_trial.json)

No trial scratch files were created on TV-B.

### Allocator decision

Keep the current product default. With zero samples, the memory cost of disabling eager release, potential CPU and fault reductions, and restoration drift remain unknown. Before repeating the trial, confirm when S01 is expected to start during idle boot. A lifecycle-triggered trim policy requires a separate measurement.

## Whole-TV trial with on-demand media service

The accepted reference TV-B was already running the original configuration. It supplied the stock state after the seven resident services, the failed-unit set F01–F05, absence of the trial drop-ins and both core binary hashes had been checked. S01 starts on demand. It can be inactive at idle as long as it is outside the failed-unit set. Playback requires S01 to be running. [Per-sweep evidence](evidence/on_demand_trial.json)

| Scene | Selected main processes | Required environment checks |
| --- | --- | --- |
| Idle | S02, S03 | Check both resident main processes after boot. |
| OTT | S01, S02, S03 | Check the main processes during playback, after READY. |

System Pss covers readable process mappings in both scenes. The selected totals always use the cohort specified in the table, even if S01 is already running at idle. For the disabled and restored states, the protocol requires verification against the live main-process environments. The stock idle series used the existing boot. Changes between configuration states require a verified new boot ID. [Per-sweep evidence](evidence/on_demand_trial.json)

### Observations

| State | Scene | Captures | System Pss, KiB | Selected Pss, KiB | Selected Private_Dirty, KiB | Busy ticks | Busy ticks/s | Faults/s | Major faults/s |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| stock | idle | 3 | 421,658 (421,048–427,843) | 4,176 (4,175–4,176) | 2,024 (2,024–2,024) | 8,692.00 | 140.56 | 1,491.64 | 0.16 |
| stock | OTT | 0 | — | — | — | — | — | — | — |
| off | idle | 0 | — | — | — | — | — | — | — |
| off | OTT | 0 | — | — | — | — | — | — | — |
| restored | idle | 0 | — | — | — | — | — | — | — |
| restored | OTT | 0 | — | — | — | — | — | — | — |

Memory columns report the median with the minimum and maximum in parentheses. Busy CPU ticks exclude idle and I/O wait. Fault and CPU rates use the total events or ticks divided by the combined duration of the two intervals between sweeps. The capture brackets in the JSON show collector activity separately. [Table calculation](evidence/compare.py)

| Series | Readable / attempted processes in order | Seconds between sweeps, total |
| --- | --- | ---: |
| stock-idle | 317/318, 317/318, 318/320 | 61.84 |

### Trial disposition

The stock idle series passed with S02 and S03 running. The run paused while awaiting the operator’s READY for stock OTT playback. The host released the TV connection to preserve time for the disabled and restored phases. The recorded stock boot ID can be checked on reconnection. [Per-sweep evidence](evidence/on_demand_trial.json)

The original service configuration remained in place throughout this session. The driver verified that all three trial drop-ins were absent immediately before releasing the connection.

The final UID check verified ordinary privileges. Targeted disconnect was verified.

### Allocator decision

Retain the product default pending matched disabled and restored samples. These three sweeps establish the S02/S03 stock idle baseline. Playback, allocator effects and restoration drift remain unmeasured. A lifecycle-triggered trim policy requires a separate experiment.

## Scripted 1080p playback and whole-TV reboots

The host prepared and validated the test clip. The device phase stopped at the initial connection. SDB returned `target not found` on 2 serial-selected connection attempts. No TV shell command ran. The hardware and network state could not be inferred from this selector diagnostic. The earlier interactive trial had already released the TV with stock configuration, verified ordinary privileges and a confirmed disconnect. This attempt made no device changes. [Session receipt](evidence/scripted_playback_trial.json)

The runbook was copied into ignored private storage, checked byte for byte, and removed from Downloads. The host used the single-threaded libx264 recipe to generate 18,900 frames of 1920 × 1080 H.264 High@4.1 video at 30 fps with stereo AAC-LC audio. Both tracks lasted 630 seconds. The last second decoded successfully. A second encode using the public recipe reproduced the same SHA-256. The receipt gives the encoder version, file size and SHA-256 for the clip retained on the host. [Clip identity](evidence/playback_clip.json) · [Encoding recipe](evidence/make_playback_clip.sh)

| Planned states | Idle at 480 s uptime | STREAMON +60 s | +300 s | +600 s | Scored runs |
| --- | --- | --- | --- | --- | ---: |
| Stock 1, stock 2 | — | — | — | — | 0 / 2 |
| Disabled 1, disabled 2 | — | — | — | — | 0 / 2 |
| Restored stock 3 | — | — | — | — | 0 / 1 |

The dashes indicate missing observations. The prior interactive idle samples used a different service set and workload and do not fill these cells. Without device measurements, service ownership, switch inheritance, foreground playback, DVDE STREAMON and the EOS duration gate could not be verified. Means and repeat differences for MemAvailable, system Pss and service Pss / Private_Dirty are therefore unavailable. The same applies to service CPU time and minor faults, system CPU and fault rates, and restored-minus-stock drift.

Retain the existing product allocator policy. The host encode supplies a repeatable input; it provides no estimate of the cost or benefit of disabling eager release on the playback path.

## Overnight playback trial with the corrected connection procedure

**The first stock boot produced no usable sample.** The TV accepted the connection, the loader and libc matched the reference digests, and the transferred clip matched its recorded SHA-256 both before and after the stock reboot. The resident-service check passed and the failed-unit set matched the entry set, F01–F05. At the 480-second idle sampling point, SDB rejected the 3,282-byte shell argument with `error: service name too long`. The single retry after reconnecting returned the same diagnostic and zero sample bytes. The trial stopped before launching the player or writing any allocator drop-in. [Session receipt](evidence/scripted_playback_overnight.json) · [Clip identity](evidence/playback_clip.json)

| Planned fresh-boot run | Idle at 480 s | Decoder start +60 / +300 / +600 s | Scored runs |
| --- | --- | --- | ---: |
| Stock 1 | Request rejected twice | Playback never started | 0 |
| Disabled 1, stock 2, disabled 2, restored stock 3 | Runs never started | No samples | 0 |
| Conditional disabled 3 and stock 4 | First five runs did not finish | No samples | 0 |

System MemAvailable and Pss, per-service Pss and Private_Dirty, playback CPU time and fault rates are unavailable for every state in this series. There is no measured disabled-minus-stock effect or restored-state drift. Retain the current product default pending a scored comparison. The host collector now splits the memory sweep into 11 requests, each at most 448 bytes including the status wrapper. These requests passed host shell syntax checks. Their timing and completeness still need verification on the TV. [Collector and sampling evidence](evidence/scripted_playback_overnight.json)

**TV released at 2026-12-11 07:02:21 PST (UTC−08:00, host local time).** Before the recovery reboot, all seven candidate trial drop-ins were absent. The boot ID changed, resident services passed the health check, and the two failed services at that check, F02 and F05, were already in the entry set. The test clip was removed and its absence verified. The final shell reported UID 5001 and the targeted disconnect was confirmed. The session lasted 675.6 seconds from the first connection attempt. [Recovery and release receipt](evidence/scripted_playback_overnight.json)

## Fresh-boot playback with the validated collector

The dedicated-board collector passed five sweeps before the TV session. The TV verified the existing H.264 clip after a fresh stock boot and completed the idle sweep. The sole playback attempt ended before scoring. [Board validation](collector_validation.md) · [TV run receipt](evidence/validated_playback_trial.json)

| Sequence | Configuration | New boot verified | Captured offsets (s) | STREAMON → sink EOS (s) | Scored |
| --- | --- | --- | --- | --- | --- |
| 1 | stock | Yes | idle | — | No |

The idle target was 480 seconds of uptime. Playback targets were 60, 300 and 600 seconds after hardware decoder start. Scoring required a decoder start and a video sink EOS after 630.3 ± 2 seconds. The protocol tracks APP separately. No APP measurement was available in this run. [TV run receipt](evidence/validated_playback_trial.json)

### Available measurements

The table retains completed snapshots from unscored runs. These values cannot establish an allocator effect. [TV run receipt](evidence/validated_playback_trial.json)

| Run | Configuration | Offset | MemAvailable (KiB) | System Pss (KiB) | With Pss / attempted |
| --- | --- | --- | --- | --- | --- |
| 1 | stock | idle | 1,109,660 | 426,327 | 110/325 |

| Run | Offset | Role | Pss (KiB) | Private_Dirty (KiB) |
| --- | --- | --- | --- | --- |
| 1 | idle | S02 | 2669 | 644 |
| 1 | idle | S03 | 1047 | 568 |
| 1 | idle | S04 | 865 | 472 |
| 1 | idle | S05 | 5507 | 2424 |
| 1 | idle | S06 | 2004 | 1552 |
| 1 | idle | S07 | 804 | 520 |

### Launch and recovery

The launcher printed its documented success message. Its positive result had low byte 178, which also appeared as the remote shell exit status. The host controller misclassified that status as a launch failure and requested normal termination before collecting decoder events. APP disappeared, but S01 remained present in all 10 follow-up checks, including the last check 15.97 seconds after the termination request. Clean teardown could not be confirmed, so the trial ended with a verified stock reboot. The host-side launch check now reads the success result and exit status separately. This change was checked on the host only. [TV run receipt](evidence/validated_playback_trial.json)

The stock idle sweep completed all 11 requests. S01 and APP were absent at idle. No +60, +300 or +600 second samples were collected on this boot. The disabled and restored playback runs never started. The recovery boot verified the configuration and has no workload measurements. [TV run receipt](evidence/validated_playback_trial.json)

The primary stock and disabled pairs are incomplete. The effect of disabling eager release on memory, CPU time and faults, and drift after restoring stock, cannot be quantified from this series. [TV run receipt](evidence/validated_playback_trial.json)

Retain the current product default. A change across services requires repeatable playback evidence and separate measurements of longer-running workloads. [TV run receipt](evidence/validated_playback_trial.json)

**TV released at 2026-12-11 07:34:58 PST (UTC−08:00, host local time).** Cleanup started at 07:33:39 PST. All seven trial drop-ins were absent before the recovery reboot. The TV passed its resident-service check, the test video was removed and verified absent, the shell returned to UID 5001, and the targeted disconnect was verified. [TV run receipt](evidence/validated_playback_trial.json)
