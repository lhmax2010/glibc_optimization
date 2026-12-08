# RELRO reduction inputs

The fixed scanner inspected 1,250 retained ARM DSO files. Static prelink and section analysis is unavailable for 1,781 Task 2 inventory paths whose ELF copies were removed before this snapshot analysis. Together the retained copies cover the Task 2 and supplemental attribution scope used in the TV report. Library intent stays **unknown**.

## Prelink and observed placement

**0** retained libraries carry prelink metadata. Their attributed RELRO Private_Dirty is **0 KiB**. The remaining libraries account for **96,344 KiB**. The marker classification covers DT_GNU_PRELINKED, DT_GNU_CONFLICT, DT_GNU_LIBLIST, .gnu.prelink_undo and .gnu.conflict. All top 20 encode zero as the first page-aligned PT_LOAD address. Presence of a marker and an eligible placement do not establish which relocations the loader skipped.

Upstream glibc removed prelink support before 2.40. Public Tizen glibc (tizen_base `d560c22199256bfa7e581e28534aaafa9ec5cddf`) retains the tag constants in `elf/elf.h:934–938` and has no loader branch for them. The reported product VD patch restores prelink support. Whether the product loader skips relocation writes for a prelinked DSO remains a product-source check. [Upstream prelink removal](https://sourceware.org/pipermail/glibc-cvs/2022q1/076641.html)

The top 20 are linked at zero, so the linked-address comparison is unavailable. A nonzero runtime bias is ordinary placement for these objects. The table shows captured mappings with unique bias evidence for coverage.

| Library | RELRO dirty (KiB) | Prelink sections or tags | Mapped with unique bias | Linked-address comparison | Unresolved |
| --- | --- | --- | --- | --- | --- |
| L1253 | 9976 | None | 63 | N/A | 0 |
| L1252 | 4400 | None | 50 | N/A | 0 |
| L185 | 2736 | None | 9 | N/A | 0 |
| L2951 | 2308 | None | 1 | N/A | 0 |
| L2118 | 2000 | None | 105 | N/A | 0 |
| L1633 | 1892 | None | 48 | N/A | 0 |
| L2504 | 1660 | None | 88 | N/A | 0 |
| L1629 | 1548 | None | 48 | N/A | 0 |
| L1530 | 1456 | None | 96 | N/A | 0 |
| L973 | 1408 | None | 22 | N/A | 0 |
| L1408 | 1140 | None | 15 | N/A | 0 |
| L983 | 1128 | None | 99 | N/A | 0 |
| L1054 | 1104 | None | 97 | N/A | 0 |
| L2113 | 1000 | None | 55 | N/A | 0 |
| L1489 | 960 | None | 85 | N/A | 0 |
| L2420 | 912 | None | 19 | N/A | 0 |
| L01 | 864 | None | 113 | N/A | 0 |
| L02 | 864 | None | 113 | N/A | 0 |
| L2112 | 860 | None | 43 | N/A | 0 |
| L1271 | 776 | None | 102 | N/A | 0 |

## Content and relocations for the top 20 by RELRO private dirty

Byte counts cover allocated sections clipped to the raw PT_GNU_RELRO interval. Symbol aliases and overlaps are counted once, preferring explicit vtable and typeinfo names. Other symbol-attributed data uses sized object symbols. The pointer-table hypothesis uses the subset with at least one aligned relocation. Stripped symbols limit this classification. Unattributed includes metadata, unnamed contents and any unresolved symbols. Relocation counts cover allocated relocation records targeting raw RELRO, including unpacked RELR entries as relative relocations. They describe potential writes, while smaps measures the resulting pages.

| Library | Data vtable B | Data typeinfo B | Data other symbol B | Data unattributed B | Other vtable B | Other typeinfo B | Other symbol B | Other unattributed B | R_ARM_RELATIVE | R_ARM_ABS32 | R_ARM_GLOB_DAT | Other relocations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1253 | 0 | 0 | 0 | 175752 | 0 | 0 | 0 | 308 | 16845 | 0 | 0 | 0 |
| L1252 | 0 | 0 | 4144 | 83404 | 0 | 0 | 0 | 308 | 9283 | 0 | 0 | 0 |
| L185 | 264 | 80 | 120 | 306928 | 0 | 0 | 0 | 1104 | 36316 | 145 | 0 | 0 |
| L2951 | 0 | 0 | 0 | 2279680 | 0 | 0 | 0 | 98260 | 421804 | 7848 | 161 | 3964 |
| L2118 | 6788 | 3868 | 592 | 8584 | 0 | 0 | 0 | 372 | 911 | 2727 | 0 | 0 |
| L1633 | 5492 | 1552 | 7296 | 26416 | 0 | 0 | 0 | 296 | 5731 | 304 | 0 | 0 |
| L2504 | 0 | 0 | 340 | 17304 | 0 | 0 | 0 | 284 | 3291 | 213 | 0 | 0 |
| L1629 | 20760 | 5988 | 0 | 9056 | 0 | 0 | 0 | 296 | 6129 | 1141 | 0 | 0 |
| L1530 | 0 | 0 | 0 | 12092 | 0 | 0 | 0 | 320 | 1562 | 0 | 0 | 0 |
| L973 | 0 | 0 | 0 | 61984 | 0 | 0 | 0 | 328 | 7659 | 0 | 0 | 0 |
| L1408 | 0 | 0 | 2912 | 71632 | 0 | 0 | 0 | 432 | 10033 | 4496 | 0 | 0 |
| L983 | 0 | 0 | 0 | 10584 | 0 | 0 | 0 | 276 | 445 | 0 | 0 | 0 |
| L1054 | 0 | 0 | 0 | 8100 | 0 | 0 | 0 | 772 | 1350 | 0 | 0 | 0 |
| L2113 | 0 | 0 | 0 | 20008 | 0 | 0 | 0 | 312 | 2122 | 27 | 0 | 0 |
| L1489 | 1432 | 708 | 0 | 8648 | 0 | 0 | 0 | 360 | 1177 | 386 | 0 | 0 |
| L2420 | 0 | 0 | 0 | 48780 | 0 | 0 | 0 | 256 | 3265 | 0 | 0 | 0 |
| L01 | 0 | 0 | 604 | 3956 | 0 | 0 | 0 | 220 | 20 | 0 | 3 | 0 |
| L02 | 0 | 0 | 1244 | 4200 | 0 | 0 | 0 | 768 | 981 | 1 | 59 | 35 |
| L2112 | 0 | 0 | 0 | 18524 | 0 | 0 | 0 | 312 | 2019 | 26 | 0 | 0 |
| L1271 | 1788 | 1228 | 0 | 1684 | 0 | 0 | 0 | 1484 | 365 | 710 | 102 | 188 |
| Total | 36524 | 13424 | 17252 | 3177316 | 0 | 0 | 0 | 107068 | 531308 | 18024 | 325 | 4187 |

## Reduction hypotheses to test

Relative-vtable and pointer-table scores use attributed bytes. Symbol visibility uses only R_ARM_ABS32 and R_ARM_GLOB_DAT as a binding-work heuristic. R_ARM_RELATIVE counts describe separate base-adjustment work. Relative vtables change the C++ ABI at affected interfaces and require a compatible rebuild of the consumers and runtime that cross those interfaces. Fixed placement is conditional on the platform policy and verified product loader behavior. These are hypotheses for controlled same-image comparisons.

| Library | Hypotheses in test order |
| --- | --- |
| L1253 | No source option attributed |
| L1252 | Pointer-table rework |
| L185 | Visibility / binding → Relative vtables → Pointer-table rework |
| L2951 | Visibility / binding |
| L2118 | Visibility / binding → Relative vtables → Pointer-table rework |
| L1633 | Pointer-table rework → Relative vtables → Visibility / binding |
| L2504 | Visibility / binding → Pointer-table rework |
| L1629 | Relative vtables → Visibility / binding |
| L1530 | No source option attributed |
| L973 | No source option attributed |
| L1408 | Visibility / binding → Pointer-table rework |
| L983 | No source option attributed |
| L1054 | No source option attributed |
| L2113 | Visibility / binding |
| L1489 | Visibility / binding → Relative vtables |
| L2420 | No source option attributed |
| L01 | Pointer-table rework → Visibility / binding |
| L02 | Pointer-table rework → Visibility / binding |
| L2112 | Visibility / binding |
| L1271 | Visibility / binding → Relative vtables |

[Fixed scanner TV report](relro_scan_tv_full.md) · [PM remedy gate](../pm_plan_glibc_poc.md)
