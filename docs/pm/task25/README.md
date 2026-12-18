# TV-D shared RELRO installation trial

**P0 passed. The trial stopped at P1-5.** An ordinary user could not execute a copy of TV-D’s own loader from either test directory. The shell returned the same error for the original RPM and candidate controls. This leaves the compatibility of the candidate build **unverified**. TV-D retained its original installed system.

## P0 delivery verification

The hardware serial and model matched the [Task 24 registration](../task24/tv_glibc_facts.md) on both connections. The block inventory and device path confirmed USB disk D01 and partition V01. The private record includes the last 30 matching kernel messages. TV-D automatically mounted V01 as exFAT with execution disabled. The delivery was present in the first requested directory. The controller checked the mount and directory again after reboot.

| Check | Result |
| --- | --- |
| On-device verification | All 23 manifest entries passed. The original main RPM matched the independent reference SHA-256. The first report line identified build 1.119.relro2. |
| Extracted pairs | All four sizes and SHA-256 values matched the supplied references. The TV checked the files directly on V01. |
| Native build report | All nine package file-list comparisons reported zero differences. All four files had zero trailing bytes. Only the candidate loader contained the configuration string. |
| Section comparison | The server report showed an additional `.hash` section in both candidate files. Its cause and memory impact remain unverified. |

The package and section comparisons above come from the supplied build report. The build configuration digest was not independently verified. The host received the two permitted text files and the command results. All RPMs and extracted binaries stayed on the device side.

## P1 installed files and persistence

The installed glibc packages were G01 and G03, both version 2.40, release 1.119, armv7l. The loader and libc still matched their Task 24 digests. Both fell into **case (b)** against the original RPM. The three additional ELF samples also differed in length and SHA-256. The specific processing responsible for the differences remains unverified.

| Object | TV-D bytes | Original RPM bytes | Candidate control bytes | TV-D SHA-256 vs original |
| --- | ---: | ---: | ---: | --- |
| R01 loader | 179,468 | 212,672 | 226,804 | Different |
| R02 active libc | 1,429,552 | 1,853,180 | 1,869,620 | Different |
| R05 | 312,676 | 387,012 | — | Different |
| R06 | 13,664 | 19,084 | — | Different |
| R07 | 13,664 | 18,608 | — | Different |

For R05–R07 the comparison used the original package's file metadata and the live files selected from the installed file list. The root mount reported a read-write overlay with lower, upper and work directories. A new marker survived one verified boot ID change with its SHA-256 intact. The controller removed the marker and verified its absence. This establishes persistence for the tested path across that reboot.

## P1-5 direct loader controls

The controller copied each loader and libc pair into its own subdirectory, checked the copies against the source digests and requested a root directory listing through the copied loader with its matching library path. It verified UID 5001 for each invocation. Both test locations accepted file creation and lacked the `noexec` mount option. The second location used a separate filesystem.

| Attempt | Writable location | TV-D copy | Original RPM pair | Candidate pair |
| --- | --- | ---: | ---: | ---: |
| 1 | T01, tmpfs | 126 | 126 | 126 |
| 2 | T02, VDFS | 126 | 126 | 126 |

All six invocations returned **Operation not permitted** before producing a directory listing. The failed TV-D control in the second location met the mandatory stop condition. The error alone does not identify the enforcement mechanism or establish whether a package installation would work.

## Release and remaining scope

The controller removed all test copies and verified that both temporary directories were absent. It turned off elevated access, confirmed UID 5001, disconnected from TV-D and released both locks. The existing automatic USB mount was left in place.

The stop preceded the system backup, RPM transaction and configuration changes. No rollback was needed. No memory captures or cache drops were performed. Playback, crash counts, startup timing, sharing, differences between the three states and comparison with the D1 ceiling remain **unverified**.

The private Task 25 records contain the delivery path, mount options, installed package list, original RPM metadata, checksums, exact command outputs and cleanup receipts. Earlier attempts before delivery placement are preserved in the [previous P0 report](https://github.com/lhmax2010/glibc_optimization/blob/c1458f116b5e60f31204a3008ef0cc1c6ba32a4f/docs/pm/task25/README.md).
