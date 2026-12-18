# TV-D overlay rollback and shared RELRO trial

**TV-D is running stock glibc 2.40-1.119 again. Strict metadata restoration fell short on one directory.** The runtime hashes, package versions and scoped upper tree matched the pre-install records. A01 was restored with its original inode. Its parent D01 retained one additional extended attribute on the separate data mount. Both RPM verification commands reported differences from the original packages.

With sharing disabled, median system Pss increased by **8,238 KiB at idle** and **7,495 KiB in playback** relative to stock. The policy prerequisite for enabling sharing was absent. Savings from shared RELRO remain **unverified**.

## Delivery and rollback scope

TV-D matched both [registered identifiers](../task24/tv_glibc_facts.md) before privilege elevation on each connection. The TV verified all 23 delivery digests. The build marker identified 1.119.relro2. The four extracted runtime files and the original main package matched their independent references. The device performed all delivery checks. The RPMs and extracted payloads stayed on the device side.

R1 confirmed read and search access to the upper directory of the active root overlay. R2 checked the 351 paths listed by installed packages G01 and G03, including their parents, directory aliases and the database tree. The expanded inventory covered 510 distinct upper pathnames, including auxiliary checks. Five existed, all directories. The attribute viewer showed no opaque marker on those directories. The inventory contained no whiteout character devices.

