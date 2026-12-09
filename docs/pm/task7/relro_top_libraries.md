# Dirty RELRO in the five leading service libraries

The two largest objects have a dynamic relocation target on every protected page. Their visible symbols identify no C++ vtables. Offset-table prototypes are the first source experiment for their owners. Most table bytes lack names in the shipped ELFs, so the owner must establish which tables accept an offset representation. L2118 has identifiable vtables, but every page they occupy also has another relocation.

## ELF and snapshot measurements

The archive contains armv7l objects. Counters use 4 KiB pages and the Task 4 snapshot. Section sizes in the table are intersections with the PT_GNU_RELRO byte interval. Padding is the difference from the segment size. The protected range runs from the page containing the start to the rounded-down end. TLS zero-fill occupies thread-local storage and contributes no section bytes to the mapped RELRO image. “Dirty” gives min / median / max Private_Dirty pages across mapped PID-1 services and direct launcher children, including zero-residency mappings.

| Library | RELRO bytes | Section bytes | Padding bytes | Pages with relocation / protected | Dirty pages | Service / launcher mappings |
| --- | --- | --- | --- | --- | --- | --- |
| L1253 | 176128 | .init_array 8, .fini_array 4, .data.rel.ro 175752, .dynamic 296 | 68 | 43 / 43 | 0 / 43 / 43 | 41 / 17 |
| L1252 | 90112 | .init_array 8, .fini_array 4, .data.rel.ro 87548, .dynamic 296 | 2256 | 22 / 22 | 22 / 22 / 22 | 36 / 13 |
| L2118 | 20480 | .init_array 68, .fini_array 4, .data.rel.ro 19832, .dynamic 280 | 296 | 5 / 5 | 0 / 5 / 5 | 76 / 18 |
| L1530 | 16384 | .init_array 4, .fini_array 4, .data.rel.ro 12092, .dynamic 312 | 3972 | 3 / 4 | 0 / 4 / 4 | 69 / 18 |
| L02 | 8192 | .tdata 8, .init_array 12, .data.rel.ro 5444, .dynamic 232, .got 440 | 2056 | 2 / 2 | 0 / 2 / 2 | 81 / 18 |

Absent section entries, including .got where it falls outside RELRO, contribute zero bytes. Page hits measure candidate loader writes. Private_Dirty measures the whole VMA and does not identify its writer. L1530 illustrates the difference.

| Library | Compiler identifiers (.comment) | Language evidence | Defined dynamic exports | DT_FLAGS | DT_FLAGS_1 | Packed / DT_RELR |
| --- | --- | --- | --- | --- | --- | --- |
| L1253 | GCC 14.2.0, clang version 22.1.8 | C-facing ABI¹ | 5344 | SYMBOLIC | NODELETE | Absent |
| L1252 | GCC 14.2.0, clang version 22.1.8 | C-facing ABI¹ | 4376 | SYMBOLIC | NODELETE | Absent |
| L2118 | GCC 14.2.0 | C++ ABI symbols | 6056 | — | — | Absent |
| L1530 | GCC 14.2.0, clang version 22.1.8 | C-facing ABI¹ | 2111 | — | NODELETE | Absent |
| L02 | GCC 14.2.0 | C-facing ABI¹ | 3184 | BIND_NOW STATIC_TLS | NOW | Absent |

¹ The exported names are consistent with C. Stripping prevents ruling out private C++ implementation code. Export counts include defined global, weak or GNU-unique entries with default or protected visibility, including symbol versions.

## Dynamic relocations

Counts include the dynamic relocation tables across the full DSO. The section rows locate their writes and include targets outside RELRO. ARM type names omit the common R_ARM_ prefix. “Symbol-indexed” counts records with a nonzero symbol-table index. A zero-index TLS relocation can still require loader work.

| Library | All RELATIVE | Symbol-indexed | Other zero-index | Distinct write locations in protected pages | Count by target section and type |
| --- | --- | --- | --- | --- | --- |
| L1253 | 17621 | 157 | 0 | 16845 | **.init_array** RELATIVE 2<br>**.fini_array** RELATIVE 1<br>**.data.rel.ro** RELATIVE 16842<br>**.got** RELATIVE 306, GLOB_DAT 9, JUMP_SLOT 148<br>**.data** RELATIVE 470 |
| L1252 | 10069 | 158 | 0 | 9283 | **.init_array** RELATIVE 2<br>**.fini_array** RELATIVE 1<br>**.data.rel.ro** RELATIVE 9280<br>**.got** RELATIVE 343, GLOB_DAT 10, JUMP_SLOT 148<br>**.data** RELATIVE 443 |
| L2118 | 1074 | 4323 | 1 | 3638 | **.init_array** RELATIVE 17<br>**.fini_array** RELATIVE 1<br>**.data.rel.ro** RELATIVE 893, ABS32 2727<br>**.got** RELATIVE 124, GLOB_DAT 505, TLS_DTPMOD32 3, TLS_DTPOFF32 2, JUMP_SLOT 1085<br>**.data** RELATIVE 39, ABS32 2 |
| L1530 | 1693 | 1038 | 0 | 1562 | **.init_array** RELATIVE 1<br>**.fini_array** RELATIVE 1<br>**.data.rel.ro** RELATIVE 1560<br>**.got** RELATIVE 107, GLOB_DAT 38, JUMP_SLOT 1000<br>**.data** RELATIVE 24 |
| L02 | 1073 | 90 | 12 | 1076 | **.tdata** RELATIVE 1, ABS32 1<br>**.init_array** RELATIVE 3<br>**.data.rel.ro** RELATIVE 964<br>**.got** RELATIVE 13, TLS_TPOFF32 14, GLOB_DAT 59, JUMP_SLOT 21<br>**.data** RELATIVE 92, ABS32 7 |

