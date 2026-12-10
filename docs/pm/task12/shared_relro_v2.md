# Shared RELRO v2 on the dedicated ARM board

At 30 processes, v2 reduced mean target RELRO Pss from 6,120 to 298.67 KiB for the fixture and from 6,600 to 90 KiB for the reference library. All 228 follower reservations across the multi-process tests succeeded. Every native workload and cohort size exceeded the 5 ms median startup-increment target. [Dedicated-board measurements](evidence/board-summary.json)

The experimental patch applies after the Task 11 patch on public Tizen glibc (tizen_base `d560c22199256bfa7e581e28534aaafa9ec5cddf`). The reader stages a read-only view before relocation. The loader installs byte-identical pages before constructors run and before exposing the new object through normal symbol lookup. The producer creates its image from the completed relocation. [Pre-publication patch](../../../patches/shared_relro/0003-arm-pre-publication-sharing.patch) · [Build identities](evidence/build.json)

## File identity and address selection

The producer that acquires the publication marker hashes the complete ELF once. It checks the device, inode, size, modification seconds and nanoseconds on the same open descriptor before and after hashing. The record contains those fields, the SHA-256, boot generation, page size, preferred address, RELRO extent and image checksum. A reader examines the identity of its already-open ELF, reads one record and keeps the extent and checksum in its link map. A metadata mismatch leaves ordinary loading in place. Publishers and their cache directory belong to one trusted UID under the Task 11 ownership model. Full-page comparison still follows relocation. [Implementation](../../../patches/shared_relro/0002-arm-identity-reservation.patch)

The initial placement policy samples up to eight aligned candidates in the lower portion of the ARM user address space, away from an expected top-down mmap region. That separation is a placement hypothesis. The reader makes one attempt at the recorded address. Both reserve the whole load span with a non-replacing mapping, check the actual return address and map the first file segment only into a range they already own. The loader handles initial dependencies and dlopen through the same segment mapper. A failed reservation falls back to ordinary placement. The diagnostic reports a coarse mapping class without emitting a virtual address or pathname. [Segment mapper and collision diagnostics](../../../patches/shared_relro/0002-arm-identity-reservation.patch)

## Failure handling before publication

In the patched tree, `elf/dl-reloc.c:213` stages the reader's image, and `elf/dl-reloc.c:369–372` performs replacement followed by normal RELRO protection. `elf/dl-shared-relro.c:488–512` compares every byte before replacing a page with a read-only private file mapping. A failed replacement triggers a fresh fixed anonymous mapping at the same address and copies the full page from the independent image view. If that allocation fails too, the loader closes the image view and raises its ordinary mapping error. The diagnostic distinguishes successful reconstruction from failed recovery. `elf/dl-close.c` also releases a staged view when ordinary relocation itself fails. The private cache directory and published read-only inodes have the Task 11 cooperating-owner trust assumption. [Patch](../../../patches/shared_relro/0003-arm-pre-publication-sharing.patch) · [Cache ownership](../task11/shared_relro_poc.md)

