# Route A review for a dedicated cache label

**Hold enablement.** The one proposed rule grants only the D01 subject label. Exclusive access by credential-eligible processes and reliable early boot ordering are both unverified. This study did not load a rule or introduce a provisioning unit or cache. The checks were read-only.

## Complete proposed delta

| Subject → object → permissions | Reason |
| --- | --- |
| L01 → C01 → `rwxat` | Read the manifest and image, write and publish temporary files, search the directory, retain append from the tested template and transmute new files to the dedicated object label. |

L01 is the Smack subject of D01. C01 is a new object label derived from the credential key with the dedicated prefix. This is one volatile allow rule. There is no grant for L02, a wildcard, the parent, a root domain or a pre-existing object. No lock permission is requested. Append is carried over from the tested template. Its strict necessity is unverified. Minimize it separately before deployment.

| Object | UID and GID | Mode | Access label | Transmute |
| --- | --- | --- | --- | --- |
| Existing volatile runtime mount | Unchanged | Unchanged | Runtime | Existing TRUE, unchanged |
| Private staging parent | Root and root | 0700 | Floor | Clear inherited flag on this new directory only |
| Published parent | Root and root | 0711 | Floor | Absent |
| D01 directory | Domain account and primary group | 0700 | C01 | TRUE |
| Published records and images | Domain owner, verify actual group | 0400 | C01 | No directory flag |

Use the dedicated-label loader from patches 0001–0008 plus product 0009. Exclude the same-label patch 0010. The loader requires matching real, effective and saved IDs and zero permitted, effective and inheritable capability sets. Secure execution stays excluded. The administrator's regular selection file selects exact SONAMEs. Provision only one domain key. Verify these properties against the candidate build before proceeding. [Directory and file tests](../../../patches/shared_relro/0008-arm-dedicated-smack-cache-labels.patch) and [product admission](../task23/product_port_plan.md) describe the checks.

## Read-only evidence and limits

Two reads around the access queries and a third after stock restoration gave the same sorted 6,987 policy rows. C01 appeared in none. The private decision matrix covers all 402 distinct subjects in the loaded policy, all 21 labels observed in a 317-process snapshot, special labels and C01 itself. There were 407 unique inputs. The device access helper returned zero for each of read, write, execute/search, append, transmute and lock for every input against C01. No cache or test object was created.

**An absent label makes the negative results inconclusive for future access.** Even Hat and C01 itself returned zero for C01. Controls against existing objects showed Hat read/search on Floor, an own-label positive result for L01, and Star denials. L02 has an explicit `rwxat` entry for L01 today. That entry names a different object. There is no general label-prefix inheritance or transfer via transmute. Only L01 would gain an explicit rule. The existing L02 → L01 permission would not confer access to C01 by transitivity. Access by privileged members of L02 requires separate treatment. The following distinctions prevent claiming that only eligible D01 processes can access the resulting files.

- Hat can have implicit read/search once C01 exists. Star as a subject is normally denied, while Star as an object has a different meaning. Floor is special as an object. No live Hat, Star, Huh or Web subject was observed. Floor was live. Recheck every special case against the actual provisioned object, including lock and any vendor extensions. A subject assigned C01 would have same-label access under the documented model. Never assign it to a process.
- Smack grants are label-wide. Of 62 live L01 processes, 30 matched the D01 UID and primary GID. Eight of those 30 had effective capabilities. On the separate restored boot, 21 of 30 passed the full credential screen. A process excluded by the loader might still have direct file access. Directory ownership limits ordinary cross-UID access but cannot distinguish same-UID processes sharing L01. The owner and privileged actors remain in the trust boundary.
- Effective MAC override and MAC administration require separate review. Administration can change labels or policy. Its presence alone does not demonstrate an ordinary file access override. The observed onlycap read returned no listed labels. Counted flags come from CapEff on process leaders. Kernel tasks are included. Actual effective authority for each actor, thread and namespace is unverified.

