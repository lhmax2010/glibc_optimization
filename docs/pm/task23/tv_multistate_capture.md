# Dedicated TV multi-state captures

TV-C completed 3 new workload sweeps. Each state used a fresh boot. The controller verified both registered device identifiers after connecting and held the device lock through cleanup. A sweep reads each PID's credentials, access-control label, effective capabilities and smaps, with a start-time check on both sides. Task 22 provides the two earlier observations. [Session receipt](evidence/capture.json) · [Coverage](evidence/coverage.json) · [Task 22 methodology](../task22/tv_domain_coverage.md)

| State | PIDs attempted / stable | Nonempty smaps | Verified / observed library paths | Sweep s | RELRO Private_Dirty KiB | RW Private_Dirty KiB | Unmatched read-only private dirty KiB |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Long idle | 319 / 318 | 106 | 1236 / 1265 | 15.86 | 97420 | 17416 | 232 |
| Four applications | 335 / 334 | 112 | 1313 / 1313 | 24.7 | 109184 | 25848 | 0 |
| After playback | 325 / 324 | 107 | 1268 / 1268 | 15.83 | 97680 | 19564 | 0 |

The ELF join accepts the SHA-256 of the current mapped-library pathname against retained local bytes. A second pathname can use the same SHA-matched image when its device and inode match an unambiguous mapped object in the same sweep. The coverage ledger counts these joins. Unresolved paths are excluded. A match establishes the contents of the named file when hashed. The sweep and subsequent pathname scan are sequential. The final column counts read-only file VMA dirtiness for unmatched library paths and can include data outside RELRO. Attribution also excludes ambiguous VMAs. [Scanner and identity checks](evidence/attribute.py) · [Per-image per-state measurements](evidence/domains.json)

The initial application attempt made 15 launch requests. The controller discarded that attempt before sampling because a foreground-focus check excluded successful launches. It closed the active applications, rebooted, verified the original service configuration and UID 5001, and disconnected. A fresh boot used the PID returned by the launcher and checked each process across the sweep. The completed long-idle capture was retained. [Attempt record](evidence/capture.json)

A four-app sweep was discarded because normal closure of the browser application could not be verified. The controller excluded that application and repeated the workload from a fresh boot. The discarded sweep contributes no pages to the bounds. [Discarded workload record](evidence/capture.json)

Across the three sweeps, every unmatched object with read-only private dirty bytes was seen in just one process, using device and inode as the file identity. These objects contribute zero additional interprocess sharing to the measured population. [Object-level coverage checks](evidence/coverage.json)

## Workload checks

The long-idle sweep began 3600.82 s after the post-boot resident-service check. The application run observed 4 simultaneously resident candidates. The sweep began 122.14 s after the last selected launcher reply. The snapshot start-time checks verified 4 selected processes across the sweep. Each attempted application and its outcome is listed below. For playback the controller checked the video file against the host digest, required MFC STREAMON from the media process and checked foreground focus. The sink EOS followed STREAMON by 630.255 s. The final sweep began 120.24 s after confirmed player and media-process closure. [Workload receipt](evidence/capture.json)

| App attempt | Category | Launch uptime s | Interval s | Observation | Normal close verified |
| --- | --- | --- | --- | --- | --- |
| A01 | settings | 485.98 | — | running | True |
| A02 | guide | 546.26 | 60.0 | running | True |
| A03 | gallery | 605.81 | 60.0 | exited-in-background | — |
| A04 | browser | 665.65 | 60.0 | launch-or-live-pid-unconfirmed | — |
| A05 | help | 726.26 | 60.0 | running | True |
| A06 | gallery | 786.3 | 60.0 | running | True |

## Reboot and release checks

| Boot | Changed ID | Reconnect s | Polls |
| --- | --- | --- | --- |
| long-idle | True | 62.55 | 2 |
| initial-multi-app | True | 34.4 | 1 |
| intermediate-restoration | True | 62.61 | 2 |
| multi-app | True | 62.6 | 2 |
| multi-app-repeat | True | 62.56 | 2 |
| post-playback | True | 61.65 | 2 |
| restoration | True | 62.55 | 2 |

The private log covers 9 verified connections. The longest shell request was 402 bytes, including the command prefix. After the final reboot the resident services were healthy. The configuration hashes matched for 7 service roles, and their experimental overrides were absent. The controller removed the video, verified its absence, confirmed ordinary UID 5001 and verified targeted disconnect. The two sessions occupied 142.4 minutes in total. [Capture receipt](evidence/capture.json)
