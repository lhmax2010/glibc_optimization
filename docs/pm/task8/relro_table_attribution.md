# Pointer tables in two duplicated armv7l libraries

## Public comparison

The largest object in each library is an identifier registry. Together with method/operation descriptors and error-code/string records, it explains why large numbers of relative writes remain in a stripped C library.

Both libraries have public Tizen Base runtime, debuginfo and debugsource RPMs for armv7l. The private package key records the exact URLs, RPM versions, checksums, ELF build IDs, symbol aliases and source locations. The runtime and separate symbol file for each alias had the same GNU build ID. The public build for L1253 was selected from an archived Base snapshot to match the upstream version string in the TV binary. L1252 uses a public maintenance release from the same ABI series. [Archived Base repository](https://download.tizen.org/snapshots/TIZEN/Tizen-8.0/Tizen-8.0-Base/tizen-8.0-base_20260504.013653/repos/standard/) · [Base reference repository](https://download.tizen.org/snapshots/TIZEN/Tizen/Tizen-Base/reference/repos/standard/)

Matching public runtime/debug build IDs were L1253 `1ec8c5580be887bc36e4dbe739614aa9fe113b1c`, L1252 `cbf6a581360caec69ce20585370a10ad8d4ac84e`.

Measurements compare the ELF PT_GNU_RELRO byte extent, the .data.rel.ro section, dynamic relocation entries across the whole DSO and relative entries whose write falls in that section. The acceptance threshold is a 10% absolute difference on each metric. Across the two candidates the largest difference is 1.24%.

| Library | Metric | TV | Public | Difference |
| --- | --- | --- | --- | --- |
| L1253 | RELRO bytes | 176,128 | 175,020 | -0.63% |
| L1253 | .data.rel.ro bytes | 175,752 | 174,704 | -0.60% |
| L1253 | Dynamic relocations | 17,778 | 17,604 | -0.98% |
| L1253 | Section relocations | 16,842 | 16,633 | -1.24% |
| L1253 | Section RELATIVE | 16,842 | 16,633 | -1.24% |
| L1252 | RELRO bytes | 90,112 | 90,112 | +0.00% |
| L1252 | .data.rel.ro bytes | 87,548 | 87,120 | -0.49% |
| L1252 | Dynamic relocations | 10,227 | 10,113 | -1.11% |
| L1252 | Section relocations | 9,280 | 9,177 | -1.11% |
| L1252 | Section RELATIVE | 9,280 | 9,177 | -1.11% |

Both candidates pass the numeric threshold. The estimates below apply to the public ELF layout. A similar aggregate does not verify individual symbol identity or placement in the product. [TV ELF measurements](../task7/relro_top_libraries.md)

The attribution joins allocated ARM dynamic relocation target addresses to sized object symbols in the matching debug ELF. DWARF variable locations, types, initializers and consumer call sites supply the category and source evidence. Definitions and consumers use per-library file aliases. Feasibility and conversion scope in the tables are engineering estimates.

The categories use the declared object type and initializer. Method, algorithm, parameter, schema, dispatch and command descriptor records and vectors of their addresses are grouped together. A mixed record containing a callback is classified by its record type. A homogeneous array of callable addresses is a function-pointer table.

## L1253

Sized object symbols cover 174,704 of 174,704 section bytes (100.000%). The 15 largest cover 57,812 distinct bytes (33.1%). Symbol aliases sharing a start address use the largest extent. The spans count all occupied pages, and write pages count only pages containing a dynamic relocation targeting that object.

| Object | Definition → consumer (file:line) | Bytes | Relocations | Pages spanned / written | Table kind | Offset conversion and scope |
| --- | --- | --- | --- | --- | --- | --- |
| O01 | F01:1121 → F02:227 | 29,952 | 3,582 | 8 / 8 | Structs with embedded pointers (ID, names, encoded identifier) | Library-wide. Pool names and identifier bytes. The lookup API returns an address inside this array, so preserve stable object identity and its pointer view. |
| O02 | F03:123 → F03:210 | 10,000 | 900 | 3 / 3 | Operation or type descriptors (parameter lists) | API-visible callback representation. Compact the internal parameters and decode a pointer-form list at the callback boundary, subject to its lifetime contract. |
| O03 | F04:1995 → F04:2608 | 3,400 | 190 | 1 / 1 | Structs with embedded pointers (control/parameter translations) | Local candidate. Index the names and dispatch handlers through the lookup routine shared by the private translation arrays. |
| O04 | F05:159 → F05:592 | 2,020 | 304 | 1 / 1 | Operation or type descriptors (algorithm catalogue) | Library-wide. Decode compact capability records into the existing exported descriptor cache. Include that writable cache in the footprint comparison. |
| O05 | F06:71 → F06:100 | 1,856 | 345 | 2 / 2 | Operation or type descriptors (algorithm catalogue) | API/ABI-visible query result. Internal offsets require an address-stable provider descriptor view. Fully materializing it can move the cost to writable memory. |
| O06 | F05:464 → F05:513 | 1,856 | 345 | 2 / 2 | Operation or type descriptors (algorithm catalogue) | API/ABI-visible query result. Internal offsets require an address-stable provider descriptor view. Fully materializing it can move the cost to writable memory. |
| O07 | F04:2364 → F04:2615 | 1,560 | 78 | 2 / 2 | Structs with embedded pointers (control/parameter translations) | Local candidate. Index the names and dispatch handlers through the lookup routine shared by the private translation arrays. |
| O08 | F07:2775 → F07:3004 | 1,312 | 165 | 1 / 1 | Structs with embedded pointers (curve records) | Local candidate. Pool the comments and curve data, and index any method selector. Return the same strings and data to existing callers. |
| O09 | F08:17 → F09:267 | 992 | 123 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O10 | F10:17 → F09:267 | 928 | 115 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O11 | F11:17 → F09:267 | 880 | 109 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O12 | F12:518 → F13:22 | 820 | 27 | 2 / 1 | Operation or type descriptors | API-visible method identity. A method registry references these descriptors by address. Preserve their identity and callable hooks when introducing compact storage. |
| O13 | F14:19 → F09:267 | 784 | 97 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O14 | F15:372 → F15:383 | 740 | 36 | 2 / 2 | Operation or type descriptors (parameter lists) | API/ABI-visible parameter descriptors. The query returns this list directly. Offsets require a compatible list with the same lifetime. |
| O15 | F16:19 → F09:267 | 712 | 88 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |

| Category across all sized objects | Declared bytes¹ | Relocations | Pages clear if this category alone converts |
| --- | --- | --- | --- |
| Operation or type descriptors | 120,984 | 10,496 | 16 |
| Structs with embedded pointers | 52,620 | 5,862 | 6 |
| Function pointers | 580 | 145 | 0 |
| String pointers | 344 | 86 | 0 |
| Other | 176 | 44 | 0 |

¹ Declared byte sums can overlap. The distinct-byte coverage above uses interval unions. Ranking the identified categories by relocation count selects Operation or type descriptors, Structs with embedded pointers, Function pointers. Eliminating every write from those categories could clear **0–37 of 43 relocation-hit RELRO pages per mapping (0–148 KiB)** at fixed layout. Restricting conversion to eligible objects in the 15-row list gives 0–7 pages. Mixed pages count once in the joint bound.

The ID registry alone accounts for 3,582 writes, with 6 whole pages whose writes are confined to it. Error-code/string records account for 1,362 writes and 0 such pages. These subsets are already included in the category bounds.

## L1252

Sized object symbols cover 87,104 of 87,120 section bytes (99.982%). The 15 largest cover 39,600 distinct bytes (45.5%). Symbol aliases sharing a start address use the largest extent. The spans count all occupied pages, and write pages count only pages containing a dynamic relocation targeting that object.

| Object | Definition → consumer (file:line) | Bytes | Relocations | Pages spanned / written | Table kind | Offset conversion and scope |
| --- | --- | --- | --- | --- | --- | --- |
| O01 | F01:1082 → F02:230 | 28,680 | 3,437 | 8 / 8 | Structs with embedded pointers (ID, names, encoded identifier) | Library-wide. Pool names and identifier bytes. The lookup API returns an address inside this array, so preserve stable object identity and its pointer view. |
| O02 | F03:16 → F04:351 | 1,400 | 174 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O03 | F05:2801 → F05:3177 | 1,312 | 165 | 1 / 1 | Structs with embedded pointers (curve records) | Local candidate. Pool the comments and curve data, and index any method selector. Return the same strings and data to existing callers. |
| O04 | F06:16 → F04:351 | 920 | 114 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O05 | F06:157 → F04:351 | 912 | 113 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O06 | F07:16 → F04:351 | 824 | 102 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O07 | F08:517 → F09:24 | 720 | 23 | 1 / 1 | Operation or type descriptors | API-visible method identity. A method registry references these descriptors by address. Preserve their identity and callable hooks when introducing compact storage. |
| O08 | F10:158 → F04:351 | 680 | 84 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O09 | F10:16 → F04:351 | 672 | 83 | 2 / 2 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O10 | F07:163 → F04:351 | 592 | 73 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O11 | F11:109 → F04:351 | 592 | 73 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |
| O12 | F12:505 → F12:571 | 588 | 49 | 1 / 1 | Structs with embedded pointers | Local candidate. Compare the input with a pooled string at an offset and retain each tag and string length. |
| O13 | F13:31 → F13:234 | 580 | 16 | 2 / 2 | Structs with embedded pointers | Local candidate. Store an index for each built-in callback and translate it back to the function pointer returned by the lookup. |
| O14 | F14:10 → F15:41 | 576 | 144 | 1 / 1 | Operation or type descriptors (descriptor address vector) | Local candidate for same-image descriptor offsets. Reconstruct the original descriptor address in the indexed public accessor. |
| O15 | F16:16 → F04:351 | 552 | 68 | 1 / 1 | Structs with embedded pointers (error code and string) | Library-wide. Replace code/string pairs with code/offset pairs. Change registration and lookup together: the error registry stores entry addresses. |

| Category across all sized objects | Declared bytes¹ | Relocations | Pages clear if this category alone converts |
| --- | --- | --- | --- |
| Structs with embedded pointers | 51,184 | 6,024 | 6 |
| Operation or type descriptors | 35,540 | 3,058 | 3 |
| String pointers | 208 | 52 | 0 |
| Other | 172 | 43 | 0 |

¹ Declared byte sums can overlap. The distinct-byte coverage above uses interval unions. Ranking the identified categories by relocation count selects Structs with embedded pointers, Operation or type descriptors, String pointers. Eliminating every write from those categories could clear **0–20 of 22 relocation-hit RELRO pages per mapping (0–80 KiB)** at fixed layout. Restricting conversion to eligible objects in the 15-row list gives 0–6 pages. Mixed pages count once in the joint bound.

The ID registry alone accounts for 3,437 writes, with 6 whole pages whose writes are confined to it. Error-code/string records account for 2,250 writes and 0 such pages. These subsets are already included in the category bounds.

## Interpretation

A page receives credit only when every dynamic write in the protected 4 KiB page belongs to an object in the proposed conversion. Initializers, other tables, unassigned writes and writes outside .data.rel.ro can keep a page dirty. Conversion may require accessor changes, grouping strings with their offsets, or maintaining an address-stable public view that itself needs relocation. The estimate assumes no replacement heap allocation and no other startup writes. A specific process can save at most its resident private dirty RELRO pages. Verifying a product saving requires its matching symbol/map files, compile and link flags, table initializers, consumer ABI contracts and an armv7l rebuild followed by a matched per-process smaps comparison.
