# LLVM and loader options for armv7l private memory

## Decision table

<!-- BEGIN LEVERS -->

| Lever | GCC available | LLVM available | Measured or estimated saving at TV addresses | ABI or packaging cost | Next verification |
| --- | --- | --- | --- | --- | --- |
| Relative C++ vtables | No equivalent in tested GCC 14 | Yes, experimental | 0 KiB identified pure-page ceiling across the top 30 C++ images. Public thorvg saves one RELRO write page. | Coordinate all consumers of affected virtual interfaces | Rebuild the C++ client and repeat pixel, dispatch and dirty-page measurements |
| Relative lookup tables | No equivalent automatic pass tested | Yes on AArch64, gated off on armv7 | 0 KiB from the stock pass on this target | Local tables avoid a public ABI change | Test an ARM32 backend change on exact IR use chains |
| LTO consolidation | Yes | Yes | 1,184 KiB estimated for the most widely co-mapped group | SONAMEs, symbol preemption, package ownership | Trial-link one compatible group and inspect the remaining writes |
| Shared pre-relocated RELRO | Compiler independent | Compiler independent | 51,356 KiB self-only upper bound across the archive | Loader, immutable backing, address-space and trust-domain policy | Review address diversity and measure whole-page equality and reservation hit rate |

<!-- END LEVERS -->

The rows overlap. Physical saving requires eliminating the last writer to a resident private page or sharing the same frame. The 4 KiB page counts use TV addresses wherever a TV estimate is reported. The thorvg A/B experiment uses each new binary's own address layout. Task 7's fixture removed all 600 synthetic virtual-table relocations. The PM's separate 15-way GCC experiment retained two RELRO write pages and one RW write page in every variant. These two controls have different code and linker layouts. [Task 7 D3](../task7/relro_top_libraries.md#controlled-armv7l-clang-experiment)

## A. Public thorvg build and ABI

