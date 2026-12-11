# Product TV allocator A/B trial

The trial stopped at image identification. TV-A reported a different OS build identifier from both the archived identity and Task 9 C0. All 22 SHA-256 comparisons matched, including the loader, libc and the 20 libraries selected in Task 4. There are 20 distinct files because the loader and libc also occur in the ranked set. The protocol requires both the build and the binary checks to pass. [Current receipt](evidence/identity.json) · [Task 9 comparison](../task9/product_checks.md)

| Preflight check | Result |
| --- | --- |
| Archived build identifier compared with Task 9 C0 | Match |
| Current build identifier compared with Task 9 C0 | Mismatch |
| Loader and libc SHA-256 | 2 of 2 matched |
| Task 4 ranked library SHA-256 | 20 of 20 matched |

The only device-shell operations read the build identifier and computed file hashes. The session ended before service inventory, the first reboot or any configuration change. No trial drop-ins or temporary files were created. The original configuration remained in place. The targeted disconnect succeeded and the device was absent from the host transport list afterward. [Read-only preflight](evidence/preflight.py) · [Session outcome](evidence/identity.json)

## Measurement coverage and decision

| Planned state | Idle samples | OTT samples |
| --- | ---: | ---: |
| Original configuration | 0 of 3 | 0 of 3 |
| Eager release disabled for selected services | 0 of 3 | 0 of 3 |
| Restored configuration | 0 of 3 | 0 of 3 |

System Pss, selected-service Pss and Private_Dirty, CPU time and fault rates are unavailable in all six cells. Neither the effect of disabling eager release nor restoration drift can be estimated. The stop occurred before critical-service checks or verification of process tunables. [Trial protocol](../task19/tv_allocator_ab_plan.md)

Retain the existing product default pending a matched-image comparison. A recommendation to disable eager release for long-lived services or to trim at lifecycle events requires workload measurements. The first prerequisite for a repeat is a TV image that matches the approved reference, or an explicitly approved new reference for the observed build.
