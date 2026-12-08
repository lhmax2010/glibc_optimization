# Product TV RELRO and writable-page census

The input was the product TV’s armv7l ELF inventory with glibc **2.40** and one unprivileged smaps pass. The ELF census and process sample have different coverage. Library intent is **unknown** for all image objects. No runtime link/unload conclusion follows from an ELF flag. [Snapshot scope](tv_snapshot_summary.md)

The host had 108,250,664,960 available bytes at transfer resumption. The inventory contained 2,816 regular paths after normalizing the two library roots to the same location. Of those, 2,810 files totaling 666,668,454 B transferred and passed size validation. The local manifest records six unsuccessful regular paths, 1,530 resolved links and five unresolved links. GNU readelf and the scanner parsed all 2,810 transferred ARM shared-object paths, representing 2,805 distinct SHA-256 values.

| Static ELF observation | Distinct objects or symbols |
| --- | ---: |
| DF_1_NODELETE | 270 objects |
| Any STB_GNU_UNIQUE definition | 8 objects |
| STB_GNU_UNIQUE definitions, counted once per distinct ELF | 744 symbols |
| Undefined malloc_trim | 24 objects |
| Undefined mallopt | 0 objects |
| Undefined malloc_info | 2 objects |

The symbol counts apply to copied shared libraries. Executables and the six unsuccessful paths are outside these counts. The exact importing paths and process aliases are recorded locally. The one nonempty smaps matched no DSO importing these allocator APIs, so process coverage for the importers is unavailable. The dynamic symbol evidence neither identifies a trigger nor proves that an import was called. [WS3 source-call follow-up](../task1/malloc_trim_callers.md)

## Attributed private dirty memory

The scanner matched 11 file VMAs in one nonempty smaps and attributed three RELRO and five RW VMAs. Its sample totals were **20 KiB RELRO + 32 KiB RW = 52 KiB Private_Dirty**, with **0 KiB Swap** in those attributed VMAs. **The system-wide total remains unavailable.** The other successes produced empty smaps and 111 reads failed. Attribution scope and page selection follow the scanner contract. [Scanner method](../../../tools/relro_scan/README.md)

All rankable candidates for the observed sample follow. Score is estimated boundary bytes divided by the upper bound on resident dirty tail pages. The rank carries no unobserved process weight. Local artifacts cross-reference the published aliases.

| Segment | Rank | DSO alias | Boundary bytes | Resident dirty tail pages min–max | Score |
| --- | ---: | --- | ---: | ---: | ---: |
| RELRO | 1 | L04 | 476 | 1–1 | 476.00 |
| RELRO | 2 | L01 | 684 | 1–1 | 684.00 |
| RELRO | 3 | L02 | 2044 | 1–1 | 2044.00 |
| RW | 1 | L02 | 204 | 0–1 | 204.00 |
| RW | 2 | L03 | 560 | 1–1 | 560.00 |
| RW | 3 | L04 | 1384 | 1–1 | 1384.00 |
| RW | 4 | L01 | 2612 | 1–1 | 2612.00 |

For libthorvg, the raw PT_GNU_RELRO extent is 8,192 B. The scanner’s allocated-section sum is 6,124 B and includes 84 B of TLS zero-fill. The four sections used in the HQ comparison total 6,040 B on this image. The library was absent from the one nonempty smaps, leaving per-process dirty and swap values unavailable. [Exact comparison](tv_snapshot_summary.md#libthorvg)

The private transfer manifest, full ELF and process join, per-segment ranking TSVs, thorvg process table and alias table are in `temp/task2/tv/`. The loader and libc copies are retained there for the separate source comparison. No product release URLs or raw board records are included in this report.