The public Tizen source RPM is 1.0.0-1 at revision `96fe6e1d63d72e445f71b6b1af3f974fb64da79c`. Its Meson project declares 1.1.0 at `meson.build:4`. The RPM invokes Meson with prefix and libdir at `thorvg.spec:43–49`. We retained the project defaults including O3, hidden visibility, disabled RTTI/exceptions, CPU rasterization, threads and C bindings, and resolved the external PNG and JPEG dependencies present in the reference RPM. All five armv7l softfp builds use the existing GBS sysroots and explicitly request GNU RELRO. Clang 22 uses LLD. The optional GCC 14 baseline uses GNU ld. Each comparison changes flags within one compiler family. [Public source RPM](https://download.tizen.org/snapshots/TIZEN/Tizen/Tizen-Unified/reference/repos/standard/source/thorvg-1.0.0-1.src.rpm) · [Cross build](evidence/build.sh) · [Build provenance](evidence/receipt.json)

<!-- BEGIN A -->

| Build | RELRO B | RELRO pages | .data.rel.ro B | .got B | .text B | RO write pages | RW write pages | RELATIVE | ABS32 | GLOB_DAT | JUMP_SLOT | TLS_DTPMOD32 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| c0 | 8544 | 3 | 5824 | 156 | 467852 | 3 | 1 | 827 | 61 | 23 | 272 | 4 |
| c1 | 4832 | 2 | 3140 | 88 | 468108 | 2 | 1 | 411 | 0 | 6 | 301 | 4 |
| c2 | 9568 | 3 | 5696 | 112 | 573348 | 3 | 1 | 821 | 51 | 20 | 144 | 4 |
| c3 | 6480 | 2 | 3012 | 52 | 573116 | 2 | 1 | 395 | 0 | 5 | 167 | 4 |
| g0 | 8192 | 2 | 5520 | 1656 | 559776 | 2 | 1 | 864 | 57 | 24 | 280 | 1 |

<!-- END A -->

RO and RW are distinct 4 KiB pages receiving relocation writes, the same metric as the GCC experiment. They are potential dirty pages, not process smaps readings. PT_GNU_RELRO is the segment memory extent, including linker padding. The GOT column is exactly .got, excluding .got.plt. ARM relocation types are counts across the DSO. c1 adds relative vtables, c2 adds full LTO and hidden inline visibility, c3 combines both. [ELF page counter](evidence/inventory.py) · [Exact exported _ZTV and _ZTI names per variant](evidence/builds.json)

<!-- BEGIN ABI -->

Across 1,250 archived TV ELFs, four images directly need thorvg. None imports a listed _ZTV/_ZTI or has an observed RTTI-to-base edge. L1303 imports 80 thorvg C++ symbols, and L1477 imports 66 C API names. Public reference sources include 39 files with thorvg mentions for L1303 and one for L1477. The two apparent subclass hits at source line 44 derive from their consumer's own gradient wrapper. Neither source scan establishes inheritance from a thorvg class. L1299 and L1302 lack an exact catalog provider. The ordinary public c0 exports 17 vtables and zero typeinfo objects. The archived thorvg exports 15 vtables. Its RELRO bytes, .data.rel.ro bytes and relocation count are [8192, 5744, 1064], versus [8544, 5824, 1187] for c0. The count difference exceeds 10%, so c0's one-page improvement has no validated TV-page equivalent. The TV .dynsym identifies 0 pure pages. [Comparable extents and source-file fingerprints](evidence/abi-source.json)

<!-- END ABI -->

The C++ header exposes virtual dispatch (`inc/thorvg.h:758,782,813`) and protected constructors (`inc/thorvg.h:49–65`). An ordinary caller can dispatch through a vptr without importing its vtable symbol. A source subclass can also be invisible in a stripped no-RTTI image. Coordinate the C++ consumers and any subclasses for rebuild or demonstrate each boundary uses only an opaque C interface. A standalone switch for the shipping image is unproven. The C interface remains a candidate boundary. QEMU ran the same ordinary C-API client against c0 and c3. Each created a canvas, drew an 8×8 opaque red rectangle on a 16×16 transparent buffer, checked all 256 pixels and tore down the engine successfully. This covers the software drawing path. [Client import scan](evidence/thorvg-clients.json) · [Consumer source evidence](evidence/abi-source.json) · [Rendering test](evidence/render.cpp) · [Run receipt](evidence/receipt.json)

## B. Thirty C++ libraries on the TV

Rank by the sum of each process's measured RELRO Private_Dirty, counting each mapping process once. C++ here means a definition or import with an Itanium C++ mangled name in the archived .dynsym. Stripping can conceal private C++ in other libraries. The search checked reference catalogs and separately identified matching runtime and debug build IDs. All three differences must be within 10% of the TV measurement. B0 requires the TV object to match a named export or a unique anchored relocation sequence. We admit a page only when every write fits entirely inside an identified vtable. Unmapped hidden objects are unknown. No public-layout page number enters the count. [Match trials and three metrics](evidence/matches.json) · [Task 9 B0](../task9/evidence/align_tables.py) · [TV page and consumer ledger](evidence/vtables.json)

<!-- BEGIN B -->

| TV alias | Dirty KiB | Mapped | Public comparison | B0 vtables | ABI exports | Importers | Class | Vtable writes / RELRO writes | Mixed pages | Pure pages | Raw KiB | Cap KiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L185 | 2736 | 9 | No reference SONAME | 0 | 18 | 270 | E | 42/36461 | 6 | 0 | 0 | 0 |
| L2951 | 2308 | 1 | Matched reference | 0 | 0 | 0 | S | 0/433777 | 0 | 0 | 0 | 0 |
| L2118 | 2000 | 105 | Matched reference | 207 | 456 | 520 | E | 1638/3638 | 5 | 0 | 0 | 0 |
| L1633 | 1892 | 48 | Matched reference | 73 | 254 | 4 | E | 1245/6035 | 5 | 0 | 0 | 0 |
| L1629 | 1548 | 48 | Matched reference | 256 | 823 | 3 | E | 4774/7270 | 9 | 0 | 0 | 0 |
| L1489 | 960 | 85 | No reference SONAME | 0 | 123 | 0 | S | 297/1563 | 2 | 0 | 0 | 0 |
| L1271 | 776 | 102 | Outside 10% | 0 | 140 | 4 | G | 404/1365 | 2 | 0 | 0 | 0 |
| L2235 | 768 | 24 | No reference SONAME | 0 | 635 | 64 | E | 2429/7120 | 7 | 0 | 0 | 0 |
| L2062 | 528 | 71 | Outside 10% | 0 | 214 | 0 | S | 399/999 | 2 | 0 | 0 | 0 |
| L2223 | 400 | 30 | No reference SONAME | 0 | 62 | 0 | S | 248/1294 | 3 | 0 | 0 | 0 |
| L1269 | 388 | 102 | Outside 10% | 0 | 5 | 2 | G | 6/89 | 1 | 0 | 0 | 0 |
| L1270 | 388 | 102 | Outside 10% | 0 | 2 | 0 | S | 0/164 | 0 | 0 | 0 | 0 |
| L1272 | 388 | 102 | Outside 10% | 0 | 0 | 0 | S | 0/85 | 0 | 0 | 0 | 0 |
| L1276 | 388 | 102 | Outside 10% | 0 | 0 | 0 | S | 0/62 | 0 | 0 | 0 | 0 |
| L1279 | 388 | 102 | Outside 10% | 0 | 0 | 0 | S | 0/17 | 0 | 0 | 0 | 0 |
| L1281 | 388 | 102 | Outside 10% | 0 | 0 | 0 | S | 0/70 | 0 | 0 | 0 | 0 |
| L2216 | 368 | 97 | Matched reference | 0 | 0 | 0 | S | 0/3 | 0 | 0 | 0 | 0 |
| L1332 | 364 | 96 | Outside 10% | 0 | 0 | 0 | S | 0/96 | 0 | 0 | 0 | 0 |
| L2385 | 360 | 95 | Outside 10% | 0 | 0 | 0 | S | 0/5 | 0 | 0 | 0 | 0 |
| L1498 | 336 | 89 | No reference SONAME | 0 | 6 | 0 | S | 9/19 | 1 | 0 | 0 | 0 |
| L1018 | 328 | 87 | Outside 10% | 0 | 12 | 0 | S | 6/57 | 1 | 0 | 0 | 0 |
| L1859 | 328 | 82 | Matched reference | 0 | 0 | 0 | S | 0/41 | 0 | 0 | 0 | 0 |
| L1912 | 328 | 87 | Outside 10% | 0 | 2 | 0 | S | 3/7 | 1 | 0 | 0 | 0 |
| L1932 | 328 | 87 | Outside 10% | 0 | 42 | 1 | G | 73/710 | 1 | 0 | 0 | 0 |
| L1878 | 324 | 86 | No reference SONAME | 0 | 0 | 0 | S | 0/2 | 0 | 0 | 0 | 0 |
| L956 | 324 | 86 | Outside 10% | 0 | 0 | 0 | S | 0/3 | 0 | 0 | 0 | 0 |
| L961 | 324 | 86 | Outside 10% | 0 | 47 | 0 | S | 26/573 | 1 | 0 | 0 | 0 |
| L1277 | 312 | 83 | Outside 10% | 0 | 0 | 0 | S | 0/40 | 0 | 0 | 0 | 0 |
| L1275 | 288 | 77 | Outside 10% | 0 | 0 | 0 | S | 0/70 | 0 | 0 | 0 | 0 |
| L1656 | 288 | 72 | Outside 10% | 0 | 26 | 47 | E | 48/94 | 1 | 0 | 0 | 0 |

| ABI class | Libraries | Raw ceiling KiB | Capped ceiling KiB |
| --- | --- | --- | --- |
| S | 21 | 0 | 0 |
| G | 3 | 0 | 0 |
| E | 6 | 0 | 0 |
| Union | 30 | 0 | 0 |

All rows are lower bounds on the **inventory of identifiable pure pages**. The corresponding KiB ceilings apply only to those identified pages. 6 references passed the gate and 536 distinct per-image vtable extents aligned.

<!-- END B -->

S means no archived importer of the exported vtable/typeinfo names. G requires that every observed importer and the provider belong to one identifiable public source-RPM family. E covers cross-family or unresolved external consumers conservatively. Name matching ignores symbol versions and can overstate exposure when providers duplicate a definition. These categories support ABI triage. S alone does not establish a safe standalone rollout. Raw KiB is the identified pure pages × 4 × mapped processes. Capped KiB sums min(per-process RELRO Private_Dirty, identified bytes) across processes. The groups partition the 30 images; hidden tables, layout movement and rebuilding multiple libraries could change the results. [ABI classification and bound](evidence/model.py)

## C. Relative lookup tables

<!-- BEGIN C1 -->

| Target, -O2 -fPIC | Probe | llvm.load.relative calls | Dynamic relocations | RELATIVE |
| --- | --- | --- | --- | --- |
| armv7l | switch | 0 | 5 | 5 |
| armv7l | array | 0 | 6 | 6 |
| aarch64 | switch | 1 | 0 | 0 |
| aarch64 | array | 1 | 0 | 0 |

<!-- END C1 -->

At LLVM 22.1.8, `BasicTTIImpl.h:636–658` checks PIC, code model and a 64-bit target. Independently, `RelLookupTableConverter.cpp:45–60` requires a local constant table, a single GEP and load use chain, and 64-bit pointer elements. Lines 93–118 require constant offsets to local immutable globals, excluding function pointer arrays. Lines 130–158 create 32-bit differences, and lines 177–192 build the indexed relative load. Enabling armv7 needs both width checks changed, ARM lowering/linker validation for signed table-relative displacements, range checks, PIC/Thumb coverage and cost tests. On ARM32 the slots already occupy four bytes. The potential gain is avoiding writes and private frames. [LLVM target policy](https://github.com/llvm/llvm-project/blob/llvmorg-22.1.8/llvm/include/llvm/CodeGen/BasicTTIImpl.h#L636-L658) · [LLVM converter](https://github.com/llvm/llvm-project/blob/llvmorg-22.1.8/llvm/lib/Transforms/Utils/RelLookupTableConverter.cpp#L29-L118) · [Two source probes](evidence/lookup.c)

<!-- BEGIN C3 -->

| TV alias | RELRO B | Adjacent candidate slots | Screened candidate slots | Source-confirmed local slots mapped by B0 | Converted on stock ARM32 |
| --- | --- | --- | --- | --- | --- |
| L2951 | 2377408 | 39628 | 30108 | unverified | 0 |
| L1253 | 176128 | 4628 | 4487 | 6 | 0 |
| L2953 | 164400 | 3962 | 2090 | unverified | 0 |
| L2952 | 113968 | 11267 | 11267 | unverified | 0 |
| L1252 | 90112 | 3872 | 3872 | 5 | 0 |

<!-- END C3 -->

Select the largest PT_GNU_RELRO extents with a public SONAME provider and accessible source RPM in the reference catalog. Break ties by measured dirty KiB. The binary screen counts adjacent RELATIVE slots in TV .data.rel.ro that point back into read-only data, excluding runs overlapping exported objects or addressed by another visible data relocation. It cannot recover the IR use count, distinguish every structure from an array, or rule out escapes through instructions. It can also miss strided tables. The screened count is a hypothesis for source inspection. For two libraries we compiled the public `crypto/store/store_strings.c:12–28` table and accessor to IR with its sole header dependency, NULL, supplied locally. B0 located both tables on the TV. Their table addresses stay local, but index adjustment produced two successive GEPs on AArch64. The unmodified pass converted neither accessor there. A width-only patch does not establish eligibility for these examples. The other three libraries have no matching product IR. [IR comparison and candidate screen](evidence/lookup_inputs.py) · [TV counts and source digests](evidence/lookup-inputs.json)

## D. Co-mapping and LTO consolidation

Take the intersection and union of the mapping-process sets over all members. Rank cohorts by highest Jaccard, then by largest intersection. There are at least ten distinct cohorts with exact equality, so all ten leaders have Jaccard 1.00. Report one proposal per identical process set, taking two to six members by descending RELRO Private_Dirty, breaking ties by alias. This ranks deployment reach. The result includes infrastructure groups with high integration costs. The one-snapshot association needs validation across application states. [Group selection and model](evidence/mergers.py)

<!-- BEGIN D -->

| Group | Mapped | Packing KiB/process | Raw KiB | Capped KiB | Internal relocs/process | Relocs × processes | GOT slots/process | GOT pages touched/process | GOT pages × processes | Whole pages freed/process ceiling | Best pair KiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L01, L02, L03 | 113 | 12 | 1356 | 1184 | 41 | 4633 | 40 | 2 | 226 | 0 | 1192 |
| L2118, L1711 | 105 | 4 | 420 | 136 | 23 | 2415 | 23 | 2 | 210 | 0 | 468 |
| L1271, L1056, L1159, L1160, L1269, L1270 | 102 | 36 | 3672 | 2096 | 61 | 6222 | 61 | 4 | 408 | 0 | 536 |
| L983, L1783 | 99 | 4 | 396 | 68 | 12 | 1188 | 12 | 1 | 99 | 0 | 448 |
| L1054, L1533, L1917, L2216 | 97 | 20 | 1940 | 1512 | 26 | 2522 | 26 | 2 | 194 | 0 | 668 |
| L1530, L1487, L1539, L1332, L1501, L1538 | 96 | 32 | 3072 | 2560 | 200 | 19200 | 200 | 4 | 384 | 0 | 1024 |
| L1019, L2068, L2385 | 95 | 16 | 1520 | 1216 | 42 | 3990 | 42 | 1 | 95 | 0 | 592 |
| L2504, L1655 | 88 | 8 | 704 | 400 | 0 | 0 | 0 | 0 | 0 | 0 | 400 |
| L1018, L1745, L1912, L1932 | 87 | 20 | 1740 | 936 | 36 | 3132 | 36 | 1 | 87 | 0 | 408 |
| L1864, L1966 | 86 | 8 | 688 | 404 | 0 | 0 | 0 | 0 | 0 | 0 | 396 |

<!-- END D -->

Packing models allocated writable section payloads, partitioned by final RELRO or RW protection. GOT bytes are already in those payloads. Independently round each member's payload up to 4 KiB, then subtract the rounded pooled payload for each protection class. This estimates recoverable tail padding with ideal internal layout. Section alignment, linker scripts, ABI and writable BSS can change the result. Cap each protection-class sum by the dirty contribution of each member in each common process. The pair comparison uses the largest two-member sum of per-process minima over the same group. It is a different estimate. [Per-member payloads and pair identities](evidence/mergers.json)

A candidate internal lookup has a unique ordinary definition among direct NEEDED peers in the group. This is a name-level best case that assumes version-compatible binding and permission to remove interposition. Converting an ABS32 to RELATIVE can leave the page dirty. GOT pages touched count distinct pages with candidate slots, even if one slot changes. Whole-page credit requires every relocation writer on a page to be an eliminable GOT entry. Slot removal can also affect packing. Those opportunities must be evaluated on the same linked output. [Relocation analysis](evidence/mergers.py)

<!-- BEGIN BLOCKERS -->

| Group | Outside NEEDED consumers | Source-RPM families known / members unresolved | Release obstacle |
| --- | --- | --- | --- |
| L01, L02, L03 | 1237 | 2 / 0 | The first member is the ELF interpreter. Preserve its executable entry path and bootstrap ordering, and version all existing libc/runtime ABI entry points. |
| L2118, L1711 | 752 | 2 / 0 | C++ runtime ABI, exception propagation and symbol version lookup cross the new ownership boundary. Retain version-compatible SONAME interfaces. |
| L1271, L1056, L1159, L1160, L1269, L1270 | 119 | 2 / 2 | Several members expose client-facing symbols. Prove that the grouped clients can share one version and coordinate ownership for the unresolved packages. |

Existing SONAME references require coordinated relinking or compatibility DSOs. The outside consumer counts are distinct archived images. Runtime discovery and future installation can add consumers. [Per-member NEEDED counts and family coverage](evidence/mergers.json)

<!-- END BLOCKERS -->
