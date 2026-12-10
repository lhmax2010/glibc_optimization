# Shared RELRO on the armv7l reference loader

## Prototype and independent controls

The prototype is a separate patch against public Tizen glibc (tizen_base `d560c22199256bfa7e581e28534aaafa9ec5cddf`). GBS built the patched loader and its companion libc for armv7l. The control and treatment use this same pair. Each worker explicitly invokes the staged loader. Selection requires a listed ELF SONAME, an explicit enable tunable and a private directory owned by the calling UID. Secure execution skips the feature. The normal kernel-chosen first mapping supplies the preferred address; later execs offer a non-fixed hint. A collision leaves the library at the kernel-selected address. [Loader patch](../../../patches/shared_relro/0001-arm-shared-relro.patch) · [Build and binary identities](evidence/build.json)

The first process completes normal relocation. It writes a temporary image, renames it and commits a separate record containing a tagged build identity, file size, boot ID, base, page size, extent and checksum. The fixture uses its native GNU build ID. The installed reference DSO has no GNU build-ID note. For an identified SONAME without a note the loader hashes the entire open ELF with SHA-256 on each enabled load, explicitly tags that form of identity, and checks it against the record. This cost is included in startup timing. Readers check the record, verify the complete image and compare full pages. A matching page is replaced only within the selected object's RELRO, with a read-only private mapping of the same file. Matching producer pages use the same backing. Differing pages retain their private contents. Normal glibc RELRO protection follows. The default is disabled. No system loader or installed package is replaced. [Implementation](../../../patches/shared_relro/0001-arm-shared-relro.patch) · [Execution environment and trust assumptions](evidence/README.md)

The synthetic fixture contains 51,200 four-byte pointer slots and verifies every slot. The linked file has 51 protected write pages, 50 with exclusively self-relative writes, and 51,203 R_ARM_RELATIVE entries across the DSO. In ARM linux-user testing the producer mapped 51 image pages and a separate follower matched the hint and all 51 pages. An absent directory, a one-byte image change and a one-byte boot-ID change each retained all 51 private pages, with the correct function result. These tests exercise loader behavior; they supply no reference-board Pss or latency samples. [Fixture](evidence/fixture.c) · [Host control outcomes](evidence/build.json) · [Functional check](evidence/host_check.py)

## Measurement design

Each cohort contains one, ten or thirty independent execs of the same worker. One process completes the workload before the other workers launch, giving a cold producer and up to 29 readers. Every worker stays alive for 20 seconds after validating the result. The fixture client loads its synthetic DSO as a normal link-time dependency and calls its verification function. The second workload opens the reference board's system crypto library by SONAME and checks its version and the SHA-256 digest of a known input. Before the workers exit, the harness sums Pss across each process and separately reads Private_Dirty, Shared_Clean, Shared_Dirty and Pss over the library's actual protected RELRO interval. It verifies exact VMA coverage. The supervisor is excluded. [Worker, timer and smaps reader](evidence/measure.c) · [Rotated run order](evidence/campaign.sh)

For each condition, the reported Pss is the mean of three simultaneously measured cohort sums. The startup statistic is median elapsed time from immediately before exec to the successful library call and validation. It includes the common debug setting, the prototype's identity checks and, for sharing, reading, comparing, making the temporary rollback copy and remapping pages. The exit counter counts remapped pages, including pages that the workload may never touch after remapping. An unfaulted image page contributes no process Pss, although its file may occupy the page cache. A file page can appear as Shared_Dirty until writeback. Shared_Clean and Shared_Dirty are summed across mappings and may count the same frame several times. Target Pss provides the most direct comparison. Whole-process Pss can also vary with the residency of unrelated mappings. [Aggregation](evidence/summarize.py)

## Reference-board results

