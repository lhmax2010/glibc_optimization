# TV-D execution controls and the glibc installation decision

**Execution after RPM installation remains unverified.** The system loader accepted a direct invocation. The same no-op executable ran from the root overlay and failed on temporary storage, even when the copies had identical contents, mode, ownership and visible extended attributes. These controls establish a location-dependent outcome on TV-D. They do not establish that a replacement system loader would be accepted during boot.

## Environment and method

The controller matched both identifiers in the [TV-D registration](../task24/tv_glibc_facts.md). The kernel listed capability and Smack as active security modules. The security filesystem exposed the integrity and module-list entries. The running kernel configuration file was absent, so individual build options remain unverified. The private record contains the kernel command line, mount options and attribute names and values.

The root overlay, T01 (tmpfs) and T02 (VDFS) were mounted read-write. None listed the no-execution option. T02 was inspected for mount options only. Its earlier loader result is recorded in [Task 25](../task25/README.md).

All eight commands ran as UID 5001. R01 and R02 designate the installed loader and libc. C01 lists the root directory and C02 is a no-op executable. The controller verified each copy against its source using SHA-256. The loader-pair tests used copies of the installed binaries, with the library path set to the pair's directory. A successful listing verifies the command outcome. The loaded libc pathname was not independently sampled during these short commands.

## Execution results

The attribute column compares the complete set returned by the installed attribute viewer with the corresponding source. The Smack label reader provided a separate check. A01 denotes the access label. A02 denotes an additional process-name attribute visible on the archive copies. Each source exposed A01 only.

| Case | Location and object | Copy method | Executable and exit code | Visible attributes vs source | New kernel records | Matching kernel keywords |
| --- | --- | --- | --- | --- | ---: | --- |
| D2-1 | System R01 invoking C01 | Original | Yes, 0 | Source | 5 | No matching denial |
| D2-2 | System C01 | Original | Yes, 0 | Source | 18 | No matching denial |
| D2-3 | T01 C02 | Ordinary, UID 5001 | No, 126 | A01 changed | 23 | Verification fail, not signed |
| D2-4 | T01 C02 | Archive, root | No, 126 | A01 retained, A02 added | 15 | Verification fail, not signed |
| D2-5a | Root overlay C02 | Ordinary, root | Yes, 0 | A01 changed | 38 | No matching denial |
| D2-5b | Root overlay C02 | Archive, root | Yes, 0 | A01 retained, A02 added | 16 | No matching denial |
| D2-6a | Root overlay R01 and R02 invoking C01 | Ordinary, root | Yes, 0 | A01 changed on both | 7 | No matching denial |
| D2-6b | Root overlay R01 and R02 invoking C01 | Archive, root | Yes, 0 | A01 retained, A02 added on both | 15 | No matching denial |

Both T01 failures produced “Operation not permitted” in the shell. Each corresponding kernel message identified the exact tested pathname. The T01 archive control failed, so it did not qualify for a loader-pair test. Both overlay pairs and the system loader produced the same listing as C01.

Before each execution the controller recorded the kernel log line count and the final timestamp with its occurrence count. The ring buffer rotated, so the controller located that boundary in the second read and retained only subsequent messages. Record counts include unrelated activity and privilege transitions. Only matching messages support the denial findings.

## Interpretation

1. **Extended attributes.** Keeping the original A01 value was insufficient on T01. Changing A01 still permitted execution on the overlay. Archive mode retained A01 but introduced A02, so exact reproduction of the source attribute set remains unverified. The observations cannot exclude additional attribute checks.
2. **Location and filesystem.** D2-4 and D2-5b matched on SHA-256, mode, UID, GID and the full visible attribute set. Their execution outcomes differed. The experiment changed both path and filesystem, so it cannot distinguish mount policy, filesystem type, path rules or other location-specific metadata. The kernel's signing diagnostic is evidence for the two T01 denials only.
3. **RPM installation.** Unverified. The candidate RPM payload differs from the installed pair. The controls did not exercise RPM-created metadata, the final system paths, startup by the system manager or reboot. A decision requires evidence of the final files and attributes produced by the package transaction, policy acceptance of those exact binaries, and successful startup and recovery on a recoverable test image. These observations alone do not establish that the installation is safe.

## Cleanup

The controller verified removal of all eight copies and five test directories. No package installation, system configuration change, policy change or reboot occurred. It verified ordinary UID 5001 before targeted disconnect. The immediate status query still showed an online device. The controller released the locks before confirming disconnect, then reacquired both locks and verified the target was absent. The private record contains both status checks.
