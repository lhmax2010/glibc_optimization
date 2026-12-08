# Product TV snapshot — collection stopped at transport

On December 7, 2026, SDB 4.2.36 failed to connect to the target TV. The device list contained one other device. The documented read-only TCP checks timed out on the target’s SSH and SDB ports (RC 124 for each). No target shell session opened. The shared SDB server already had an attached device, so the host-server restart was skipped. Local raw receipt is in `temp/task1/board_transport.log`. [Recovery guide](../../tv_sdbd_recovery_guide.md#troubleshooting-checklist)

| Item | Result |
| --- | --- |
| Identity and capacity | TV build, uname, RPM versions, compiler/linker comments, writable filesystems and mount options were unavailable. Host filesystem had 42,987,913,216 available bytes at the later preflight. |
| dlconf conditions | Config file, service state and cache extension could not be checked. D1/D2 activity is unknown. |
| Process snapshot | Zero samples were collected. Process coverage, RELRO, RW, swap and process-to-library joins remain unavailable. |
| Library copy | No libraries were copied. The local SHA-256 manifest records zero entries from this task. Historical artifacts remain in their original local archive. |
| libthorvg | Version, matching processes and per-process RELRO counters are unknown for this TV. HQ’s historical figures and denominators are documented separately. |
| TV state | No target shell, privilege change, temporary directory, package installation, service action, process control, or test executable. The TV was left unchanged. |

Product signing is documented in the previous program report. HQ’s local report describes KUEP signing of its ARM executable and both DSOs before TV execution (`inputs/hq_dlclose_investigation_ko.md:65`). A later harness run needs the product owner’s matching approved signing and deployment path. [Prior product policy](../../glibc_memopt_program_status_report_zh.md#4-平台约束实测发现)

[RELRO analysis](relro_scan_report.md) · [dlconf support](dlconf_support.md)
