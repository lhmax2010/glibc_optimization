# TV-D shared RELRO installation trial

**The candidate passed P1-5. The trial stopped at P1-6 before installation.** All three loader pairs used their intended libc. The backup matched file contents, permissions and ownership, but all six package directories gained a Smack transmute flag. A restore rehearsal reproduced the discrepancy. TV-D still runs its original glibc. System startup with the candidate and its memory impact remain **unverified**.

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

## Earlier P1-5 controls on temporary storage

The controller copied each loader and libc pair into its own subdirectory, checked the copies against the source digests and requested a root directory listing through the copied loader with its matching library path. It verified UID 5001 for each invocation. Both test locations accepted file creation and lacked the `noexec` mount option. The second location used a separate filesystem.

| Attempt | Writable location | TV-D copy | Original RPM pair | Candidate pair |
| --- | --- | ---: | ---: | ---: |
| 1 | T01, tmpfs | 126 | 126 | 126 |
| 2 | T02, VDFS | 126 | 126 | 126 |

All six invocations returned **Operation not permitted** before producing a directory listing. The failed TV-D control in the second location met the mandatory stop condition. The error alone does not identify the enforcement mechanism or establish whether a package installation would work.

## Resumed trial on the root overlay

The first shell query matched both Task 24 identifiers. The controller repeated P0 on the existing automatic mount. All 23 checks passed again, including the independent digest check for the original main package. The first report line identified build 1.119.relro2. The four extracted objects matched their expected lengths and digests. The trial reused P1-1 through P1-4 above.

### P1-5 loader and libc selection

Following the [Task 26 controls](../task26/README.md), the controller made ordinary copies in separate directories on the root overlay. All six copy digests matched. Each loader ran C01 to list the root directory and C03 to report its own memory maps. The mapping check required the only libc pathname in C03 to match that pair's copy. All commands ran as UID 5001.

| Pair | C01 exit | C03 exit | C03 mapped the matching libc | New kernel lines for C01 / C03 |
| --- | ---: | ---: | --- | ---: |
| TV-D installed files | 0 | 0 | Yes | 47 / 11 |
| Original package | 0 | 0 | Yes | 14 / 36 |
| Candidate package | 0 | 0 | Yes | 2 / 6 |

The candidate then ran C01, C04 (environment listing) and C05 (date). All three returned 0. Their kernel windows contained 21, 34 and 6 new lines respectively. For each of the nine invocations the controller recorded the initial line count, timestamp and occurrence index, then retained only messages after the matched boundary. No window contained a matching verification denial. Counts include unrelated events. The controller verified removal of the test tree.

### P1-5b optional sharing check

Skipped. The cache parent and selection file were absent. [Patch 8, lines 12–47](../../../patches/shared_relro/0008-arm-dedicated-smack-cache-labels.patch#L12-L47) requires a pre-existing root-owned parent and a domain directory with validated ownership, mode, object label and transmute flag. The loader opens that directory. Provisioning belongs to a [separate policy service](../task23/product_port_plan.md#admission-and-configuration). A selection file alone cannot supply those prerequisites. No configuration or policy was changed. Cache hits, sharing and the installed loader's runtime treatment of a selection file remain **unverified**.

### P1-6 backup and restore checks

The installed packages and the two corresponding candidate RPMs listed the same 351 paths. Of these, 303 were regular files, three were symbolic links, six were directories and 39 were absent on TV-D. The absence list is part of the recovery record. The controller also included the live libc target outside the package list and an auxiliary cache file. This brought the comparison to 314 existing entries.

| Check on persistent backup B01 | Result |
| --- | --- |
| Regular file SHA-256 | 305 of 305 matched |
| Link targets | 3 of 3 matched |
| Type, permissions, UID and GID | 314 of 314 matched |
| Smack access labels | 314 of 314 matched |
| Complete Smack label reader output | 308 of 314 matched. All six directories gained the transmute flag. |
| Extended attributes visible to the attribute viewer | 313 entries gained a process-name attribute. Six gained the transmute flag. Three gained an explicit access attribute with the same effective access label. These sets overlap. |

Archive copying to a second location on the persistent overlay and explicit preservation of all attributes both reproduced the directory discrepancy on a sample. Copying the B01 sample back into a scratch tree also reproduced it. The installed archive tool reported that extended attribute support was unavailable. Its test extraction changed the access labels of all three sampled objects.

The backup could therefore reproduce the tested bytes but failed the required Smack comparison. Before a system trial, demonstrate that a supported backup and restore method reproduces the source metadata in a scratch tree and accounts for the 39 originally absent paths. Installing the original RPM alone would also leave the image-specific differences in P1 unresolved.

## Release and remaining scope

A second inventory of the live 314 entries matched the initial hashes, link targets, modes, owners, label reports and visible attributes. The 39 missing entries remained absent. Both installed packages still reported 1.119 and the two runtime digests matched the retained TV-D record. The controller verified removal of the test and backup trees and absence of the selection file and cache parent. It switched off root access, verified UID 5001, confirmed targeted disconnect and released both locks. The automatic USB mount remained in place. The trial no longer needs the USB drive.

No package transaction, configuration change or reboot occurred in this resumed session. P2 and P3 were not started. P4 package rollback was unnecessary. Recovery through a retained shell, post-install checks, boot, playback, crash counts, memory and startup comparisons, and the D1 prediction remain **unverified**. No memory sample or cache drop occurred.

The private records contain the command log, per-invocation output and kernel deltas, manifests, backup comparisons and cleanup receipts. Earlier delivery attempts are preserved in the [previous P0 report](https://github.com/lhmax2010/glibc_optimization/blob/c1458f116b5e60f31204a3008ef0cc1c6ba32a4f/docs/pm/task25/README.md).
