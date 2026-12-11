# Product allocator configuration experiment

The experiment compares the production TV image with its default allocator behavior, with eager page release disabled for selected system services, and after restoration. The procedure changes service configuration and keeps the original binaries. Task 19 prepared these files on the host. The TV experiment requires its own authorized window. [Previous allocator comparison](../task13/product_allocator_on_rpi4.md)

## Preparation

- Select long-lived services with stable workloads and a readable main-process environment. Use the same canonical unit list, OTT title, playback position, codec and playback quality for each condition. Record the image identity and unit names privately and use aliases in the report.
- Stage the two device scripts and the existing private switch file. The switch file contains one complete environment assignment. Keep its contents, target endpoint, unit names, raw counters, PIDs and configuration receipts in private storage. Select a fresh root-owned rollback directory under `/var/lib`. Confirm the selected configuration paths are writable under the authorized setup.
- Keep the A and restored live tunable lists for each service as controls. The configuration script preserves other tunables observed in the stock main process. It writes a separate per-service drop-in and verifies the environment actually inherited after reboot. Units that override the experiment through an environment file, wrapper or later directive must pass this check before sampling. [Configuration script](evidence/tv_allocator_config.sh)

## Run order

| State | Configuration and checks | Idle and OTT |
| --- | --- | --- |
| Stock | Reboot into the original configuration. Check critical services and record the stock hardware/image identity privately. | After at least three minutes of stable idle, collect three snapshots. Start the reference stream manually and collect three more after playback stabilizes. |
| Eager release disabled | Run `tv_allocator_config.sh apply STATE PRIVATE_SWITCH UNIT...`. The script copies the original unit fragments and drop-ins and records SHA-256 before creating the trial drop-ins. Reboot once. Run `verify-off STATE` and check the same critical services. | Repeat the stock sequence with the same idle and playback conditions. |
| Restored | Run `tv_allocator_config.sh restore STATE`, then reboot. Run `verify-stock STATE` and check the critical services. The script verifies that all experimental drop-ins are absent, the original SHA-256 values match, and the main processes inherited their stock tunable lists. | Repeat both scenarios. Retain the original and restored receipts privately before deleting the experiment's scratch files. |

Stop and restore if a configuration change fails, a service does not inherit the expected environment, a critical service fails or the planned capture conditions cannot be maintained. Remove only the trial-created drop-ins. The rollback directory records which directories the script created and the expected hash of each drop-in. Preserve it until restoration is verified. A failed verification is a trial result and must remain visible.

For each table cell, point the host collection script at the approved capture command that emits one `tv_capture.sh` stream. The command is supplied explicitly and the script contains no endpoint. Use a fresh private output directory for each three-capture series. The script waits for the operator to type `READY` before the first capture, including after manual OTT startup.

```text
python3 docs/pm/task19/evidence/tv_collect_series.py idle PRIVATE_OUTPUT -- CAPTURE_COMMAND [ARG...]
python3 docs/pm/task19/evidence/tv_collect_series.py ott PRIVATE_OUTPUT -- CAPTURE_COMMAND [ARG...]
```

Each capture reads smaps once per PID and rejects PID reuse during the sweep. It records system Pss and per-process RSS, Pss and Private_Dirty, with attempted, complete and nonempty read counts. The summary aliases processes within one scenario series. Pss apportions shared memory across mappers. Summed RSS counts shared mappings repeatedly and serves as a footprint diagnostic. The CPU and fault counters are read on both sides of each sweep. Use between-sweep deltas for rate comparisons and the brackets to see the collection overhead. The parser excludes guest ticks already included in host counters, rejects reboot crossings and flags regressing counters. Linux iowait can regress, so a bracket with that behavior needs a replacement capture. [Device capture](evidence/tv_capture.sh) · [Host collection script](evidence/tv_collect_series.py) · [Counter and memory summary](evidence/tv_capture_summary.py)

Compare the median of the three memory samples per state and scenario. Report the range, coverage and any change in the process population. Compute CPU and fault rates over the two between-sweep intervals, weighting by elapsed time. Compare disabled with stock and use restored to check for boot or workload drift. Per-process aliases are scoped to their series and require a private identity join before comparison across boots.

## Estimated device time

Allow 30–45 minutes total. This includes three reboot and health checks, nine minutes of idle settling, six capture series at roughly one to two minutes each, manual playback stabilization and configuration verification. The estimate assumes a two- to four-minute reboot and responsive transport. Schedule three separately authorized state sessions within the standing short-window limit, or use a single extended window if the PM authorizes it. Any time spent waiting for manual playback readiness extends the estimate.

Host validation for this preparation covered shell and Python syntax. Device execution, switch inheritance and playback timing remain checks for the authorized TV run.
