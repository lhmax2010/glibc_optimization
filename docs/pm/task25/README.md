# TV-D shared RELRO installation trial

**P0 stopped before installation.** After reinsertion, TV-D detected USB disk D01 and automatically mounted partition V01. The required delivery directory and verification files were missing from the visible volume. Both hardware identifiers matched the [Task 24 registration](../task24/tv_glibc_facts.md).

## Retry after reinsertion

| Check | Verified observation |
| --- | --- |
| Device detection | The partition table and block inventory showed one new disk and one partition. The device path confirmed USB attachment. The private log retains the last 30 matching kernel messages. |
| Mount | V01 was already mounted as exFAT with execution disabled. The controller left the automatic mount in place. |
| Delivery search | The controller checked both media roots and the mount table, then searched the mounted volume recursively. It counted 3,066 regular files. The directory check and filename searches found no delivery directory, build report, checksum manifest or glibc RPM. |
| Release | The controller turned off elevated access, verified UID 5001, disconnected from TV-D and released both locks. |

The delivery checksums and build comparison remain **unverified**. P1 through P4 did not run. The controller made no installation or configuration changes and requested no reboot. No rollback was needed. No memory samples were collected and no cache drops were issued. Playback, loader compatibility, sharing and memory savings remain **unverified**.

## Earlier checks before reinsertion

The controller could not locate an external storage device during the two earlier connections.

| Check | Observation |
| --- | --- |
| Mounted filesystems | Two sessions starting 152 seconds apart returned identical lists of 38 mounts. The media directory was an empty temporary filesystem. Neither the shell nor the system manager showed an external storage mount. |
| Storage inventory | The partition table and block-device list showed no USB storage disk. |
| Delivery verification | Unverified. The build report, manifest, package checksums and extracted files were unavailable. |
| Installation and rollback | No package or configuration changes were made. The controller requested no reboot. Rollback was unnecessary. |
| Memory and playback | Unverified. No baseline, disabled or enabled samples were collected. No cache drops were issued. |
| Release | At the end of each session the controller turned off elevated access, verified UID 5001 and disconnected from TV-D. |

The private P0 record retains the mount and storage inventories, search results, command log and cleanup receipts. P1 requires a visible delivery directory and a successful on-device verification of its contents.