## Symbol attribution inside .data.rel.ro

All five ELFs expose .dynsym only. Each byte is counted once, with priority given to vtables, then typeinfo, then remaining named objects. The largest other objects use per-library aliases ordered by clipped byte size. The local key preserves symbol names. Entries with identical address and size share one rank. Differently sized versions can overlap, so ranked sizes need not sum to the byte union.

| Library | Vtables (B) | Typeinfo and names (B) | Other named (B) | Unattributed (B) | Vtable share | Largest other objects (B) |
| --- | --- | --- | --- | --- | --- | --- |
| L1253 | 0 | 0 | 0 | 175752 | 0.0% | None visible |
| L1252 | 0 | 0 | 4144 | 83404 | 0.0% | O01 28, O02 28, O03 28, O04 28, O05 28, O06 28, O07 28, O08 28, O09 28, O10 28 |
| L2118 | 6788 | 3868 | 592 | 8584 | 34.2% | O01 40, O02 40, O03 40, O04 40, O05 40, O06 40, O07 40, O08 28, O09 28, O10 16 |
| L1530 | 0 | 0 | 0 | 12092 | 0.0% | None visible |
| L02 | 0 | 0 | 1244 | 4200 | 0.0% | O01 540, O02 528, O03 260, O04 260, O05 84, O06 84, O07 20 |

## Bounds by change

Each cell is a ceiling in KiB, per mapped process / combined PID-1 services and all 18 direct launcher children. System sums cap each process at its measured Private_Dirty. The last column restricts launcher credit to the 14 application candidates in the native analysis while retaining the services. The candidates’ loader types are unresolved. A range from zero to each ceiling is consistent with the data.

| Library | Relative vtables alone | Offset tables alone | Layout alone | First owner test | First-test ceiling, services + 14 candidates (KiB) |
| --- | --- | --- | --- | --- | --- |
| L1253 | 0 / 0 | 168 / 9576 | 104 / 5928 | Offset tables | 9072 |
| L1252 | 0 / 0 | 84 / 4116 | 48 / 2352 | Offset tables | 3948 |
| L2118 | 0 / 0 | 0 / 0 | 4 / 372 | Layout | 360 |
| L1530 | 0 / 0 | 8 / 688 | 4 / 344 | Offset tables | 664 |
| L02 | 0 / 0 | 0 / 0 | 0 / 0 | No isolated page demonstrated | 0 |

The relative-vtable ceiling counts pages whose only dynamic writes land in identified _ZTV objects. Hidden vtables could raise this ceiling. Relative vtables change the C++ ABI and require an ecosystem-wide rebuild of code sharing those classes. Offsets require owner source changes. Their generous ceiling allows all non-typeinfo, non-vtable .data.rel.ro destinations to become offset-encoded, including stripped objects, and counts only pages with no other remaining writers. Binary data does not prove that any such table can change. Both calculations hold other object positions fixed.

The layout ceiling packs all distinct four-byte writes into the fewest possible pages and subtracts that minimum from the observed write-page count. Alignment, ABI constraints and other writes reduce the achievable gain. Visibility or -Bsymbolic may replace symbolic relocations with relative ones and reduce lookup work. Updating the same word still dirties its page, giving zero page-saving credit for binding alone. These levers overlap.

The leading tests across distinct libraries have a combined ceiling of 14,752 KiB in the service-plus-launcher population. For services alone the corresponding ceiling is 10,768 KiB. Compare with the 7,144 KiB best five-service consolidation estimate and the 67,452 KiB all-service duplication model. The former covers a different process set. For the same five services as the 7,144 KiB estimate, this model overlaps at most 1,056 KiB (14.8%) of duplicated dirty memory: 672, 336, 16, 32 and 0 KiB in library order. Across all services, the two leading offset-table ceilings overlap up to 9,660 KiB of those two libraries’ 10,156 KiB duplicated RELRO + RW. A large fraction of those two opportunities is therefore in scope. Actual recoverable memory needs a rebuilt image. The library approach preserves process isolation. [Service groups](../task6/service_consolidation_relro.md) · [Launcher cohort](launcher_hydra_estimate.md)

## Controlled armv7l Clang experiment

Clang 22.1.8 and LLD produced two armv7l shared objects from 300 classes, each with two out-of-line virtual functions. Both used PIC, hidden visibility, no RTTI, and RELRO. The relative variant added -fexperimental-relative-c++-abi-vtables. Counts below come from the linked files.

| Variant | PT_GNU_RELRO bytes | Vtable bytes in .data.rel.ro | Dynamic relocations | Pages with targets / protected |
| --- | --- | --- | --- | --- |
| ordinary | 5704 | 4800 | 600 | 2 / 2 |
| relative | 1608 | 0 | 0 | 0 / 1 |

This fixture removes all 600 runtime writes. It isolates local virtual functions and omits the mixed writers in L2118. Support in the product compiler and compatibility of its class consumers remain unverified. Measurements use readelf -Wl, -WS, -Wr, -Ws, -Wd and -p .comment on the archived files and synthetic pair. The per-library and object name key stays in the private workspace.
