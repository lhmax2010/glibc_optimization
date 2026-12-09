# Sharing relocated read-only pages on armv7l

A per-boot immutable backing object could share some relocated pages across unrelated processes. The evidence measures a ceiling on private resident memory. It does not measure the net system gain, the probability of reserving a slot or the cost of populating and retaining the backing object. The input is the Task 4 snapshot, with 113 nonempty address spaces. [Snapshot coverage](../task4/relro_sharing_analysis.md) · [Per-image evidence](evidence/sharing.json)

## Loader design

1. **Admission and reservation.** A trusted per-boot producer chooses randomized, aligned slots for a small allowlist. Budget the full span from the first through the last PT_LOAD including holes, required segment alignment and guard space. A consumer reserves the slot without replacing existing mappings, early during startup or under the loader lock at first dlopen. In the proposed 3 GiB user-space configuration, budget for the executable, heap, stacks, other DSOs and later mappings. Reserve only the selected set, use the exact returned address or abandon the attempt, and release unused reservations. An already loaded object stays at its current base. Glibc already reserves the image span when mapping a position-independent object. [glibc 2.40, elf/dl-map-segments.h:82–109](https://github.com/bminor/glibc/blob/glibc-2.40/elf/dl-map-segments.h#L82-L109)
2. **Choose the sharing path twice.** Check slot eligibility when mapping the object. Decide individual page eligibility after dependency discovery and symbol scope construction, before constructors. Startup builds the dependency graph in `elf/rtld.c:1968` and relocates members at line 2314. The dlopen path maps the object at `elf/dl-open.c:578`, maps dependencies at line 638, relocates at lines 498 and 511, and invokes initialization through line 529. Keep normal loader bookkeeping, symbol bindings and lifetime dependencies. [glibc 2.40 startup](https://github.com/bminor/glibc/blob/glibc-2.40/elf/rtld.c#L2304-L2322) · [glibc 2.40 dlopen](https://github.com/bminor/glibc/blob/glibc-2.40/elf/dl-open.c#L498-L529)
3. **Producer and integrity.** In an approved namespace the producer loads the exact image, completes relocation and captures the fully protected pages. Publish an authenticated manifest and immutable, read-only backing FD atomically. Bind the boot generation, architecture, ABI, page size, loader version, build ID, full image digest, segment offsets/lengths, load bias, page map and payload digest. Validate the open FDs, lengths, offsets and hashes before use. For a group also bind every dependency's identity, address, ordered lookup scope, symbol version/provider and binding configuration. Keep the FD immutable for its mapping lifetime. Replacing files on disk must create a new generation. A build ID alone cannot establish byte equality or producer trust.
4. **Conservative first design.** Run ordinary relocation and compare each entire candidate page. Replace a matching page with a read-only file mapping at its owned slot. A private read-only file mapping can share page-cache frames. Keep unmatched pages privately protected. The Android NDK provides WRITE_RELRO, USE_RELRO and reserved-address extensions. Bionic's consumer compares relocated pages and maps identical runs. Its loader's rounding and reservation semantics must be adapted to glibc. [Android NDK libdl](https://developer.android.com/ndk/reference/group/libdl) · [Bionic, linker/linker_phdr.cpp, phdr_table_map_gnu_relro](https://android.googlesource.com/platform/bionic/+/refs/heads/main/linker/linker_phdr.cpp#1496)
5. **Direct reuse.** A later design may skip writes to a whole proven page and map the verified backing directly. This needs a complete account of every loader write, including dynamic-section adjustments and architecture-specific GOT setup, plus all lookup side effects. Exclude unresolved, lazy, auditing, interposed, TLS, IFUNC/resolver, COPY and partial/cross-boundary cases until the platform proves equivalence. An ordinary RELATIVE relocation uses this object's bias and its input addend. Equal bias and original bytes determine that word. The complete-page comparison also catches differences outside the enumerated words. [glibc 2.40 ARM machine relocation](https://github.com/bminor/glibc/blob/glibc-2.40/sysdeps/arm/dl-machine.h) · [glibc 2.40, elf/dl-reloc.c:301,349–365](https://github.com/bminor/glibc/blob/glibc-2.40/elf/dl-reloc.c#L301-L365)
6. **Fallback and protection.** On missing data, reservation conflict, differing namespace, build/digest/binding mismatch or resource failure, use ordinary mapping and relocation. If a direct-reuse attempt has started, restore the original private image and its original addends before applying relocations exactly once, or discard the unpublished object and retry. Comparisons can fall back page by page after normal relocation. Preserve normal initialization order and complete glibc's read-only protection before publication to other threads and before constructors. A partial last RELRO page outside glibc's protection boundary remains on the ordinary path. [glibc 2.40, elf/dl-reloc.c:349–365](https://github.com/bminor/glibc/blob/glibc-2.40/elf/dl-reloc.c#L349-L365)

## Snapshot ceiling

Each row uses the archived TV ELF's 4 KiB pages in the half-open interval from the page floor of the RELRO start to the page floor of its end. **Self** counts pages with one or more writes, all zero-symbol R_ARM_RELATIVE. **External** counts pages with at least one undefined-symbol write, even if other writes coexist. **Other** counts remaining written pages, including defined but potentially preemptible symbols. These three counts partition written pages. Undefined weak symbols can resolve to zero, and an interposed definition can resolve outside the object. Static counts describe lookup requirements. The snapshot has no binding trace. **Group** additionally admits pages with ordinary ABS32, GLOB_DAT or JUMP_SLOT writes conditional on identical resolved values and full-page equality. Some of those pages need the same lookup scope even when the provider is this DSO. The group model does not credit pages with known TLS or resolver relocations. [Classifier and caps](evidence/model.py) · [ELF reader](evidence/inventory.py)

<!-- BEGIN F -->

| TV alias | RELRO PD KiB | Maps | Protected | Written | Self | External | Other | Self/written | Self raw KiB | Self cap KiB | Group pages | Group cap KiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1253 | 9976 | 63 | 43 | 43 | 43 | 0 | 0 | 100.0% | 10664 | 9976 | 43 | 9976 |
| L1252 | 4400 | 50 | 22 | 22 | 22 | 0 | 0 | 100.0% | 4312 | 4312 | 22 | 4312 |
| L185 | 2736 | 9 | 76 | 76 | 64 | 12 | 0 | 84.2% | 2048 | 2048 | 76 | 2432 |
| L2951 | 2308 | 1 | 581 | 577 | 314 | 262 | 1 | 54.4% | 0 | 0 | 571 | 0 |
| L2118 | 2000 | 105 | 5 | 5 | 0 | 0 | 5 | 0.0% | 0 | 0 | 5 | 2000 |
| L1633 | 1892 | 48 | 11 | 10 | 5 | 5 | 0 | 50.0% | 940 | 860 | 10 | 1720 |
| L2504 | 1660 | 88 | 5 | 5 | 2 | 0 | 3 | 40.0% | 696 | 664 | 5 | 1660 |
| L1629 | 1548 | 48 | 9 | 9 | 0 | 9 | 0 | 0.0% | 0 | 0 | 9 | 1548 |
| L1530 | 1456 | 96 | 4 | 3 | 3 | 0 | 0 | 100.0% | 1140 | 1092 | 3 | 1092 |
| L973 | 1408 | 22 | 16 | 16 | 16 | 0 | 0 | 100.0% | 1344 | 1344 | 16 | 1344 |
| L1408 | 1140 | 15 | 19 | 19 | 1 | 18 | 0 | 5.3% | 56 | 56 | 19 | 1064 |
| L983 | 1128 | 99 | 3 | 3 | 3 | 0 | 0 | 100.0% | 1176 | 1128 | 3 | 1128 |
| L1054 | 1104 | 97 | 3 | 2 | 2 | 0 | 0 | 100.0% | 768 | 736 | 2 | 736 |
| L2113 | 1000 | 55 | 5 | 5 | 3 | 2 | 0 | 60.0% | 648 | 600 | 5 | 1000 |
| L1489 | 960 | 85 | 3 | 3 | 1 | 2 | 0 | 33.3% | 336 | 320 | 3 | 960 |
| L2420 | 912 | 19 | 12 | 12 | 12 | 0 | 0 | 100.0% | 864 | 864 | 12 | 864 |
| L01 | 864 | 113 | 2 | 2 | 1 | 0 | 1 | 50.0% | 448 | 432 | 2 | 864 |
| L02 | 864 | 113 | 2 | 2 | 0 | 1 | 1 | 0.0% | 0 | 0 | 1 | 432 |
| L2112 | 860 | 43 | 5 | 5 | 3 | 2 | 0 | 60.0% | 504 | 504 | 5 | 840 |
| L1271 | 776 | 102 | 2 | 2 | 0 | 2 | 0 | 0.0% | 0 | 0 | 2 | 776 |
| L2235 | 768 | 24 | 8 | 8 | 0 | 8 | 0 | 0.0% | 0 | 0 | 8 | 736 |
| L1487 | 728 | 96 | 2 | 2 | 2 | 0 | 0 | 100.0% | 760 | 728 | 2 | 728 |
| L1539 | 728 | 96 | 2 | 2 | 2 | 0 | 0 | 100.0% | 760 | 728 | 2 | 728 |
| L2136 | 712 | 94 | 2 | 2 | 0 | 2 | 0 | 0.0% | 0 | 0 | 1 | 356 |
| L2107 | 648 | 86 | 2 | 2 | 1 | 0 | 1 | 50.0% | 340 | 324 | 2 | 648 |
| L1928 | 624 | 31 | 6 | 6 | 6 | 0 | 0 | 100.0% | 720 | 624 | 6 | 624 |
| L2062 | 528 | 71 | 2 | 2 | 0 | 2 | 0 | 0.0% | 0 | 0 | 2 | 528 |
| L1477 | 476 | 17 | 7 | 7 | 1 | 6 | 0 | 14.3% | 64 | 64 | 7 | 448 |
| L1711 | 400 | 105 | 1 | 1 | 0 | 1 | 0 | 0.0% | 0 | 0 | 0 | 0 |
| L2223 | 400 | 30 | 4 | 4 | 1 | 3 | 0 | 25.0% | 116 | 100 | 4 | 400 |

<!-- END F -->

Raw self ceiling is four KiB times self pages times (mapping processes minus one). One backing copy remains. Cap the sum of per-process credits, each limited to the smaller of the page budget and that process's measured RELRO Private_Dirty, by this raw ceiling. This is an optimistic upper bound because smaps reports VMA totals, without identifying the particular resident dirty pages. Fewer simultaneous equal pages, cache residency, transient comparison copies and a long-lived producer can reduce net savings. RW pages receive no credit. [Counts for every archived library](evidence/sharing.json) · [Per-process ledger for both top-30 lists](evidence/dirty-ledger.json)

## Overlap and address policy

<!-- BEGIN UNION -->

| Population | Self raw KiB | Self capped KiB | Dependency group capped KiB | Self ∪ aligned tables ∪ verified native hydra KiB | Group ∪ aligned tables ∪ verified native hydra KiB |
| --- | --- | --- | --- | --- | --- |
| Top 30 | 28704 | 27504 | 39944 | 27528 | 39968 |
| All archived images | 54380 | 51356 | 84708 | 51380 | 84732 |

Under the earlier hypothetical native common and hardware cohorts, the all-image self/table/fork union is 54,644 and 55,600 KiB respectively. The two totals are alternative scenarios.

<!-- END UNION -->

For the table-rewrite comparison take the union of TV page indices before capping each process and library. Only a page that still needs a shared backing copy after the rewrite incurs the one-copy deduction. The table set consists of the two Task 9 B0-aligned all-clear sets. Their eight and six pages are all within the corresponding self sets. Other layout hypotheses have no identified rewrite to credit here. Task 9 found zero verified native common/hardware children for migration. Existing managed hydra descendants already inherit layout and clean/shared pages from a common ancestor. This proposal targets unrelated address spaces and cannot claim an already shared byte as Private_Dirty. The hypothetical cohort variants retain one copy in each fork cohort and intersect the cohort and page budgets on each process/image. They exclude parent cost and use different membership assumptions. The separate process-merger and vtable opportunities also overlap these rows. [Task 9 page identities](../task9/evidence/pages.json) · [Task 9 native cohort check](../task9/product_checks.md) · [Hydra measurements](../task7/launcher_hydra_estimate.md)

**Platform review.** Today independently launched processes can place a DSO at different addresses. Participating processes would share its per-boot bias. Re-randomizing at boot preserves variation between boots while reducing address diversity within a boot. Review which trust domains may share a layout or a backing FD, the acceptable loss of per-process ASLR, the integrity authority, update and rollback semantics, and behavior under preload, auditing, namespaces and independently updated plugins. On armv7l measure reservation failures, virtual-space pressure and late dlopen success over long sessions. Compare system PSS and backing-store cost, startup faults/latency and hit rate against ordinary relocation and the existing managed fork population. Keep read-only RELRO and ordinary fallback as release conditions. [Address reservation and recursive dependency trade-offs in Android](https://developer.android.com/ndk/reference/group/libdl)