| Workload | Processes | Total Pss off / on (KiB) | Total saved (KiB) | Target RELRO Pss off / on (KiB) | Target saved (KiB) | RELRO Private_Dirty off / on (KiB) | RELRO Shared_Clean / Shared_Dirty on (KiB) | Hint hits / attempts | Median startup off / on (ms) | Change (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| fixture | 1 | 1161 / 1165 | -4 | 204 / 204 | 0 | 204 / 204 | 0 / 0 | 0 / 0 | 4.54 / 11.335 | 6.795 |
| fixture | 10 | 3770 / 2738.67 | 1031.33 | 2040 / 968.67 | 1071.33 | 2040 / 773.33 | 0 / 1266.67 | 16 / 27 | 7.504 / 12.059 | 4.555 |
| fixture | 30 | 9570 / 5679.33 | 3890.67 | 6120 / 2109.33 | 4010.67 | 6120 / 1920 | 0 / 4200 | 60 / 87 | 10.111 / 25.697 | 15.586 |
| reference | 1 | 1196 / 1076 | 120 | 220 / 100 | 120 | 220 / 100 | 0 / 0 | 0 / 0 | 11.904 / 61.994 | 50.09 |
| reference | 10 | 5910 / 4391 | 1519 | 2200 / 681 | 1519 | 2200 / 586.67 | 0 / 733.33 | 19 / 27 | 12.044 / 107.246 | 95.202 |
| reference | 30 | 15600 / 11513.67 | 4086.33 | 6600 / 2513.67 | 4086.33 | 6600 / 2420 | 0 / 1900 | 54 / 87 | 43.26 / 323.831 | 280.571 |

| Fault | Expected reason | Observed reason | Shared pages | Retained pages | Function correct | Expected fallback exercised |
| --- | --- | --- | ---: | ---: | --- | --- |
| missing-dir | directory | directory | 0 | 51 | True | True |
| changed-image | image-checksum | hint-miss | 0 | 51 | True | False |
| changed-image-retry | image-checksum | hint-miss | 0 | 51 | True | False |
| changed-image-retry | image-checksum | hint-miss | 0 | 51 | True | False |
| changed-image-retry | image-checksum | hint-miss | 0 | 51 | True | False |
| changed-image-retry | image-checksum | image-checksum | 0 | 51 | True | True |
| changed-record | boot | boot | 0 | 51 | True | True |

All three faults preserved the fixture result and retained all 51 pages privately. The corrupted-image test first encountered four address collisions. Trial 43 reached the image comparison and rejected the changed byte. Trial 37 exercised the missing directory and trial 45 rejected the changed boot ID. [Ordered trials](evidence/trials.json)

The first successful board operation removed the recorded Task 9 scratch and checked its absence. Later sessions reconfirmed its absence. Two pilot windows took 504.37 s (including 424.79 s to the first confirmed cleanup) and 76.03 s. A read-only identity check took about 2 s. The final window completed all 45 trials in 911.61 s including setup and verified cleanup. No software was installed or system settings changed. [Session receipts](evidence/sessions.json)


With one process the reference target fell from 220 to 100 KiB despite having no follower. This 120 KiB difference is a residency effect after remapping. The fixture touches all pointer slots and remained at 204 KiB in both single-process conditions. [Single-process samples](evidence/trials.json)

At 30 processes, mean target Pss decreased by 4,010.67 KiB for the fixture and 4,086.33 KiB for the reference. The three paired savings were 4,416 / 5,211 / 2,405 KiB and 6,510 / 4,085 / 1,664 KiB, respectively. Independent address placement affected the outcome. The reference recorded 54 hits in 87 follower attempts and 33 ordinary-load fallbacks. The reference median startup rose from 43.260 to 323.831 ms in this concurrent workload. Its producer median rose from 12.746 to 61.727 ms. This experiment measures the combined startup path and does not isolate a per-operation cost. [Per-trial observations](evidence/trials.json) · [Aggregation](evidence/summary.json)

## Relationship to the TV ceiling

Task 10's TV snapshot supplies an all-image capped ceiling of 51,356 KiB for self-relative pages. L1253 had 43/43 such write pages and a capped ceiling of 9,976 KiB. L1252 had 22/22 and 4,312 KiB. For comparison, retaining one fully resident copy in a 30-process reference cohort gives a simple ceiling of 5,916 KiB for the 51-page fixture and 6,380 KiB for the 55-page reference (pages × 4 KiB × 29). One reference trial reduced process-accounted target Pss by 6,510 KiB. Its workload did not fault every remapped page, and smaps reports Pss in integer KiB per mapping. This explains why process-accounted savings can exceed the fully resident copy model. The TV estimates use different ELF layouts and process populations. The prototype uses the reference board's own library build and compares page bytes after relocation, so it can also share a mixed page if its entire contents match. The reference experiment cannot establish a system-wide TV saving. Rows for sharing, table rewrites, fork-based sharing or process consolidation overlap. [Task 10 per-library measurements and union](../task10/shared_relro_design.md#snapshot-ceiling)

The persistent image and its record are trusted benchmark inputs. A same-UID writer must not modify the image while participants use it. The corruption tests change closed files between processes. A production design would need authenticated immutable backing, platform review of address diversity and an address-space budget. Recovery from a failed page replacement first tries the preallocated full private backup and then reconstruction in a private anonymous mapping. Catastrophic VM exhaustion that prevents both restoration operations is fatal. [Patch](../../../patches/shared_relro/0001-arm-shared-relro.patch) · [Platform review](../task10/shared_relro_design.md#overlap-and-address-policy)

The product allocator experiment was skipped by task configuration. It produced no product-runtime measurements.
