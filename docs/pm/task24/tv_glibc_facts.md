# TV-D glibc and filesystem observations

TV-D runs **glibc 2.40, release 1.119**. Its image build identifier differs from TV-B. The active loader and libc each have the same SHA-256 as the corresponding TV-B file recorded in Task 20. TV-B therefore remains the reference for these two binaries. The root filesystem has a writable overlay in the observed mount namespace.

## Package and live files

The installed package query and the package information query agree on G01. The private record retains the full package identifier, build date, source RPM, resolved filenames, GNU build IDs, SHA-256 values and the matching lines from the image metadata search. Five files under the system configuration directory yielded seven matching lines. The device registration uses both the onboard storage serial and the device-tree model.

| Alias | Role | RPM file list | Live filesystem and identity |
| --- | --- | --- | --- |
| R01 | ARM loader | Listed | Regular file. The ELF file inspection reported GNU build ID I01. Its SHA-256 matches the TV-B loader. |
| R02 | Active libc 2.40 | The ABI 6 link is listed | The link resolves to the ordinary versioned file. Both names report GNU build ID I02. The resolved file's SHA-256 matches TV-B libc. |
| R03 | Alternate performance build of libc 2.40 | Listed | Absent from the live library directory, including as a symbolic link. No build ID was available for this entry. |
| R04 | Allocator debugging helper | Identified by directory inspection | A separate helper library. The directory contained one full libc implementation. |

The RPM inventory includes R03 and omits the ordinary versioned target of the ABI link. The directory inspection and process mappings establish which file was active. The observations do not establish why the package inventory and visible files differ.

## Process mappings

| Alias | Selection evidence | Loader | libc |
| --- | --- | --- | --- |
| P01 | System manager, PID 1 | R01 | R02 |
| P02 | Active audio service, using its reported main PID | R01 | R02 |
| P03 | Foreground application, confirmed by the running application list | R01 | R02 |

For each process, the loader and libc pathnames and inode numbers in its memory map matched the resolved files inspected on disk. All three used the same pair. The library directory resolves through a symbolic link into the user-space system tree.

## Mounts

The table includes every overlay and EROFS entry in the captured mount table, along with the requested data mount. The library directory and the user-space system tree had no separate mount entries.

| Alias | Mount role | Filesystem | Mount mode |
| --- | --- | --- | --- |
| M01 | Image mount A | EROFS | Read-only |
| M02 | Image mount B | EROFS | Read-only |
| M03 | Root | Overlay | Read-write |
| M04 | Additional overlay | Overlay | Read-write |
| M05 | Product tree | Overlay | Read-write |
| M06 | Optional data tree | VDFS | Read-write |

M03 reported a lower layer, an upper directory and a work directory. The read-write flag describes the mount. The inspection used no write probe and provides no evidence about persistence across reboots or write permission for a particular service.

## Package utility and collection scope

The file-type query identified U01 as an executable POSIX shell script in ASCII text. The RPM file-owner query returned G02, version 1, release 1. The inspection read metadata only and did not invoke U01.

The controller verified both identifiers before requesting elevated access. It completed the queries without changing the TV configuration or rebooting, turned off elevated access, confirmed ordinary UID 5001 and verified targeted disconnect. The private Task 24 record contains the alias key and raw query evidence.
