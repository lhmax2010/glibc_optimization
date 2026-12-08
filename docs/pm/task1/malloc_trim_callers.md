# WS3 — allocator API imports

The current TV ELF census and process mapping join are unavailable. The November armv7l P0 capture offers an older, targeted symbol inventory. It selected candidate files by a malloc_trim string search. Coverage is constrained to those candidates, so absence in this subset gives no image-wide result for mallopt or malloc_info. P0 Resume 7 captured only the heap mapping of its target and supplies no full process-to-DSO join. [Current TV receipt](board_snapshot_summary.md) · [P0 capture logic](../../../tools/runners/p0_pagemap_residency_20261109/resume7_measure.py#L47-L62)

The 31 saved symbol listings were hash-verified against their local archive inventory and the existing malloc_trim tables reproduced byte for byte. Each candidate’s saved readelf output was also checked for exact undefined mallopt and malloc_info symbols. SHA-256 grouped paths with identical ELF bytes into 20 objects. Nineteen objects import malloc_trim across 30 captured paths. No candidate imports mallopt or malloc_info. One allocator-debug library defines all three APIs and is excluded from the importer count. All object residency intents are **unknown**. [P0 sources](../../../data/raw/p0_pagemap_residency_20261109/derived/readelf_sources.tsv) · [P0 symbol table](../../../data/raw/p0_pagemap_residency_20261109/derived/malloc_trim_symbols.tsv)

| Alias | Object kind | Source component, if in scope | Imported API | P0 source lines | Mapped processes |
| --- | --- | --- | --- | --- | --- |
| ELF-P01 | executable | — | malloc_trim | 2 | unavailable |
| ELF-P02 | executable | — | malloc_trim | 3 | unavailable |
| ELF-P03 | executable | — | malloc_trim | 4, 5 | unavailable |
| ELF-P04 | executable | — | malloc_trim | 6 | unavailable |
| ELF-P05 | executable | — | malloc_trim | 7 | unavailable |
| ELF-P06 | executable | resourced | malloc_trim | 8 | unavailable |
| ELF-P07 | executable | — | malloc_trim | 9 | unavailable |
| ELF-P08 | DSO | — | malloc_trim | 10, 11 | unavailable |
| ELF-P09 | DSO | libapp-core-cpp | malloc_trim | 12, 13 | unavailable |
| ELF-P10 | DSO | libappcore-common | malloc_trim | 14, 15 | unavailable |
| ELF-P11 | DSO | — | malloc_trim | 16, 17, 18 | unavailable |
| ELF-P12 | DSO | — | — (defines the APIs) | 19 | unavailable |
| ELF-P13 | DSO | liblaunchpad | malloc_trim | 20, 21 | unavailable |
| ELF-P14 | DSO | — | malloc_trim | 22, 23 | unavailable |
| ELF-P15 | DSO | — | malloc_trim | 24 | unavailable |
| ELF-P16 | DSO | — | malloc_trim | 25, 26 | unavailable |
| ELF-P17 | DSO | — | malloc_trim | 27, 28 | unavailable |
| ELF-P18 | DSO | — | malloc_trim | 29, 30 | unavailable |
| ELF-P19 | DSO | — | malloc_trim | 31 | unavailable |
| ELF-P20 | DSO | — | malloc_trim | 32 | unavailable |

An undefined import establishes a dynamic symbol reference. It provides no call-site, trigger or argument evidence. [ClineSR instructions](clinesr_callsite_instructions.txt) specify the remaining source trace for resourced, app-core and launchpad.
