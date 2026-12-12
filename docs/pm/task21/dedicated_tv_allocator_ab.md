# Dedicated TV allocator experiment

## Device registration

The dedicated device is TV-C. Its OS build identifier differs from the accepted TV-B reference. The loader and libc SHA-256 values match TV-B byte for byte. [Binary comparison](evidence/registration.json)

The device-tree model identified a TV platform. The device tree exposed no system serial number, and the CPU serial contained only zeros. Onboard storage exposed a nonzero hardware serial. Approval to use it together with the TV model as the identity check is pending. The private registration retains the build identifier and the candidate storage serial. [Registration evidence](evidence/registration.json)

## Rehearsal and scored runs

The identity check blocked the rehearsal. No run started or required a redo. No test video was transferred, no trial drop-in was written and no reboot was requested. The registration session that required elevated access returned to UID 5001. The final read-only registration connection was disconnected from TV-C. [Run evidence](evidence/playback.json)

## Memory and playback costs

| Configuration | Repetitions scored | Idle | +60 s | +300 s | +600 s |
| --- | ---: | --- | --- | --- | --- |
| Stock | 0 / 3 | — | — | — | — |
| Disabled | 0 / 3 | — | — | — | — |
| Restored | 0 / 1 | — | — | — | — |

A dash means that no scored measurement exists. No paired estimates of MemAvailable, system Pss, service Pss or Private_Dirty, CPU time or fault rates can be calculated. Restoration drift is also unmeasured. [Run evidence](evidence/playback.json)

## Product policy

Retain the current allocator default pending reproducible evidence of a workload benefit. [Run evidence](evidence/playback.json)