See the [kernel Smack documentation](https://docs.kernel.org/admin-guide/LSM/Smack.html) on label equality, special labels, transmutation and onlycap. The implementation on this image must be checked separately. The table is the complete union of special-label and effective-capability observations. E aliases identify one PID observation each. There were 254 observations with each capability, 255 in the union.

| Live label | Override | Admin | Count | Process aliases |
| --- | --- | --- | --- | --- |
| Floor | yes | yes | 213 | E002–E011, E015–E018, E020–E022, E024–E029, E032, E035–E045, E047–E050, E052–E053, E057–E058, E060–E075, E077–E080, E083–E097, E099–E101, E103–E120, E122–E183, E185–E202, E207–E212, E215, E217, E219–E226, E228–E231, E234–E236, E238–E242, E245, E247, E249–E250, E252–E253 |
| L01 | yes | no | 1 | E232 |
| L01 | yes | yes | 32 | E001, E012–E014, E019, E023, E030–E031, E033–E034, E046, E051, E054, E076, E121, E184, E203, E205–E206, E213–E214, E218, E227, E233, E237, E243–E244, E246, E248, E251, E254–E255 |
| L02 | yes | yes | 5 | E055–E056, E059, E098, E216 |
| Runtime | yes | yes | 1 | E204 |
| S011 | no | yes | 1 | E102 |
| S400 | yes | yes | 2 | E081–E082 |

## Boot order

The following observations use process start ticks divided by the measured 250 ticks/s. Service times use systemd monotonic timestamps in seconds. These are earliest surviving processes in a snapshot. They cannot exclude an earlier exited process. Process creation is not the time a credential was acquired.

| Alias or event | First stock boot | Restored process check | Evidence |
| --- | --- | --- | --- |
| Z01 | 1.372 | 1.500 | Earliest matching account and label in the sample. Nonzero capability mask, outside admission. |
| Z02 | 4.312 | 4.420 | Earliest zero-effective-mask member, in init.scope. Full screen passed on restored boot. |
| Local filesystems target | 5.368 | Unverified | ActiveEnterTimestampMonotonic |
| U01 | 5.588 | 5.216 | First observed matching service process. Manager start at 5.656 on first boot. |
| U02 | 6.208 | 5.612 | Second matching service process. Manager start at 6.293. |
| U03 and U04 | 11.392 and 11.400 | 12.376 and 12.400 | U04 orders after U03. |
| System initialization and basic targets | 13.135 and 14.644 | Unverified | Both are too late for the early processes. |

The image did not provide systemd-analyze on PATH. Unit text, cgroups and systemctl show supplied the data. U01 has default dependencies disabled and orders after its slice. U02 also disables defaults. The security services inspected started at 8.861 and 9.112 seconds, after U01. Neither proved policy completion. Two guessed policy units and a standalone Z02 unit lacked a loadable fragment. No verified policy-ready service or reliable before-edge for init.scope was found.

**A universally early oneshot is unverified.** The preferred root oneshot would be pulled into the initial system initialization transaction. It would have default dependencies disabled, require volatile storage and a platform-certified policy-complete event, order after both and before the zone spawner and all selected service, socket and path activation targets. It must be part of the initial transaction. A basic-target or local-filesystems-only ordering cannot cover Z02. Record actual completion before each selected process, and require an acyclic graph. Do not ship an ordering based on guessed names.

The fallback requires a separately authorized late experiment. After policy stabilization and checks, stage the cache and restart only approved, restart-safe D01 services under both off and on conditions in the same sequence. Check new PID start times, loader admission and mappings. Exclude pre-existing clients, zone children and anything without safe restart approval. This measures a subset after restart, with different lifetime and residency. Recompute the ceiling for the subset. It cannot establish boot-wide savings or startup impact.

## Proposed library selection

Rank by the sum of five state-specific D01 ceilings only for sorting. The top 30 sum to 8,988 KiB **in each separate state**, about 61.3% of the historical 14,660–14,664 KiB domain ceiling. All 30 have the same individual bound across the five states. Start with the first library for a gated fixture, then expand only to accepted, matched entries. These numbers are upper estimates on earlier images. No present-device saving was measured.

The [historical reducer](../task23/evidence/domains.py) and [ceiling function](../task22/evidence/domain_analysis.py) use stable matching UID and label with zero effective capabilities. For a library with n mappers and B KiB of self-relative pages, take the smaller of B × (n − 1) and the sum over processes of min(B, measured RELRO Private_Dirty). Replaying the [Task 29](../task29/README.md) domain selection over the five snapshots gave 14,664, 14,664, 14,660, 14,664 and 14,664 KiB in idle, playback, long idle, multi-app and post-playback order. GID and all capability sets were unavailable historically. Recompute with live admitted membership, matched ELF hashes and exact SONAMEs. Do not add overlapping optimizations or different states.

| Rank | Library | KiB per state |
| --- | --- | --- |
| 1 | L1253 | 3,268 |
| 2 | L1252 | 1,144 |
| 3 | L973 | 448 |
| 4 | L1633 | 340 |
| 5 | L1530 | 300 |
| 6 | L983 | 300 |
| 7 | L2420 | 240 |
| 8 | L1928 | 216 |
| 9 | L1054 | 200 |
| 10 | L1487 | 200 |
| 11 | L1539 | 200 |
| 12 | L2113 | 192 |
| 13 | L2504 | 192 |
| 14 | L2112 | 132 |
| 15 | L1515 | 112 |
| 16 | L01 | 104 |
| 17 | L1019 | 100 |
| 18 | L1029 | 100 |
| 19 | L1056 | 100 |
| 20 | L1160 | 100 |
| 21 | L1501 | 100 |
| 22 | L1533 | 100 |
| 23 | L1538 | 100 |
| 24 | L1637 | 100 |
| 25 | L1708 | 100 |
| 26 | L1783 | 100 |
| 27 | L1917 | 100 |
| 28 | L2068 | 100 |
| 29 | L2299 | 100 |
| 30 | L2385 | 100 |

## Proposed trial, subject to a separate decision

1. Obtain PM and security-owner approval for the one rule, the trusted actors, the package, the actual timing path, test fixtures, restart list and recovery window. Confirm hardware identity, both locks, original RPM set, file and link hashes, attributes and policy. Save loaded rules and all policy files with hashes. Keep recovery media available. No changes to pre-existing policy files or labels.
2. Verify package inventories, performance payload and link text offline. Take a clean stock sample and a pre-install upper inventory. Preserve the separate auxiliary original by hard link and check its inode and digest. Prepare a rescue runtime and retained root shell. Install only the matching packages with selection absent. Require immediate ordinary-shell success, matching build IDs, ownership, attributes and fresh service device/inode checks. Record all upper additions. Stop on unexpected differences.
3. Boot disabled, check services and dumps and measure the reference. For the authorized path, stage on fresh volatile storage under a root-only parent. Validate its exact owner, type, mode, label and flags, create only the selected child, set its label and transmute and verify both by descriptor. Apply only the reviewed volatile delta. Compare canonical rules and on-disk hashes. Publish by an atomic same-filesystem rename after verification. On failure keep the selection absent.
4. Repeat the complete subject matrix and credentials review with a real C01 object. Reconcile special subjects and test at the file level. Require same-domain publication and consumption, correct private fallback for absent, corrupted or mismatched inputs and read-only protection. Check cross-label same UID, different UID, capable, secure and changing-credential clients, direct directory traversal and file access, address disclosure, retained mappings and shutdown. Require synthetic fixtures and a clean teardown. No unauthorized direct access or cache use is acceptable.
5. Only after all gates pass, provision the reviewed selection and start fresh clients. For both conditions use equal timing, three idle and three hardware-verified playback observations per boot with sync and cache drop before each. Measure per-library mapped and shared pages, hit and fallback counts, cache footprint, RELRO private dirty, system Pss, startup, CPU, EOS, failures and dumps. Report boot-level medians and ranges. Require monotonic ordering evidence per boot.
6. Stop and roll back on a policy delta beyond the single entry, a missing check, unauthorized access, a changed trust boundary, ordering or layout mismatch, new critical failure, dump, playback failure or insufficient recovery time. Do not broaden permissions. If reconnection after reboot fails within six minutes, stop for USB image recovery.
7. Remove selection, fixtures and trial-only boot integration. Reboot to clear volatile rules, handles and cache. Confirm absence and exact policy restoration. Restore package records using the original database-only transaction. Restore the separate retained file if changed. Use the reviewed upper-inventory rollback only on owned additions with exact identity checks. Preserve all pre-existing entries. Follow the established single-attribute and empty-lock checks. Reboot, verify stock RPM and verification outputs, all 314 entries and 39 absences, link, mapped runtime, upper inventory, policy, services, dumps and playback. Remove verified temporary artifacts, turn root off, check UID 5001, disconnect and release locks.
8. Estimated reservation is 360 minutes for an initial test with three disabled and three enabled boots. Allow 40 minutes for entry and stock control, 35 for installation, 60 for preparation and isolation, 150 for six measured boots at about 25 minutes each, 15 for contingencies and 60 for recovery and verification. Reassess before each stage. Preserve the recovery allocation when shortening measurement. This estimate assumes approved early ordering or an approved subset and includes no policy redesign time.
