# WS2 — RELRO and writable-page boundary analysis

**Current TV totals and ranking are unavailable.** No image ELF files or process smaps were obtained after the transport stop. The local TV manifest has zero entries from this task. The historical P0 process capture includes only `[heap]`, so it provides no RELRO or RW join. [Board receipt](board_snapshot_summary.md) · [P0 collection scope](../../../tools/runners/p0_pagemap_residency_20261109/resume7_measure.py#L47-L62)

## Scanner verification

The scanner passed three static fixture tests covering an unaligned page boundary, relocation and symbol classification, and a split RELRO/RW/BSS smaps join with swap. It also ran on the existing P0 32-bit ARM ELF archive using GNU readelf 2.42. That scan produced 23 DSO path records, representing 13 distinct files by SHA-256, with no scan errors. All 13 distinct DSOs had parseable runtime relocations. One distinct DSO had 149 GNU unique symbols and two had DF_1_NODELETE. The four NODELETE path records collapse to two after content deduplication. The three flagged objects have no .comment section, so these bytes do not identify the compiler or which recipe set the flag. These are observations from a malloc_trim-selected sample, and the sample’s build recipes, intent and current-image provenance are unknown. Raw scanner results stay in `temp/task1/p0-elf-layout.json`. [P0 paths and selection context](malloc_trim_callers.md) · [Scanner and tests](../../../tools/relro_scan/README.md)

A RELRO VMA is assigned only when its address is consistent with the DSO’s loader-protected range and map/file-offset evidence. RW additionally includes directly attributable anonymous BSS continuation. The scanner keeps ambiguous and incomplete VMAs out of attributed totals and retains coverage counters. Its ranking weights boundary effort by mapped instances with resident dirty tail-page evidence and reports a range when aggregate VMA counters cannot identify the individual dirty page. A layout change can move pages into RW instead of eliminating dirty residency, so the before/after test must compare **combined RELRO and RW Private_Dirty**, plus swap. [Accounting method](../../../tools/relro_scan/README.md)

## libthorvg partner comparison

Neither exact binary (`0.8.99` or `1.1.0`) was present in the searched workspace archives or collected from the TV. The scanner therefore has no independent binary validation for these versions. The following values are the partner’s reported section payload and VMA measurements (`inputs/hq_research_detail_ko.txt:154–174,237–259,312–336`). Their content sum excludes linker padding and differs conceptually from raw PT_GNU_RELRO `p_memsz`.

| Metric | 0.8.99 | 1.1.0 |
| --- | ---: | ---: |
| Sum of the four reported RELRO sections | 3,668 B | 5,956 B |
| `.data.rel.ro` | 3,388 B | 5,664 B |
| `.dynamic` | 272 B | 280 B |
| Observed RELRO VMA size | 4 KiB | 8 KiB |
| Representative per-process RELRO Private_Dirty | 4 KiB | 8 KiB |

The original 31-process cohort measured five with a resident RELRO page, 23 with swap and three with neither. Applying one page to all 31 gives a **124 KiB all-resident ceiling**. Applying it only to the five observed resident processes gives a **20 KiB scenario** under unchanged residency, not a measured new-image saving. The change in the newer image needs a fresh per-process snapshot and matching ELF layout. Residency intent for these versions is **unknown**.

## Feasibility only

| Option | Expected dirty-page effect | Compatibility gate and comparison |
| --- | --- | --- |
| Clang `-fexperimental-relative-c++-abi-vtables` | Relative entries can eliminate loader writes and enable placement in read-only data. ARM32 pointers and relative entries are already four bytes, so there is no automatic pointer-width saving. The placement and boundary determine dirty-page change. | ABI changes the representation read by virtual dispatch and RTTI. Exercise cross-DSO calls, RTTI and `dynamic_cast`, exception handling, overrides and plugin boundaries with the exact Tizen C++ runtime and compatible build mode. Measure actual segment/relocation changes and resident pages. [LLVM ABI design](https://reviews.llvm.org/D58321) |
| Source-level pointer tables to offsets | A private table encoded as offsets from a stable base can remove absolute relocation targets and become read-only. It helps page counts only if writes disappear from a page or the layout crosses a boundary. | Use only for proven private tables with representable offsets and preserved semantics. A/B table behavior, decode cost, target relocations and resident dirty data. Source trigger is the current loader writing relocation destinations before protection. `elf/dl-reloc.c:300–313,350–369`. |
| Symbol visibility / `-Bsymbolic` | Can replace some dynamic symbol resolutions with local bindings. Base relocation of an absolute pointer may still write the same destination page, so a decrease in lookup or relocation metadata alone is insufficient. | Test public export sets, interposition, address identity and plugin behavior. Compare destination-page sets and fresh armv7l smaps. [GNU ld options](https://sourceware.org/binutils/docs/ld/Options.html) |
| DT_RELR | Packing relative relocations reduces relocation-table bytes. The Tizen loader still adds the load delta at the decoded target addresses, so with unchanged layout and destination set the same pages can be dirtied. | Verify loader/ABI marker compatibility and inspect program-header layout as well as both relocation target sets. Confirm PD on the same workload before attributing any layout side effect. `elf/dynamic-link.h:153–183`, `elf/dl-version.c:363–380`. [ELF RELR format](https://gabi.xinuos.com/elf/06-reloc.html) |
| Linker layout | Can pack affected sections or reduce padding to remove an actually used page. Shrinking protected coverage by leaving former RELRO writable can move cost to RW and weaken protection. | Compare link map/segments, check all original read-only-after-relocation objects remain protected, verify startup/load ABI and sum RELRO+RW PD with swap. `elf/dl-reloc.c:350–369`. |

Proceed with any option only when a matching ELF and snapshot identify both the boundary cost and resident pages that can actually be avoided. [PM remedy gate](../pm_plan_glibc_poc.md)