In public Tizen glibc (tizen_base `d560c22`), `elf/dl-open.c:737–762` relocates objects before updating lookup scopes. The exception handler at `elf/dl-open.c:816–822` precedes the constructor call at line 842. A load error unwinds through `elf/dl-open.c:918–961`, which removes the failed object. Startup errors without a catch go through the loader's fatal mapping-error path at `elf/dl-catch.c:112–135`. Android's `phdr_table_map_gnu_relro` compares a separately mapped image with relocated bytes, replaces matching page runs and returns a loading error on fixed-map failure. The anonymous reconstruction step here adds a recovery attempt before signaling a load error. [Android linker, lines 1496–1559](https://android.googlesource.com/platform/bionic/+/master/linker/linker_phdr.cpp#1496)

## Host controls

| Workload | Loader | Median off (ms) | Median enabled (ms) | Delta (ms) | Reader record reads | Reader matched / target pages | Pages shared |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| fixture | v1 | 11.144 | 14.989 | +3.845 | 2 | 51 / 51 | 51 |
| fixture | v2 | 13.898 | 15.993 | +2.095 | 1 | 51 / 51 | 51 |
| reference | v1 | 22.398 | 56.346 | +33.948 | 2 | 55 / 55 | 55 |
| reference | v2 | 24.259 | 24.705 | +0.446 | 1 | 55 / 55 | 55 |

| Fault or identity control | Workload | Loader outcome | Function correct | Original pages retained |
| --- | --- | --- | --- | ---: |
| missing-directory | fixture | directory | True | 51 |
| corrupt-image | fixture | image-checksum | True | 51 |
| corrupt-record | fixture | boot | True | 51 |
| changed-file-identity | fixture | identity | True | 51 |
| missing-directory | reference | directory | True | 55 |
| corrupt-image | reference | image-checksum | True | 55 |
| corrupt-record | reference | boot | True | 55 |
| changed-file-identity | reference | identity | True | 55 |

The armv7l GBS build succeeded. All 76 ordered QEMU runs completed the payload check. For each workload, the host harness requires a producing and consuming process to remap pages, the reader to perform zero ELF hashes, and each fault to preserve the private pages and report its expected reason. Both v2 producer records matched an independent SHA-256. Each traced v2 reader read one record and computed zero ELF hashes. QEMU timings include emulator startup. The native RLIMIT_AS experiment uses a separate dlopen client on the board. [Ordered host trials](evidence/host.json) · [Checks](evidence/host.py) · [Native control](evidence/limited_dlopen.c)

## Device comparison

Each cell reports three rotated cohorts. Pss is the mean of the three cohort sums, in KiB. Process Pss covers every mapping of the test workers. Startup is measured from immediately before exec to successful completion of the library call. The increment is the median enabled time minus the median disabled time across workers. Each cohort has one producer, so a single-process run has zero follower reservations. Task 11 ran v1 on the earlier reference board. The dedicated board ran v2 with a different installed reference ELF, as shown by the two digests. Treat the comparison as a result for these board images. [Task 11 measurements](../task11/evidence/summary.json) · [Reference ELF identities](evidence/build.json) · [Dedicated-board measurements](evidence/board-summary.json) · [Board registration](../task13/board_baseline.md)

| Workload | Processes | v1 target Pss off/on (KiB) | v1 hits/attempts | v1 delta (ms) | v2 target Pss off/on (KiB) | v2 hits/attempts | v2 delta (ms) | v2 process Pss off/on (KiB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fixture | 1 | 204 / 204 | 0/0 (n/a) | +6.795 | 204 / 204 | 0/0 (n/a) | +18.958 | 1176 / 1176 |
| fixture | 10 | 2040 / 968.67 | 16/27 (59.3%) | +4.555 | 2040 / 230 | 27/27 (100.0%) | +5.168 | 3860 / 2050 |
| fixture | 30 | 6120 / 2109.33 | 60/87 (69.0%) | +15.586 | 6120 / 298.67 | 87/87 (100.0%) | +9.065 | 9840 / 4018.67 |
| reference | 1 | 220 / 100 | 0/0 (n/a) | +50.090 | 220 / 100 | 0/0 (n/a) | +48.510 | 1901 / 1781 |
| reference | 10 | 2200 / 681 | 19/27 (70.4%) | +95.202 | 2200 / 90 | 27/27 (100.0%) | +10.507 | 6360 / 4250 |
| reference | 30 | 6600 / 2513.67 | 54/87 (62.1%) | +280.571 | 6600 / 90 | 87/87 (100.0%) | +34.895 | 16170 / 9660 |

**Placement.** V2 met the 95% hit-rate target in both multi-process sizes for both workloads (100% in each). No worker reported an address collision. V1 recorded 38 fixture misses and 41 reference misses, all classified as hint misses. V1 did not identify the occupying mapping type. On v2 the reference workers remapped all 55 pages; the multi-process fixture workers remapped 50–51 of 51 pages. Address agreement and full-page content agreement are separate checks. [V1 reason counts](../task11/evidence/summary.json) · [V2 worker diagnostics](evidence/board-trials.json)

**Startup.** The nearest result to the strict 5 ms target was the 10-process fixture at +5.168 ms. The one-process reference increment was +48.510 ms. That run pays producer-side full-ELF hashing and image creation. Readers still relocate, verify the cached image, compare pages and install matching mappings. For the reference, the median increment rose from +10.507 ms at 10 processes to +34.895 ms at 30. The runs timed the entire path and provide no component-level timing for that increase. [Cohort timing and producer medians](evidence/board-summary.json) · [Loader patch](../../../patches/shared_relro/0003-arm-pre-publication-sharing.patch)

**Residency.** With one reference worker, target Pss fell from 220 to 100 KiB even though there was no follower. Remapped pages contribute to a worker's Pss once faulted back in. The per-VMA Pss counters also round to integer KiB. The decrease in worker-accounted Pss therefore includes changes in residency. It does not measure a system-wide decrease in physical memory including the image page cache. [Accounting method](../task11/shared_relro_poc.md) · [Per-worker samples](evidence/board-trials.json)

## Native fallback results

| Condition | Loader observation | Functional result |
| --- | --- | --- |
| Missing image directory | `directory`, all 51 fixture pages private | Fixture passed |
| One changed image byte | `image-checksum`, all 51 fixture pages private | Fixture passed |
| Mismatched boot identifier | `boot`, all 51 fixture pages private | Fixture passed |
| Per-process address-space limit | 81 trials after seeding. In 7 the extra image view could not be mapped. In 23 the load failed. The other 51 completed as consumers. | All 58 successful loads returned the expected digest. All 23 failed loads returned an error and the target was absent on a subsequent loaded-object check. |

The seven image-view failures occurred before target-page replacement. None of the 23 load errors reported failed anonymous reconstruction. The separate host test modeled loss of destination bytes and checked both reconstruction and propagation of a loader error when recovery also failed. The native sweep leaves that last branch unverified on hardware. [Native faults](evidence/board-summary.json) · [Address-limit trials](evidence/board-limits.json) · [Client checks](evidence/limited_dlopen.c) · [Host unit result](evidence/recovery-unit.json) · [Unit test](evidence/test_recovery.py)

## Startup cost

The instrumented v2 build reports cumulative monotonic wall time per worker for record I/O, file identity, image-view mapping, image verification and page comparison, replacement mappings, producer ELF SHA-256 and the image payload write. Timing requires both `LD_DEBUG=statistics` and `SR_PHASE_CLOCK=1`. A second optimized series leaves the clock disabled for comparison with historical v2 startup. The off condition still runs the benchmark diagnostic reporter. The fields exclude ordinary relocation, scheduling outside the timed intervals, and publication metadata work. The sum therefore covers only part of exec-to-call latency. [Timing patch](../../../patches/shared_relro/0004-arm-startup-timing.patch)

The optimized build installs each contiguous run of identical pages with one mapping. Readers retain the independently validated source view until the last replacement. The producer pins a read-only descriptor to the inode it wrote, verifies the inode against the writer, and uses that descriptor directly. This removes the producer's extra image mapping and second checksum. The process holding the exclusive publication marker performs the whole-file SHA-256 and payload write once. Readers still compare the relocated bytes. On a failed replacement, the loader reconstructs the affected run from the independent view or the pinned producer descriptor before publishing the library. [Run coalescing and producer changes](../../../patches/shared_relro/0005-arm-coalesce-relro-runs.patch)

The regular cohorts wait for one worker before launching followers. The simultaneous control releases 30 sharing-disabled workers from a common pipe gate. Each worker starts its clock immediately before exec. The comparison with the sharing-disabled single-worker case measures startup under concurrent launch, including scheduler and filesystem effects. [Launcher](../task11/evidence/measure.c) · [Native run order](../task14/evidence/cohorts.sh)

Both candidate loaders completed the 76-run QEMU control suite, including the startup-loaded fixture and the reference library opened with dlopen. Both candidates rejected a changed image, a mismatched boot identifier and a missing directory while returning the expected workload result. A host mapping-backend test executed the optimized replacement loop with two separated two-page runs and with one five-page producer run. It checked preservation of intervening bytes, anonymous reconstruction, read-back failure and propagation of the load error when reconstruction failed. [QEMU trials](../task14/evidence/host.json) · [Recovery test](../task14/evidence/recovery.py)

Per-stage cells give median / nearest-rank p90 microseconds per worker, pooled across three cohorts of each size. The producer percentile has only three observations. A zero can also represent an accumulated time below one microsecond.

| Variant | Processes | Sharing | Workers | Record | Identity | View | Compare | Replace | Hash | Write |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| profile | 1 | off | 3 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| profile | 1 | producer | 3 | 37 / 38 | 6 / 7 | 30 / 38 | 1928 / 2147 | 1171 / 1306 | 45143 / 48962 | 455 / 560 |
| profile | 10 | off | 30 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| profile | 10 | consumer | 27 | 24 / 28 | 6 / 10 | 14 / 18 | 1284 / 1360 | 1449 / 11706 | 0 / 0 | 0 / 0 |
| profile | 10 | producer | 3 | 39 / 39 | 6 / 6 | 29 / 30 | 1981 / 2016 | 1173 / 1370 | 46304 / 47650 | 448 / 482 |
| profile | 30 | off | 90 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| profile | 30 | consumer | 87 | 25 / 29 | 6 / 8 | 15 / 20 | 1307 / 1659 | 1469 / 52012 | 0 / 0 | 0 / 0 |
| profile | 30 | producer | 3 | 39 / 42 | 6 / 7 | 30 / 31 | 1937 / 2100 | 1152 / 1177 | 45713 / 46603 | 479 / 679 |
| optimized | 1 | off | 3 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| optimized | 1 | producer | 3 | 40 / 45 | 6 / 6 | 0 / 0 | 604 / 604 | 102 / 102 | 45380 / 47294 | 405 / 408 |
| optimized | 10 | off | 30 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| optimized | 10 | consumer | 27 | 25 / 29 | 6 / 8 | 15 / 20 | 1257 / 7862 | 109 / 134 | 0 / 0 | 0 / 0 |
| optimized | 10 | producer | 3 | 40 / 47 | 6 / 7 | 0 / 0 | 603 / 605 | 102 / 110 | 45740 / 46072 | 450 / 488 |
| optimized | 30 | off | 90 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| optimized | 30 | consumer | 87 | 25 / 29 | 6 / 8 | 16 / 23 | 1276 / 12218 | 112 / 136 | 0 / 0 | 0 / 0 |
| optimized | 30 | producer | 3 | 42 / 45 | 6 / 6 | 0 / 0 | 605 / 607 | 102 / 114 | 44771 / 46120 | 407 / 460 |

| Variant | Processes | Off median (ms) | On median (ms) | Difference (ms) | Mapping calls, on median |
| --- | ---: | ---: | ---: | ---: | ---: |
| profile | 1 | 12.872 | 61.228 | +48.356 | 55 |
| profile | 10 | 13.906 | 29.340 | +15.434 | 55 |
| profile | 30 | 37.008 | 75.247 | +38.239 | 55 |
| optimized | 1 | 12.770 | 59.920 | +47.150 | 1 |
| optimized | 10 | 21.953 | 26.668 | +4.715 | 1 |
| optimized | 30 | 45.477 | 55.567 | +10.090 | 1 |
| optimized, phase clock off | 1 | 12.922 | 59.430 | +46.508 | 1 |
| optimized, phase clock off | 10 | 20.949 | 26.745 | +5.795 | 1 |
| optimized, phase clock off | 30 | 47.553 | 58.169 | +10.616 | 1 |

Across 90 sharing-disabled barrier workers, startup was 65.391 ms at the median and 88.896 ms at p90. The staggered 30-worker control median was 47.553 ms and the single-worker control median was 12.922 ms.

With the phase clock disabled, the optimized deltas for 1, 10 and 30 workers were +46.508, +5.795 and +10.616 ms. The corresponding historical v2 deltas were +48.510, +10.507 and +34.895 ms. All optimized workers in the sharing-enabled timing cohorts installed 55 pages in one call. The producer retained roughly 45 ms of full-file hashing. At 30 workers, the consumer replacement p90 fell from 52,012 to 136 µs in the instrumented trials. The separate off cohorts show substantial concurrent-launch variation, so the difference in end-to-end medians cannot be assigned entirely to the replacement syscalls. The clock-disabled deltas still exceed 5 ms. [Native worker records](../task14/evidence/cohorts.json) · [Table generator](../task14/evidence/report.py)

In the optimized terminal reconstruction-error path the loader raises a load error, but its debug status does not distinguish that error from the preceding replacement state. The three routine fallback controls below do not exercise a terminal error. [Replacement loop](../../../patches/shared_relro/0005-arm-coalesce-relro-runs.patch) · [Host error-propagation test](../task14/evidence/recovery.py)

The native optimized missing-directory, changed-image-byte and changed-boot-ID controls returned the expected digest. Each retained all 55 target pages and reported the corresponding directory, image-checksum or boot reason. [Control records](../task14/evidence/cohorts.json) · [Session and cleanup](../task14/evidence/session.json)
