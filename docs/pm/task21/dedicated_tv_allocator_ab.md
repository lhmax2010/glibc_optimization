# Dedicated TV allocator experiment

**The stock rehearsal used the MFC hardware decoder.** The playback process did not produce the required DVDE STREAMON event, so the scored allocator comparison could not start. [Decoder evidence](evidence/decoder_qualification.json)

## Device and reference

TV-C uses TV-B as its allocator reference. The OS build identifiers differ. The loader digests match across devices, as do the libc digests. The controller checked the registered onboard eMMC serial and device-tree TV model before proceeding on each connection. The two identity values remain private. [Registration](evidence/registration.json)

## Rehearsal

The TV verified the test clip against its host SHA-256 after transfer and after reboot. The launcher printed its positive success result. The player had focus, and all seven managed service roles were verified during playback. The MFC STREAMON event belonged to the media service that was processing the clip. [Run and recovery evidence](evidence/playback.json) · [Decoder evidence](evidence/decoder_qualification.json)

| Observation | Stock rehearsal |
| --- | --- |
| Idle sweep, seconds after boot | 480.13–484.77 |
| MFC STREAMON, seconds after boot | 490.743691 |
| DVDE STREAMON events observed | 0 |
| DVDE +60 s sweep | Unavailable |
| Video sink EOS, seconds after boot | 1120.994330 |
| MFC STREAMON to EOS, seconds | 630.250639 |
| Player and media service closed within the teardown check | Yes |

The host checked both decoder start messages in the launch window and matched the active decoder’s process ID to the media service. The scoring rule requires DVDE and a 630.3 ± 2 second interval to video sink EOS. The observed decoder made the rehearsal ineligible regardless of duration. There were zero redos. The host parsed the launcher success message correctly. [Decoder evidence](evidence/decoder_qualification.json)

## Memory observations

The unscored idle sweep measured 1,110,240 KiB MemAvailable and 403,032 KiB Pss across 111 processes with Pss fields out of 329 process entries examined. Service values below come from that sweep. [Run and recovery evidence](evidence/playback.json)

| Role | Pss (KiB) | Private_Dirty (KiB) |
| --- | ---: | ---: |
| S01 | Absent | Absent |
| S02 | 2,639 | 640 |
| S03 | 1,056 | 576 |
| S04 | 863 | 472 |
| S05 | 6,856 | 3,992 |
| S06 | 1,991 | 1,540 |
| S07 | 798 | 520 |
| APP | Absent | Absent |

| Scored series | Repetitions completed | Idle | +60 s | +300 s | +600 s |
| --- | ---: | --- | --- | --- | --- |
| Stock | 0 / 3 | — | — | — | — |
| Disabled | 0 / 3 | — | — | — | — |
| Restored | 0 / 1 | — | — | — | — |

A dash means no scored sample was collected. The rehearsal idle sweep cannot supply repeat means or ranges. There is no measured allocator effect on system or service memory, service CPU time or minor faults, system CPU or page-fault rate. Restoration drift is also unmeasured. [Run and recovery evidence](evidence/playback.json)

## Recovery and policy

The recovery boot had a new boot ID and passed the service health check. The controller verified stock service configuration, removed the test video and verified its absence, confirmed UID 5001 after releasing elevated privileges, and disconnected from TV-C. No allocator drop-in had been applied. [Run and recovery evidence](evidence/playback.json)

Retain the product default. A playback comparison on TV-C needs either a workload verified to select DVDE or a separately approved MFC protocol. The current measurements give no basis for changing the allocator setting. [Decoder evidence](evidence/decoder_qualification.json)