| Scope | Observation before rehearsal | Consequence for recovery |
| --- | --- | --- |
| 350 package paths on the root overlay | No corresponding upper entries | Only entries introduced by the trial qualify for removal. Absence in the upper tree alone does not establish presence in the lower tree. |
| One package directory D01 | Directory on separate writable data mount M06 | An upper-tree comparison cannot detect changes here. |
| A01, the auxiliary cache in D01 | Existing regular file on M06, also in the [314-entry inventory](../task25/README.md#p1-6-backup-and-restore-checks) | Its contents and attributes require a separate check. |
| Package database | M06, one directory and 19 files | Database rollback is independent of upper-tree rollback. |

The installed package's post-uninstall action invokes the cache builder. In upstream glibc 2.40, [the cache builder can request an auxiliary save](https://github.com/bminor/glibc/blob/glibc-2.40/elf/ldconfig.c#L1231-L1237) and [the writer can rename a temporary file over the existing cache](https://github.com/bminor/glibc/blob/glibc-2.40/elf/cache.c#L992-L1027). The candidate transaction did replace A01. The retained original remained intact.

## R3 document rehearsal

The controller backed up an unrelated 827-byte license document and checked its digest against the read-only image. It appended a marker through the merged mount and created a second, previously absent file. It verified both upper copies by digest and confirmed that the lower document was unchanged. The controller removed just those two entries and their two new empty parent directories, then requested a reboot.

| Check after a changed boot ID | Result |
| --- | --- |
| Document content and type | Original SHA-256 and size, regular file |
| Mode and numeric owner | Unchanged, 0644 and UID/GID 0/0 |
| Smack reader and visible extended attributes | Complete outputs matched |
| New path and new upper parents | Absent |
| R2 inventory | All 510 upper records matched. The 26 separately checked data-mount records matched on path, type, mode and inspected overlay flags. |

The result applies to these two inactive files across one reboot. [Linux OverlayFS documentation](https://docs.kernel.org/filesystems/overlayfs.html#changes-to-underlying-filesystems) describes live changes to a backing filesystem as unsupported, with undefined overlay behavior. It allows offline upper-tree changes. This rehearsal does not establish that an in-use loader, database or generated cache can be recovered by the same operation.

## P2 installation and controls

The first session completed the stock measurements and an RPM dry run. The dry run returned zero with a post-transaction plugin warning. The continuation used the approved 180-minute window, rechecked the delivery and matched all 314 pre-install entries to the stock manifest. It retained the six stock readings. Before installation the controller verified the two rescue digests and held a root shell open across the upgrade. It also verified a saved-runtime command and an RPM query through the shell wrapper.

The TV installed only G01 and G03 with a normal RPM upgrade, without force or dependency overrides. The transaction returned zero. Both packages reported 2.40-1.119.relro2. The two runtime hashes matched the delivered candidate and the Smack access labels matched stock. A fresh UID 5001 shell listed the root directory successfully before reboot. The 46 new kernel log lines showed no execution denial for that check. Neither selection file nor cache directory was present during the disabled trial.

### Separate data mount

The controller recorded A01 before touching it, then retained it by hard link on M06. Both names resolved to inode 24 with link count two. An emergency copy for an in-place overwrite matched the original digest but differed in visible attributes. That copy was never used for restoration.

| A01 observation | Bytes | Inode | Link count | SHA-256 compared with original |
| --- | ---: | ---: | ---: | --- |
| Before retention | 154,345 | 24 | 1 | Match |
| Installed path after upgrade | 154,403 | 31532 | 1 | Different |
| Retained original after upgrade | 154,345 | 24 | 1 | Match |
| After restoration and at release | 154,345 | 24 | 1 | Match |

### Functional checks

All four launches of the verified [Task 21 clip](../task21/dedicated_tv_allocator_ab.md) reached video sink EOS within 630.3 ± 2 seconds of MFC STREAMON. The decoder and sink events matched the media service PID. S01–S03 were running during each playback.

| Boot and purpose | STREAMON to EOS (s) | Idle / playback sweeps | Regular dump files before / after |
| --- | ---: | ---: | ---: |
| Stock baseline | 630.291 | 3 / 3 | 0 / 0 |
| Candidate functional check | 630.405 | 0 / 0 | 0 / 0 |
| Candidate disabled measurement | 630.251 | 3 / 3 | 0 / 0 |
| Restored stock check | 630.250 | 0 / 0 | 0 / 0 |

Nineteen inventories of the same six dump directories found no regular files. Other crash destinations are unverified. S01 is demand-started. Its stop hook left the unit failed after playback in all four runs, including stock. F06 appeared during the initial stock run and was already in the failed set before installation. Five units showed failure early in the last stock boot. F06 reappeared before release, bringing the failed set back to the same six units seen immediately before installation.

### Memory measurements

Every one of the 12 sweeps followed successful execution of `sync` and `echo 3 > /proc/sys/vm/drop_caches`. Idle offsets are seconds since boot, playback offsets seconds since MFC STREAMON. The collector checked process start times before and after each read. System Pss sums all VMAs in the stable, readable records. A separate pass over the raw records reproduced every Pss total. The readable column counts nonempty smaps. No values were imputed.

The [scanner](../../../tools/relro_scan/scan.py#L331-L405) used ARM program headers read on TV-D for each runtime. It matched mapped paths and accepted aliases with a unique device and inode match within the sweep. The RELRO subtotal excludes unattributed mappings.

| Runtime | Scenario | Start (s) | PIDs attempted / stable / readable | Library paths matched / observed | Pss (KiB) | RELRO Private_Dirty (KiB) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Stock | Idle | 481.67 | 325 / 324 / 108 | 1253 / 1256 | 398,920 | 96,628 |
| Stock | Idle | 530.67 | 327 / 326 / 107 | 1253 / 1255 | 396,071 | 95,668 |
| Stock | Idle | 580.60 | 326 / 325 / 106 | 1253 / 1255 | 392,585 | 94,608 |
| Stock | Playback | 60.14 | 331 / 329 / 107 | 1306 / 1308 | 450,246 | 98,660 |
| Stock | Playback | 300.28 | 326 / 326 / 108 | 1306 / 1308 | 450,470 | 98,680 |
| Stock | Playback | 600.26 | 327 / 326 / 107 | 1306 / 1308 | 450,343 | 98,660 |
| Disabled | Idle | 481.34 | 323 / 322 / 108 | 1253 / 1256 | 407,405 | 96,632 |
| Disabled | Idle | 530.59 | 323 / 322 / 107 | 1253 / 1255 | 404,309 | 95,672 |
| Disabled | Idle | 580.72 | 322 / 321 / 106 | 1253 / 1255 | 400,920 | 94,604 |
| Disabled | Playback | 60.15 | 330 / 329 / 107 | 1292 / 1308 | 457,498 | 98,596 |
| Disabled | Playback | 300.19 | 326 / 325 / 107 | 1292 / 1308 | 458,196 | 98,596 |
| Disabled | Playback | 600.24 | 329 / 327 / 107 | 1292 / 1308 | 457,838 | 98,596 |

### Disabled minus stock

The difference column subtracts the two scenario medians. The last column instead matches the three sampling times in chronological order. A positive value means more memory in the disabled build. All measurements are in KiB.

| Scenario | Metric | Stock median [range] | Disabled median [range] | Difference | Three matched differences |
| --- | --- | ---: | ---: | ---: | ---: |
| Idle | System Pss | 396,071 [392,585–398,920] | 404,309 [400,920–407,405] | +8,238 | +8,485 / +8,238 / +8,335 |
| Idle | RELRO Private_Dirty | 95,668 [94,608–96,628] | 95,672 [94,604–96,632] | +4 | +4 / +4 / -4 |
| Playback | System Pss | 450,343 [450,246–450,470] | 457,838 [457,498–458,196] | +7,495 | +7,252 / +7,726 / +7,495 |
| Playback | RELRO Private_Dirty | 98,660 [98,660–98,680] | 98,596 [98,596–98,596] | -64 | -64 / -84 / -64 |

The three readings per scenario came from one boot per build. Idle Pss fell by 6,335 KiB on stock and 6,485 KiB on the candidate during the sampling interval. The disabled increase was present at all six paired offsets. These observations cannot separate build differences, including the extra hash section, from between-boot variation or differences in process populations.

Unmatched library paths accounted for 8–12 KiB of read-only Private_Dirty per stock sweep and 8–64 KiB per disabled sweep. Their RELRO fraction is unknown. Restricting each pair to common attributed paths gave idle differences of −4 / −4 / −4 KiB and playback differences of −4 / −12 / −4 KiB. The playback result is sensitive to coverage. No reduction from page sharing can be inferred from the disabled run.

## P3 policy review

The loaded policy had zero entries with the required dedicated object prefix in 6,987 lines before and after rehearsal. [Patch 8](../../../patches/shared_relro/0008-arm-dedicated-smack-cache-labels.patch#L12-L74) checks the domain object label and transmute flag. The [reference provisioner](../task18/evidence/provision_policy.sh) adds subject-to-object rules. Enabling this design would require approved domain access and transmutation rules, a root-owned parent, private domain directories with matching owners and labels, and isolation checks before participating processes launch.

P3 was skipped under the policy condition. No experimental rules, selection file or cache tree were created. Enabled minus stock, enabled minus disabled, cache hits, fallback counts, startup time differences and the realized fraction of the [Task 23 D1 ceiling of 15,256–15,260 KiB](../task23/domain_capmask_bounds.md) are **unverified**. No scheduled stock or disabled samples were cut for time.

## P4 restoration

The database-only downgrade of G01 and G03 with `--oldpackage --justdb` returned zero. The controller renamed the retained original over the changed A01 on M06. It verified the digest, inode, link count, mode, owner, full Smack output and visible attributes, then removed the holding directory.

The installation added 429 entries in the 510-path upper inventory and two additional empty directories in the monitored subtrees. The removal plan matched the S2 minus S1 list exactly. It contained 343 regular files, two symbolic links and 86 directories. The scoped scan found no visible whiteout or opaque marker. Cleanup removed only new entries, with empty directories last. The wider inventory went from 87 to 518 and back to 87 entries before rescue cleanup. Paths, modes, recorded device fields and inodes in the restored tree matched S1.

The first reboot request through the saved runtime returned zero. After about 90 seconds the boot ID was unchanged, no jobs were pending and the merged view still showed the candidate hashes. The standard reboot request then produced a new boot ID within the reconnect window. Post-boot checks verified the stock hashes. A successful removal from the upper tree alone did not prove that the active runtime had changed.

| Restoration check | Verified result |
| --- | --- |
| Scoped upper inventory | All 510 records matched S1 after rollback and again at release. |
| File contents, link targets, types, modes, owners and Smack reader output | Matched for all 314 live records where applicable. All 39 originally absent paths remained absent. |
| Visible extended attributes | 313 of 314 matched. D01 retained an additional process-name attribute identifying the package manager. Its access label was unchanged. |
| Stock boot and playback | Successful. The final stock reboot after playback returned S01 to inactive with S02 and S03 running. |

D01 is an existing directory on M06 outside the upper tree. Removing attributes from this directory was outside the approved recovery procedure. The additional attribute remained at release. Its operational effect is unverified. Require a recovery plan covering directory metadata on M06 before repeating this trial.

## RPM database checks

The database lives on M06. Its logical checks and file inventory are distinct. The two post-rollback package listings matched across boots. The full listing contained 2,342 packages including G01 and G03 at 2.40-1.119. A separate name, version and release query for G01 also returned 2.40-1.119. The database file metadata dump matched the two original RPMs for all 351 paths. Byte equality of database files was neither required nor established.

| RPM verification | Exit | Size, digest and time flags | Missing | Link flag | Time only | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| G01 | 1 | 33 | 3 | 1 | 0 | 37 |
| G03 | 1 | 254 | 36 | 0 | 1 | 291 |

Both verification reports reproduced on the final boot. All 287 size and digest differences, 39 missing paths and the link discrepancy were already visible before installation when compared with the original package records. The time-only entry matched on size and digest. Pre-install modification times were not captured, so the history of every timestamp discrepancy is unverified. Neither package passed a clean RPM verification.

### Physical inventory

Each populated cell gives bytes / inode / modification time in Unix seconds. The pre-install inventory captured names and modes only. Sizes, inodes and times for those 19 files are **unverified**. The first complete candidate inventory was taken during the functional boot. The downgrade column precedes the recovery reboot. The release column follows the final checks and lock cleanup.

| File | Before installation | Candidate | After database downgrade | Released |
| --- | --- | --- | --- | --- |
| DB01 | absent | 0 / 29375 / 1797600466 | 0 / 29375 / 1797600466 | absent |
| DB02 | present, fields unverified | 3448832 / 70 / 1797600476 | 3448832 / 70 / 1797602719 | 3448832 / 70 / 1797602719 |
| DB03 | present, fields unverified | 8192 / 60 / 1797600476 | 8192 / 60 / 1797602719 | 8192 / 60 / 1797602719 |
| DB04 | present, fields unverified | 3538944 / 67 / 1797600476 | 3538944 / 67 / 1797602719 | 3538944 / 67 / 1797602719 |
| DB05 | present, fields unverified | 8192 / 73 / 1797276197 | 8192 / 73 / 1797276197 | 8192 / 73 / 1797276197 |
| DB06 | present, fields unverified | 8192 / 65 / 1797276197 | 8192 / 65 / 1797276197 | 8192 / 65 / 1797276197 |
| DB07 | present, fields unverified | 49152 / 57 / 1797600476 | 49152 / 57 / 1797602719 | 49152 / 57 / 1797602719 |
| DB08 | present, fields unverified | 28672 / 58 / 1797600476 | 28672 / 58 / 1797602719 | 28672 / 58 / 1797602719 |
| DB09 | present, fields unverified | 139264 / 63 / 1797600476 | 139264 / 63 / 1797602719 | 139264 / 63 / 1797602719 |
| DB10 | present, fields unverified | 8192 / 55 / 1797276211 | 8192 / 55 / 1797276211 | 8192 / 55 / 1797276211 |
| DB11 | present, fields unverified | 26222592 / 61 / 1797600476 | 26218496 / 61 / 1797602719 | 26218496 / 61 / 1797602719 |
| DB12 | present, fields unverified | 622592 / 59 / 1797600476 | 622592 / 59 / 1797602719 | 622592 / 59 / 1797602719 |
| DB13 | present, fields unverified | 8192 / 64 / 1797276211 | 8192 / 64 / 1797276211 | 8192 / 64 / 1797276211 |
| DB14 | present, fields unverified | 712704 / 71 / 1797600476 | 712704 / 71 / 1797602719 | 712704 / 71 / 1797602719 |
| DB15 | present, fields unverified | 237568 / 66 / 1797600476 | 237568 / 66 / 1797602719 | 237568 / 66 / 1797602719 |
| DB16 | present, fields unverified | 135168 / 56 / 1797600476 | 135168 / 56 / 1797602719 | 135168 / 56 / 1797602719 |
| DB17 | present, fields unverified | 8192 / 68 / 1797276197 | 8192 / 68 / 1797276197 | 8192 / 68 / 1797276197 |
| DB18 | present, fields unverified | 8192 / 72 / 1797276210 | 8192 / 72 / 1797276210 | 8192 / 72 / 1797276210 |
| DB19 | present, fields unverified | 8192 / 62 / 1797276197 | 8192 / 62 / 1797276197 | 8192 / 62 / 1797276197 |
| DB20 | present, fields unverified | 8192 / 69 / 1797276206 | 8192 / 69 / 1797276206 | 8192 / 69 / 1797276206 |

DB01 was the only new database file. The lock had zero bytes and inode **29375** after installation and **29375** immediately after the database downgrade. The final check again found zero bytes and the same inode. No RPM process was running. The open-file query found no user and the scan of 3,934 descriptor links found no reference. The controller repeated the process, open-file and identity checks immediately before removal and verified absence afterwards. All 19 original names remained and no other new file was present.

## Release

The 180-minute budget included the gap between sessions. P4 began with about 106 minutes remaining, above the 40-minute reserve. Elapsed time through final disconnect was 96 minutes 6 seconds. The controller verified removal of the test clip, rescue and retention directories, checked the absence of experimental configuration and cache, disabled root access, verified UID 5001, confirmed targeted disconnect and released both project locks. **The USB drive can be removed.**
