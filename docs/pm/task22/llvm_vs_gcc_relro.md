# ARMv7l GCC package proxies and LLVM product images

The population is the Task 4 top 30 by system RELRO Private_Dirty. The product ranking and byte-level layout come from the archived TV artifacts. The comparison searches three public Tizen ARMv7l catalog generations by SONAME and favors packages with a verified upstream version. Same-version builds can still differ in patches, enabled features, symbol visibility and linker policy. These differences cannot be assigned to a compiler alone. [Rank](../task10/evidence/cohorts.json) · [Package trials and ELF measurements](evidence/rpm_comparison.json)

The GCC side requires a GCC marker without a conflicting compiler marker or GNU C/C++ compilation units in build-ID-matched debug information without Clang units. Missing producer information, mixed compilation units and unavailable runtime ELFs are recorded separately in the trial ledger. TV versions use embedded version strings, release-bearing filenames, the GLib micro-version mapping, and the archived libc RPM. The two TLS companion versions are inferred from the paired crypto libraries. A missing TV version stays unverified. [Runtime selection](evidence/rpm_compare.py) · [Debug provenance](evidence/compiler_provenance.py) · [Public ARMv7l packages](https://download.tizen.org/snapshots/TIZEN/Tizen/Tizen-Unified/reference/repos/standard/packages/armv7l/)

Cells show PT_GNU_RELRO bytes / protected pages with relocation writes / other pages with relocation writes / dynamic relocations. A dash means the requested GCC proxy was not established.

| Rank | Library | Upstream TV / GCC | Version status | TV LLVM | Public GCC |
| --- | --- | --- | --- | --- | --- |
| 1 | L1253 | 3.0.20 / 3.5.9 | different | 176128 / 43 / 2 / 17778 | 225280 / 55 / 2 / 22521 |
| 2 | L1252 | 1.1.1zh / 1.1.1w | different | 90112 / 22 / 2 / 10227 | 90112 / 22 / 2 / 10113 |
| 3 | L185 | ? / — | no proven GCC proxy | 311296 / 76 / 8 / 41113 | — |
| 4 | L2951 | 130.0.6723.116 / — | no proven GCC proxy | 2377408 / 577 / 50 / 446131 | — |
| 5 | L2118 | ? / 14.2.0 | unverified | 20480 / 5 / 2 / 5398 | 20480 / 5 / 2 / 5402 |
| 6 | L1633 | 76.1 / 76.1 | same | 45056 / 10 / 1 / 6302 | 41024 / 11 / 1 / 6264 |
| 7 | L2504 | 2.13.5 / 2.13.5 | same | 20480 / 5 / 2 / 4531 | 17060 / 5 / 2 / 4383 |
| 8 | L1629 | 76.1 / 76.1 | same | 36864 / 9 / 2 / 8406 | 36488 / 9 / 2 / 8401 |
| 9 | L1530 | 2.80.5 / 2.80.5 | same | 16384 / 3 / 2 / 2731 | 16384 / 4 / 1 / 2753 |
| 10 | L973 | ? / — | no proven GCC proxy | 65536 / 16 / 1 / 7931 | — |
| 11 | L1408 | 1.25.1 / 1.25.1 | same | 77824 / 19 / 8 / 21681 | 36864 / 9 / 18 / 22249 |
| 12 | L983 | ? / 2.41.2 | unverified | 12288 / 3 / 1 / 687 | 12288 / 3 / 1 / 718 |
| 13 | L1054 | 0.4.82 / 0.4.82 | same | 12288 / 2 / 1 / 1363 | 8368 / 3 / 1 / 1364 |
| 14 | L2113 | 3.0.20 / 3.5.9 | different | 20480 / 5 / 4 / 3110 | 20480 / 5 / 4 / 3023 |
| 15 | L1489 | ? / — | no proven GCC proxy | 12288 / 3 / 2 / 2272 | — |
| 16 | L2420 | ? / 1.3.7 | unverified | 49152 / 12 / 1 / 3286 | 49152 / 12 / 1 / 3289 |
| 17 | L01 | 2.40 / 2.40 | same | 8192 / 2 / 0 / 23 | 8192 / 2 / 1 / 27 |
| 18 | L02 | 2.40 / 2.40 | same | 8192 / 2 / 1 / 1175 | 8192 / 2 / 1 / 1173 |
| 19 | L2112 | 1.1.1zh / 1.1.1w | different | 20480 / 5 / 4 / 2887 | 20480 / 5 / 4 / 2746 |
| 20 | L1271 | 0.26.0 / 0.27.1 | different | 8192 / 2 / 1 / 1366 | 8192 / 2 / 1 / 1529 |
| 21 | L2235 | ? / — | no proven GCC proxy | 32768 / 8 / 1 / 8131 | — |
| 22 | L1487 | 2.6.2 / 2.6.2 | same | 8192 / 2 / 1 / 631 | 5648 / 2 / 1 / 335 |
| 23 | L1539 | 2.80.5 / 2.80.5 | same | 8192 / 2 / 1 / 1034 | 8192 / 2 / 1 / 1031 |
| 24 | L2136 | ? / 244 | unverified | 8192 / 2 / 1 / 884 | 8192 / 2 / 1 / 1096 |
| 25 | L2107 | 3.50.2 / 3.50.2 | same | 8192 / 2 / 3 / 2013 | 0 / 0 / 5 / 2101 |
| 26 | L1928 | 0.38.4 / 0.38.4 | same | 24576 / 6 / 1 / 1213 | 24576 / 6 / 1 / 1247 |
| 27 | L2062 | ? / 2.6.9 | unverified | 8192 / 2 / 2 / 2600 | 4096 / 1 / 2 / 2160 |
| 28 | L1477 | 1.25.1 / 1.25.1 | same | 28672 / 7 / 3 / 7116 | 20480 / 5 / 6 / 7390 |
| 29 | L1711 | 2.40 / 2.40 | same | 4096 / 1 / 1 / 35 | 4096 / 1 / 1 / 35 |
| 30 | L2223 | ? / — | no proven GCC proxy | 16384 / 4 / 1 / 1570 | — |

For the 14 matched upstream versions, the TV has more relocation-written RELRO pages in 3, fewer in 3, and the same count in 8. These are binary layout comparisons, with no smaps-based saving assigned.

## thorvg controlled relink

All LLD rows relink the same c0 object files. g0 is the retained Task 10 GCC/GNU ld control. The page size for counting is 4096 bytes in every row. [Relink procedure](evidence/layout_trials.py) · [Section locations and sizes](evidence/layout.json) · [Baseline package recipe](../task10/llvm_levers.md)

| Variant | RELRO start mod 4096 | RELRO bytes | RO / other write pages | .data.rel.ro start / bytes | .dynamic start | .got start | Relocations |
| --- | --- | --- | --- | --- | --- | --- | --- |
| g0 | 0 | 8192 | 2 / 1 | 0x97014 / 5520 | 0x985a4 | 0x99000 | 1226 |
| c0 | 3744 | 8544 | 3 / 1 | 0x9deb0 / 5824 | 0x9f570 | 0x9f670 | 1187 |
| 4K maximum page | 3744 | 8544 | 3 / 1 | 0x7feb0 / 5824 | 0x81570 | 0x81670 | 1187 |
| separate load segments | 0 | 8192 | 2 / 1 | 0x90010 / 5824 | 0x916d0 | 0x917d0 | 1187 |
| 4K separate load segments | 0 | 8192 | 2 / 1 | 0x7f010 / 5824 | 0x806d0 | 0x807d0 | 1187 |
| eager binding | 3744 | 8544 | 3 / 1 | 0x9deb0 / 5824 | 0x9f570 | 0x9f680 | 1187 |

The c0 RELRO segment begins late in a page. Its pointer data, dynamic section and GOT span three written protected pages. g0 starts RELRO on a page boundary, and its combined GOT begins at the first address after the protected extent. LLD’s separate-loadable-segments policy moves the c0 RELRO start to a page boundary and reduces the protected write count to two with unchanged relocation count. Both controls still have one written RW page. Reducing maximum page size alone leaves the extra protected page. This isolates a linker layout lever for this public build. No TV Pss saving was measured.

## Rankings from the two TV-C sweeps

The tables below rank the current hash-verified TV-C images by the sum of RELRO Private_Dirty across observed processes. The historical comparison above remains a common reference. A current image reuses a historical ELF measurement only when the TV-C digest identifies the same bytes. Ranks can change with workload and process coverage. [Current package and ELF comparisons](evidence/current_comparison.json) · [Current ranks](evidence/current_comparison.py) · [Dirty-memory observations](evidence/domains.json)

### Idle

| Rank | Library | TV-C dirty KiB | TV-C ELF | GCC ELF | TV / GCC upstream | Version comparison |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | L1253 | 9804 | 176128 / 43 / 2 / 17778 | 225280 / 55 / 2 / 22521 | 3.0.20 / 3.5.9 | different |
| 2 | L1252 | 3960 | 90112 / 22 / 2 / 10227 | 90112 / 22 / 2 / 10113 | 1.1.1zh / 1.1.1w | different |
| 3 | L2951 | 2308 | 2377408 / 577 / 50 / 446131 | — | 130.0.6723.116 / — | no proven GCC proxy |
| 4 | L185 | 2128 | 311296 / 76 / 8 / 41113 | — | ? / — | no proven GCC proxy |
| 5 | L2118 | 1960 | 20480 / 5 / 2 / 5398 | 20480 / 5 / 2 / 5402 | ? / 14.2.0 | unverified |
| 6 | L1633 | 1892 | 45056 / 10 / 1 / 6302 | 41024 / 11 / 1 / 6264 | 76.1 / 76.1 | same |
| 7 | L2504 | 1660 | 20480 / 5 / 2 / 4531 | 17060 / 5 / 2 / 4383 | 2.13.5 / 2.13.5 | same |
| 8 | L1629 | 1548 | 36864 / 9 / 2 / 8406 | 36488 / 9 / 2 / 8401 | 76.1 / 76.1 | same |
| 9 | L973 | 1472 | 65536 / 16 / 1 / 7931 | — | ? / — | no proven GCC proxy |
| 10 | L1530 | 1456 | 16384 / 3 / 2 / 2731 | 16384 / 4 / 1 / 2753 | 2.80.5 / 2.80.5 | same |
| 11 | L1408 | 1368 | 77824 / 19 / 8 / 21681 | 36864 / 9 / 18 / 22249 | 1.25.1 / 1.25.1 | same |
| 12 | L983 | 1128 | 12288 / 3 / 1 / 687 | 12288 / 3 / 1 / 718 | ? / 2.41.2 | unverified |
| 13 | L1054 | 1104 | 12288 / 2 / 1 / 1363 | 8368 / 3 / 1 / 1364 | 0.4.82 / 0.4.82 | same |
| 14 | L2420 | 1104 | 49152 / 12 / 1 / 3286 | 49152 / 12 / 1 / 3289 | ? / 1.3.7 | unverified |
| 15 | L1489 | 960 | 12288 / 3 / 2 / 2272 | — | ? / — | no proven GCC proxy |
| 16 | L2113 | 960 | 20480 / 5 / 4 / 3110 | 20480 / 5 / 4 / 3023 | 3.0.20 / 3.5.9 | different |
| 17 | L01 | 832 | 8192 / 2 / 0 / 23 | 8192 / 2 / 1 / 27 | 2.40 / 2.40 | same |
| 18 | L02 | 832 | 8192 / 2 / 1 / 1175 | 8192 / 2 / 1 / 1173 | 2.40 / 2.40 | same |
| 19 | L2235 | 832 | 32768 / 8 / 1 / 8131 | — | ? / — | no proven GCC proxy |
| 20 | L1271 | 776 | 8192 / 2 / 1 / 1366 | 8192 / 2 / 1 / 1529 | 0.26.0 / 0.27.1 | different |
| 21 | L2112 | 740 | 20480 / 5 / 4 / 2887 | 20480 / 5 / 4 / 2746 | 1.1.1zh / 1.1.1w | different |
| 22 | L1487 | 728 | 8192 / 2 / 1 / 631 | 5648 / 2 / 1 / 335 | 2.6.2 / 2.6.2 | same |
| 23 | L1539 | 728 | 8192 / 2 / 1 / 1034 | 8192 / 2 / 1 / 1031 | 2.80.5 / 2.80.5 | same |
| 24 | L2136 | 712 | 8192 / 2 / 1 / 884 | 8192 / 2 / 1 / 1096 | ? / 244 | unverified |
| 25 | L1928 | 696 | 24576 / 6 / 1 / 1213 | 24576 / 6 / 1 / 1247 | 0.38.4 / 0.38.4 | same |
| 26 | L2107 | 624 | 8192 / 2 / 3 / 2013 | 0 / 0 / 5 / 2101 | 3.50.2 / 3.50.2 | same |
| 27 | L1477 | 560 | 28672 / 7 / 3 / 7116 | 20480 / 5 / 6 / 7390 | 1.25.1 / 1.25.1 | same |
| 28 | L2062 | 504 | 8192 / 2 / 2 / 2600 | 4096 / 1 / 2 / 2160 | ? / 2.6.9 | unverified |
| 29 | L2223 | 432 | 16384 / 4 / 1 / 1570 | — | ? / — | no proven GCC proxy |
| 30 | L1401 | 420 | 12288 / 3 / 1 / 2117 | 8192 / 2 / 3 / 2109 | ? / 1.25.1 | unverified |

### Playback

| Rank | Library | TV-C dirty KiB | TV-C ELF | GCC ELF | TV / GCC upstream | Version comparison |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | L1253 | 10148 | 176128 / 43 / 2 / 17778 | 225280 / 55 / 2 / 22521 | 3.0.20 / 3.5.9 | different |
| 2 | L1252 | 4136 | 90112 / 22 / 2 / 10227 | 90112 / 22 / 2 / 10113 | 1.1.1zh / 1.1.1w | different |
| 3 | L2951 | 2308 | 2377408 / 577 / 50 / 446131 | — | 130.0.6723.116 / — | no proven GCC proxy |
| 4 | L185 | 2128 | 311296 / 76 / 8 / 41113 | — | ? / — | no proven GCC proxy |
| 5 | L2118 | 2000 | 20480 / 5 / 2 / 5398 | 20480 / 5 / 2 / 5402 | ? / 14.2.0 | unverified |
| 6 | L1633 | 1980 | 45056 / 10 / 1 / 6302 | 41024 / 11 / 1 / 6264 | 76.1 / 76.1 | same |
| 7 | L2504 | 1700 | 20480 / 5 / 2 / 4531 | 17060 / 5 / 2 / 4383 | 2.13.5 / 2.13.5 | same |
| 8 | L1629 | 1620 | 36864 / 9 / 2 / 8406 | 36488 / 9 / 2 / 8401 | 76.1 / 76.1 | same |
| 9 | L973 | 1600 | 65536 / 16 / 1 / 7931 | — | ? / — | no proven GCC proxy |
| 10 | L1530 | 1488 | 16384 / 3 / 2 / 2731 | 16384 / 4 / 1 / 2753 | 2.80.5 / 2.80.5 | same |
| 11 | L1408 | 1444 | 77824 / 19 / 8 / 21681 | 36864 / 9 / 18 / 22249 | 1.25.1 / 1.25.1 | same |
| 12 | L2420 | 1200 | 49152 / 12 / 1 / 3286 | 49152 / 12 / 1 / 3289 | ? / 1.3.7 | unverified |
| 13 | L983 | 1152 | 12288 / 3 / 1 / 687 | 12288 / 3 / 1 / 718 | ? / 2.41.2 | unverified |
| 14 | L1054 | 1128 | 12288 / 2 / 1 / 1363 | 8368 / 3 / 1 / 1364 | 0.4.82 / 0.4.82 | same |
| 15 | L2113 | 1000 | 20480 / 5 / 4 / 3110 | 20480 / 5 / 4 / 3023 | 3.0.20 / 3.5.9 | different |
| 16 | L1489 | 984 | 12288 / 3 / 2 / 2272 | — | ? / — | no proven GCC proxy |
| 17 | L2235 | 864 | 32768 / 8 / 1 / 8131 | — | ? / — | no proven GCC proxy |
| 18 | L01 | 848 | 8192 / 2 / 0 / 23 | 8192 / 2 / 1 / 27 | 2.40 / 2.40 | same |
| 19 | L02 | 848 | 8192 / 2 / 1 / 1175 | 8192 / 2 / 1 / 1173 | 2.40 / 2.40 | same |
| 20 | L1271 | 792 | 8192 / 2 / 1 / 1366 | 8192 / 2 / 1 / 1529 | 0.26.0 / 0.27.1 | different |
| 21 | L2112 | 780 | 20480 / 5 / 4 / 2887 | 20480 / 5 / 4 / 2746 | 1.1.1zh / 1.1.1w | different |
| 22 | L1487 | 744 | 8192 / 2 / 1 / 631 | 5648 / 2 / 1 / 335 | 2.6.2 / 2.6.2 | same |
| 23 | L1539 | 744 | 8192 / 2 / 1 / 1034 | 8192 / 2 / 1 / 1031 | 2.80.5 / 2.80.5 | same |
| 24 | L1928 | 744 | 24576 / 6 / 1 / 1213 | 24576 / 6 / 1 / 1247 | 0.38.4 / 0.38.4 | same |
| 25 | L2136 | 728 | 8192 / 2 / 1 / 884 | 8192 / 2 / 1 / 1096 | ? / 244 | unverified |
| 26 | L2107 | 640 | 8192 / 2 / 3 / 2013 | 0 / 0 / 5 / 2101 | 3.50.2 / 3.50.2 | same |
| 27 | L1477 | 616 | 28672 / 7 / 3 / 7116 | 20480 / 5 / 6 / 7390 | 1.25.1 / 1.25.1 | same |
| 28 | L2062 | 520 | 8192 / 2 / 2 / 2600 | 4096 / 1 / 2 / 2160 | ? / 2.6.9 | unverified |
| 29 | L2223 | 464 | 16384 / 4 / 1 / 1570 | — | ? / — | no proven GCC proxy |
| 30 | L1401 | 444 | 12288 / 3 / 1 / 2117 | 8192 / 2 / 3 / 2109 | ? / 1.25.1 | unverified |
