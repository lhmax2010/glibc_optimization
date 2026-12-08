# TV RELRO sharing analysis

The TV already had full read access. The read-only pass of process status and smaps attempted 331 processes. It read 330 smaps files and 330 complete Name, PPid and Uid records. 113 smaps files contained mappings. The loader and libc hashes matched the archived inputs. All 30 top-library paths matched the earlier mapping device/inode evidence. ELF attribution uses only the locally retained copies. The scan matched 44,547 file VMAs and attributed 14,493 RELRO VMAs. It excluded 374 other mapped file paths, including ordinary files and executables. [Attribution method](../../../tools/relro_scan/README.md)

## Observed process groups

The process tree uses observed PPid edges. P086 is the preloading launcher candidate with 18 direct children and a parent with the same launcher name. Group A contains those direct children. Group B contains direct children of PID 1. A snapshot parent edge gives current ancestry, which can include reparented processes. Group C contains other observed processes. Launcher roles use names and the observed branching pattern. The record cannot establish which forked children later executed another binary.

| Observed group | Status records | Processes with mappings | Private_Dirty (KiB) | Shared_Dirty (KiB) | Pss (KiB) |
| --- | --- | --- | --- | --- | --- |
| Launcher child | 18 | 18 | 28,412 | 1,444 | 28,553 |
| PID 1 child | 81 | 81 | 62,924 | 0 | 62,930 |
| Other | 231 | 14 | 5,008 | 5,776 | 5,564 |
| Unknown parent | 0 | 0 | 0 | 0 | 0 |
| Total | 330 | 113 | 96,344 | 7,220 | 97,047 |

Shared_Dirty sums per-process mapping counters, so a resident physical page can contribute to multiple rows. Pss weights those mappings proportionally. Private_Dirty summed to **96,344 KiB**, while Pss was **97,047 KiB** for the same attributed VMAs. Frame-level sharing requires page identity evidence.

## Top 30 by resident RELRO Private_Dirty

The parent column counts any observed mapping of the library in the preloading launcher candidate. The child columns cover direct launcher children with a mapping. Nonzero shared dirty shows shared pages in those mappings. It cannot identify the sharing partner.

| Rank | Library | Parent maps it | Launcher children | Children private (KiB) | Children shared (KiB) | All private (KiB) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | L1253 | No | 17 | 2752 | 172 | 9976 |
| 2 | L1252 | No | 13 | 1144 | 0 | 4400 |
| 3 | L185 | No | 5 | 1520 | 0 | 2736 |
| 4 | L2951 | No | 1 | 2308 | 0 | 2308 |
| 5 | L2118 | Yes | 18 | 340 | 20 | 2000 |
| 6 | L1633 | No | 13 | 528 | 44 | 1892 |
| 7 | L2504 | Yes | 18 | 340 | 20 | 1660 |
| 8 | L1629 | No | 13 | 432 | 36 | 1548 |
| 9 | L1530 | Yes | 18 | 272 | 16 | 1456 |
| 10 | L973 | No | 7 | 448 | 0 | 1408 |
| 11 | L1408 | No | 7 | 532 | 0 | 1140 |
| 12 | L983 | Yes | 18 | 204 | 12 | 1128 |
| 13 | L1054 | Yes | 18 | 204 | 12 | 1104 |
| 14 | L2113 | No | 15 | 280 | 20 | 1000 |
| 15 | L1489 | No | 18 | 204 | 12 | 960 |
| 16 | L2420 | No | 6 | 288 | 0 | 912 |
| 17 | L01 | Yes | 18 | 136 | 8 | 864 |
| 18 | L02 | Yes | 18 | 136 | 8 | 864 |
| 19 | L2112 | No | 13 | 260 | 0 | 860 |
| 20 | L1271 | Yes | 18 | 136 | 8 | 776 |
| 21 | L2235 | No | 7 | 224 | 0 | 768 |
| 22 | L1487 | Yes | 18 | 136 | 8 | 728 |
| 23 | L1539 | Yes | 18 | 136 | 8 | 728 |
| 24 | L2136 | Yes | 18 | 136 | 8 | 712 |
| 25 | L2107 | Yes | 17 | 128 | 8 | 648 |
| 26 | L1928 | No | 9 | 192 | 24 | 624 |
| 27 | L2062 | Yes | 15 | 112 | 8 | 528 |
| 28 | L1477 | No | 7 | 196 | 0 | 476 |
| 29 | L1711 | Yes | 18 | 68 | 4 | 400 |
| 30 | L2223 | No | 8 | 112 | 16 | 400 |

<details>
<summary>Per-process RELRO accounting for all top-30 mappings</summary>

A dash means no attributed RELRO VMA for that mapping.

| Rank | Library | Process | Group | Private_Dirty (KiB) | Shared_Dirty (KiB) | Pss (KiB) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | L1253 | P090 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P106 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P109 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P110 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P114 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P121 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P181 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P182 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P183 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P184 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P185 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P187 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P188 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P189 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P193 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P194 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P196 | Launcher child | 0 | 172 | 34 |
| 1 | L1253 | P197 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P200 | Other | 0 | 172 | 34 |
| 1 | L1253 | P203 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P204 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P206 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P207 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P213 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P216 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P218 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P220 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P221 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P228 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P230 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P231 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P232 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P240 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P241 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P243 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P244 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P248 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P249 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P251 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P252 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P253 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P255 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P259 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P263 | Other | 172 | 0 | 172 |
| 1 | L1253 | P267 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P268 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P269 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P270 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P271 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P272 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P277 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P278 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P279 | Launcher child | 172 | 0 | 172 |
| 1 | L1253 | P287 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P288 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P289 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P290 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P291 | Other | 0 | 172 | 34 |
| 1 | L1253 | P297 | Other | 0 | 172 | 34 |
| 1 | L1253 | P302 | Other | 0 | 172 | 34 |
| 1 | L1253 | P303 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P318 | PID 1 child | 172 | 0 | 172 |
| 1 | L1253 | P327 | PID 1 child | 172 | 0 | 172 |
| 2 | L1252 | P106 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P109 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P110 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P121 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P182 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P183 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P184 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P185 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P186 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P187 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P188 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P189 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P194 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P197 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P200 | Other | 88 | 0 | 88 |
| 2 | L1252 | P202 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P203 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P204 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P206 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P207 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P208 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P213 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P216 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P218 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P220 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P221 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P230 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P231 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P240 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P241 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P243 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P244 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P248 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P251 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P252 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P253 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P255 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P259 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P268 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P269 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P270 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P274 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P277 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P278 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P279 | Launcher child | 88 | 0 | 88 |
| 2 | L1252 | P287 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P290 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P303 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P318 | PID 1 child | 88 | 0 | 88 |
| 2 | L1252 | P327 | PID 1 child | 88 | 0 | 88 |
| 3 | L185 | P090 | PID 1 child | 304 | 0 | 304 |
| 3 | L185 | P109 | Launcher child | 304 | 0 | 304 |
| 3 | L185 | P110 | Launcher child | 304 | 0 | 304 |
| 3 | L185 | P114 | Launcher child | 304 | 0 | 304 |
| 3 | L185 | P121 | Launcher child | 304 | 0 | 304 |
| 3 | L185 | P194 | Launcher child | 304 | 0 | 304 |
| 3 | L185 | P200 | Other | 304 | 0 | 304 |
| 3 | L185 | P291 | Other | 304 | 0 | 304 |
| 3 | L185 | P297 | Other | 304 | 0 | 304 |
| 4 | L2951 | P110 | Launcher child | 2308 | 0 | 2308 |
| 5 | L2118 | P001 | Other | 20 | 0 | 20 |
| 5 | L2118 | P081 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P082 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P083 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P084 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P086 | Other | 20 | 0 | 20 |
| 5 | L2118 | P088 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P089 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P090 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P091 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P106 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P109 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P110 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P112 | Other | 20 | 0 | 20 |
| 5 | L2118 | P114 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P119 | Other | 20 | 0 | 20 |
| 5 | L2118 | P121 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P178 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P179 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P180 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P181 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P182 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P183 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P184 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P185 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P186 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P187 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P188 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P189 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P190 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P191 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P192 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P193 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P194 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P196 | Launcher child | 0 | 20 | 3 |
| 5 | L2118 | P197 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P200 | Other | 0 | 20 | 3 |
| 5 | L2118 | P202 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P203 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P204 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P205 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P206 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P207 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P208 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P210 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P211 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P212 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P213 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P214 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P215 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P216 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P218 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P219 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P220 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P221 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P228 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P230 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P231 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P232 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P234 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P235 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P238 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P239 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P240 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P241 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P243 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P244 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P245 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P247 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P248 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P249 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P251 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P252 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P253 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P254 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P255 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P256 | Other | 20 | 0 | 20 |
| 5 | L2118 | P259 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P260 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P262 | Other | 20 | 0 | 20 |
| 5 | L2118 | P263 | Other | 20 | 0 | 20 |
| 5 | L2118 | P264 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P266 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P267 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P268 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P269 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P270 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P271 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P272 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P276 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P277 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P278 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P279 | Launcher child | 20 | 0 | 20 |
| 5 | L2118 | P285 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P287 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P288 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P289 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P290 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P291 | Other | 0 | 20 | 3 |
| 5 | L2118 | P297 | Other | 0 | 20 | 3 |
| 5 | L2118 | P302 | Other | 0 | 20 | 3 |
| 5 | L2118 | P303 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P312 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P318 | PID 1 child | 20 | 0 | 20 |
| 5 | L2118 | P327 | PID 1 child | 20 | 0 | 20 |
| 6 | L1633 | P106 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P109 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P110 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P121 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P182 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P183 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P184 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P185 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P187 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P188 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P194 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P196 | Launcher child | 0 | 44 | 8 |
| 6 | L1633 | P200 | Other | 0 | 44 | 8 |
| 6 | L1633 | P203 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P204 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P206 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P207 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P213 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P218 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P220 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P221 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P228 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P230 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P231 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P240 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P241 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P243 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P244 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P248 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P251 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P252 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P253 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P259 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P268 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P269 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P276 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P277 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P279 | Launcher child | 44 | 0 | 44 |
| 6 | L1633 | P287 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P289 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P290 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P291 | Other | 0 | 44 | 8 |
| 6 | L1633 | P297 | Other | 0 | 44 | 8 |
| 6 | L1633 | P302 | Other | 0 | 44 | 8 |
| 6 | L1633 | P303 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P312 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P318 | PID 1 child | 44 | 0 | 44 |
| 6 | L1633 | P327 | PID 1 child | 44 | 0 | 44 |
| 7 | L2504 | P082 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P084 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P086 | Other | 20 | 0 | 20 |
| 7 | L2504 | P088 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P089 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P090 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P091 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P106 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P109 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P110 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P114 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P119 | Other | 20 | 0 | 20 |
| 7 | L2504 | P121 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P178 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P179 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P180 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P181 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P182 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P183 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P184 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P185 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P186 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P187 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P188 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P189 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P190 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P193 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P194 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P196 | Launcher child | 0 | 20 | 3 |
| 7 | L2504 | P197 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P200 | Other | 0 | 20 | 3 |
| 7 | L2504 | P202 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P203 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P204 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P206 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P207 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P212 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P213 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P215 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P216 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P218 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P219 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P220 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P221 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P228 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P230 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P231 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P234 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P235 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P238 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P240 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P241 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P243 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P244 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P245 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P248 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P249 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P251 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P252 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P253 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P255 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P256 | Other | 20 | 0 | 20 |
| 7 | L2504 | P259 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P263 | Other | 20 | 0 | 20 |
| 7 | L2504 | P264 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P266 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P267 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P268 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P269 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P270 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P271 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P272 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P276 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P277 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P278 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P279 | Launcher child | 20 | 0 | 20 |
| 7 | L2504 | P285 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P287 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P288 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P289 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P290 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P291 | Other | 0 | 20 | 3 |
| 7 | L2504 | P297 | Other | 0 | 20 | 3 |
| 7 | L2504 | P302 | Other | 0 | 20 | 3 |
| 7 | L2504 | P303 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P312 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P318 | PID 1 child | 20 | 0 | 20 |
| 7 | L2504 | P327 | PID 1 child | 20 | 0 | 20 |
| 8 | L1629 | P106 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P109 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P110 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P121 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P182 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P183 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P184 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P185 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P187 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P188 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P194 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P196 | Launcher child | 0 | 36 | 7 |
| 8 | L1629 | P200 | Other | 0 | 36 | 7 |
| 8 | L1629 | P203 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P204 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P206 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P207 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P213 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P218 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P220 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P221 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P228 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P230 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P231 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P240 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P241 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P243 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P244 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P248 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P251 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P252 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P253 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P259 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P268 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P269 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P276 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P277 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P279 | Launcher child | 36 | 0 | 36 |
| 8 | L1629 | P287 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P289 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P290 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P291 | Other | 0 | 36 | 7 |
| 8 | L1629 | P297 | Other | 0 | 36 | 7 |
| 8 | L1629 | P302 | Other | 0 | 36 | 7 |
| 8 | L1629 | P303 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P312 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P318 | PID 1 child | 36 | 0 | 36 |
| 8 | L1629 | P327 | PID 1 child | 36 | 0 | 36 |
| 9 | L1530 | P082 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P083 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P084 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P086 | Other | 16 | 0 | 16 |
| 9 | L1530 | P088 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P089 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P090 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P091 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P106 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P109 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P110 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P112 | Other | 16 | 0 | 16 |
| 9 | L1530 | P114 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P119 | Other | 16 | 0 | 16 |
| 9 | L1530 | P121 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P178 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P179 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P180 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P181 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P182 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P183 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P184 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P185 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P186 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P187 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P188 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P189 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P190 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P191 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P193 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P194 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P196 | Launcher child | 0 | 16 | 3 |
| 9 | L1530 | P197 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P200 | Other | 0 | 16 | 3 |
| 9 | L1530 | P202 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P203 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P204 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P205 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P206 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P207 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P208 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P211 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P212 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P213 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P215 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P216 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P218 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P219 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P220 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P221 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P228 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P230 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P231 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P234 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P235 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P238 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P239 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P240 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P241 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P243 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P244 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P245 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P247 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P248 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P249 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P251 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P252 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P253 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P255 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P256 | Other | 16 | 0 | 16 |
| 9 | L1530 | P259 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P263 | Other | 16 | 0 | 16 |
| 9 | L1530 | P264 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P266 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P267 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P268 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P269 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P270 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P271 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P272 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P276 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P277 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P278 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P279 | Launcher child | 16 | 0 | 16 |
| 9 | L1530 | P285 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P287 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P288 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P289 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P290 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P291 | Other | 0 | 16 | 3 |
| 9 | L1530 | P297 | Other | 0 | 16 | 3 |
| 9 | L1530 | P302 | Other | 0 | 16 | 3 |
| 9 | L1530 | P303 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P312 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P318 | PID 1 child | 16 | 0 | 16 |
| 9 | L1530 | P327 | PID 1 child | 16 | 0 | 16 |
| 10 | L973 | P090 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P109 | Launcher child | 64 | 0 | 64 |
| 10 | L973 | P110 | Launcher child | 64 | 0 | 64 |
| 10 | L973 | P114 | Launcher child | 64 | 0 | 64 |
| 10 | L973 | P121 | Launcher child | 64 | 0 | 64 |
| 10 | L973 | P182 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P185 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P188 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P189 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P197 | Launcher child | 64 | 0 | 64 |
| 10 | L973 | P200 | Other | 64 | 0 | 64 |
| 10 | L973 | P203 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P206 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P221 | Launcher child | 64 | 0 | 64 |
| 10 | L973 | P243 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P247 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P251 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P253 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P259 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P268 | Launcher child | 64 | 0 | 64 |
| 10 | L973 | P289 | PID 1 child | 64 | 0 | 64 |
| 10 | L973 | P312 | PID 1 child | 64 | 0 | 64 |
| 11 | L1408 | P109 | Launcher child | 76 | 0 | 76 |
| 11 | L1408 | P110 | Launcher child | 76 | 0 | 76 |
| 11 | L1408 | P114 | Launcher child | 76 | 0 | 76 |
| 11 | L1408 | P121 | Launcher child | 76 | 0 | 76 |
| 11 | L1408 | P185 | PID 1 child | 76 | 0 | 76 |
| 11 | L1408 | P193 | Launcher child | 76 | 0 | 76 |
| 11 | L1408 | P194 | Launcher child | 76 | 0 | 76 |
| 11 | L1408 | P197 | Launcher child | 76 | 0 | 76 |
| 11 | L1408 | P200 | Other | 76 | 0 | 76 |
| 11 | L1408 | P203 | PID 1 child | 76 | 0 | 76 |
| 11 | L1408 | P243 | PID 1 child | 76 | 0 | 76 |
| 11 | L1408 | P249 | PID 1 child | 76 | 0 | 76 |
| 11 | L1408 | P251 | PID 1 child | 76 | 0 | 76 |
| 11 | L1408 | P253 | PID 1 child | 76 | 0 | 76 |
| 11 | L1408 | P288 | PID 1 child | 76 | 0 | 76 |
| 12 | L983 | P001 | Other | 12 | 0 | 12 |
| 12 | L983 | P082 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P083 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P084 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P086 | Other | 12 | 0 | 12 |
| 12 | L983 | P088 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P089 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P090 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P091 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P106 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P109 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P110 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P112 | Other | 12 | 0 | 12 |
| 12 | L983 | P114 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P119 | Other | 12 | 0 | 12 |
| 12 | L983 | P121 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P178 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P179 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P180 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P181 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P182 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P183 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P184 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P185 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P186 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P187 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P188 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P189 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P190 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P191 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P193 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P194 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P196 | Launcher child | 0 | 12 | 2 |
| 12 | L983 | P197 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P200 | Other | 0 | 12 | 2 |
| 12 | L983 | P202 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P203 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P204 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P205 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P206 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P207 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P208 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P210 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P211 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P212 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P213 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P214 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P215 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P216 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P218 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P219 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P220 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P221 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P228 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P230 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P231 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P234 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P235 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P238 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P239 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P240 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P241 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P243 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P244 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P245 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P247 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P248 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P249 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P251 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P252 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P253 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P255 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P256 | Other | 12 | 0 | 12 |
| 12 | L983 | P259 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P263 | Other | 12 | 0 | 12 |
| 12 | L983 | P264 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P266 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P267 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P268 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P269 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P270 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P271 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P272 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P276 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P277 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P278 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P279 | Launcher child | 12 | 0 | 12 |
| 12 | L983 | P285 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P287 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P288 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P289 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P290 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P291 | Other | 0 | 12 | 2 |
| 12 | L983 | P297 | Other | 0 | 12 | 2 |
| 12 | L983 | P302 | Other | 0 | 12 | 2 |
| 12 | L983 | P303 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P312 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P318 | PID 1 child | 12 | 0 | 12 |
| 12 | L983 | P327 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P081 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P082 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P083 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P084 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P086 | Other | 12 | 0 | 12 |
| 13 | L1054 | P088 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P089 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P090 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P091 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P106 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P109 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P110 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P112 | Other | 12 | 0 | 12 |
| 13 | L1054 | P114 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P119 | Other | 12 | 0 | 12 |
| 13 | L1054 | P121 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P178 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P179 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P180 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P181 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P182 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P183 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P184 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P185 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P186 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P187 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P188 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P189 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P190 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P191 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P193 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P194 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P196 | Launcher child | 0 | 12 | 2 |
| 13 | L1054 | P197 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P200 | Other | 0 | 12 | 2 |
| 13 | L1054 | P202 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P203 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P204 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P205 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P206 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P207 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P208 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P211 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P212 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P213 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P215 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P216 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P218 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P219 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P220 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P221 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P228 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P230 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P231 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P234 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P235 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P238 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P239 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P240 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P241 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P243 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P244 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P245 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P247 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P248 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P249 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P251 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P252 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P253 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P255 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P256 | Other | 12 | 0 | 12 |
| 13 | L1054 | P259 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P263 | Other | 12 | 0 | 12 |
| 13 | L1054 | P264 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P266 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P267 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P268 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P269 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P270 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P271 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P272 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P276 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P277 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P278 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P279 | Launcher child | 12 | 0 | 12 |
| 13 | L1054 | P285 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P287 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P288 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P289 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P290 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P291 | Other | 0 | 12 | 2 |
| 13 | L1054 | P297 | Other | 0 | 12 | 2 |
| 13 | L1054 | P302 | Other | 0 | 12 | 2 |
| 13 | L1054 | P303 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P312 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P318 | PID 1 child | 12 | 0 | 12 |
| 13 | L1054 | P327 | PID 1 child | 12 | 0 | 12 |
| 14 | L2113 | P090 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P106 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P109 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P110 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P114 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P121 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P181 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P182 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P183 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P184 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P185 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P187 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P188 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P189 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P193 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P194 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P196 | Launcher child | 0 | 20 | 3 |
| 14 | L2113 | P197 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P200 | Other | 0 | 20 | 3 |
| 14 | L2113 | P203 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P204 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P207 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P213 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P218 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P220 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P221 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P228 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P230 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P231 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P240 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P243 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P244 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P248 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P249 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P251 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P252 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P253 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P255 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P259 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P263 | Other | 20 | 0 | 20 |
| 14 | L2113 | P268 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P269 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P272 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P277 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P279 | Launcher child | 20 | 0 | 20 |
| 14 | L2113 | P287 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P288 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P289 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P290 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P291 | Other | 0 | 20 | 3 |
| 14 | L2113 | P297 | Other | 0 | 20 | 3 |
| 14 | L2113 | P302 | Other | 0 | 20 | 3 |
| 14 | L2113 | P303 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P318 | PID 1 child | 20 | 0 | 20 |
| 14 | L2113 | P327 | PID 1 child | 20 | 0 | 20 |
| 15 | L1489 | P088 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P089 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P090 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P106 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P109 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P110 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P112 | Other | 12 | 0 | 12 |
| 15 | L1489 | P114 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P119 | Other | 12 | 0 | 12 |
| 15 | L1489 | P121 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P179 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P180 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P181 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P182 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P183 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P184 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P185 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P186 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P187 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P188 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P189 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P191 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P193 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P194 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P196 | Launcher child | 0 | 12 | 2 |
| 15 | L1489 | P197 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P200 | Other | 0 | 12 | 2 |
| 15 | L1489 | P202 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P203 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P204 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P205 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P206 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P207 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P208 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P211 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P213 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P215 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P216 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P218 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P219 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P220 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P221 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P228 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P230 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P231 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P234 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P235 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P238 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P239 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P240 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P241 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P243 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P244 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P247 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P248 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P249 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P251 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P252 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P253 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P255 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P259 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P263 | Other | 12 | 0 | 12 |
| 15 | L1489 | P266 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P267 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P268 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P269 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P270 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P271 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P272 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P276 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P277 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P278 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P279 | Launcher child | 12 | 0 | 12 |
| 15 | L1489 | P285 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P287 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P288 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P289 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P290 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P291 | Other | 0 | 12 | 2 |
| 15 | L1489 | P297 | Other | 0 | 12 | 2 |
| 15 | L1489 | P302 | Other | 0 | 12 | 2 |
| 15 | L1489 | P303 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P312 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P318 | PID 1 child | 12 | 0 | 12 |
| 15 | L1489 | P327 | PID 1 child | 12 | 0 | 12 |
| 16 | L2420 | P110 | Launcher child | 48 | 0 | 48 |
| 16 | L2420 | P114 | Launcher child | 48 | 0 | 48 |
| 16 | L2420 | P121 | Launcher child | 48 | 0 | 48 |
| 16 | L2420 | P185 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P186 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P187 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P188 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P189 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P194 | Launcher child | 48 | 0 | 48 |
| 16 | L2420 | P200 | Other | 48 | 0 | 48 |
| 16 | L2420 | P205 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P207 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P216 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P219 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P221 | Launcher child | 48 | 0 | 48 |
| 16 | L2420 | P243 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P247 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P251 | PID 1 child | 48 | 0 | 48 |
| 16 | L2420 | P268 | Launcher child | 48 | 0 | 48 |
| 17 | L01 | P001 | Other | 8 | 0 | 8 |
| 17 | L01 | P081 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P082 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P083 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P084 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P085 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P086 | Other | 8 | 0 | 8 |
| 17 | L01 | P088 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P089 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P090 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P091 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P106 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P109 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P110 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P112 | Other | 8 | 0 | 8 |
| 17 | L01 | P113 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P114 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P115 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P118 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P119 | Other | 8 | 0 | 8 |
| 17 | L01 | P121 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P169 | Other | 8 | 0 | 8 |
| 17 | L01 | P178 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P179 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P180 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P181 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P182 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P183 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P184 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P185 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P186 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P187 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P188 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P189 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P190 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P191 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P192 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P193 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P194 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P196 | Launcher child | 0 | 8 | 1 |
| 17 | L01 | P197 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P200 | Other | 0 | 8 | 1 |
| 17 | L01 | P202 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P203 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P204 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P205 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P206 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P207 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P208 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P210 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P211 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P212 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P213 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P214 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P215 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P216 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P218 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P219 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P220 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P221 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P228 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P230 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P231 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P232 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P234 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P235 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P238 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P239 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P240 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P241 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P243 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P244 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P245 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P247 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P248 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P249 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P251 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P252 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P253 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P254 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P255 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P256 | Other | 8 | 0 | 8 |
| 17 | L01 | P259 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P260 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P261 | Other | 8 | 0 | 8 |
| 17 | L01 | P262 | Other | 8 | 0 | 8 |
| 17 | L01 | P263 | Other | 8 | 0 | 8 |
| 17 | L01 | P264 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P266 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P267 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P268 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P269 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P270 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P271 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P272 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P274 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P276 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P277 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P278 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P279 | Launcher child | 8 | 0 | 8 |
| 17 | L01 | P280 | Other | 8 | 0 | 8 |
| 17 | L01 | P285 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P287 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P288 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P289 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P290 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P291 | Other | 0 | 8 | 1 |
| 17 | L01 | P297 | Other | 0 | 8 | 1 |
| 17 | L01 | P302 | Other | 0 | 8 | 1 |
| 17 | L01 | P303 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P312 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P318 | PID 1 child | 8 | 0 | 8 |
| 17 | L01 | P327 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P001 | Other | 8 | 0 | 8 |
| 18 | L02 | P081 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P082 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P083 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P084 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P085 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P086 | Other | 8 | 0 | 8 |
| 18 | L02 | P088 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P089 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P090 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P091 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P106 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P109 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P110 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P112 | Other | 8 | 0 | 8 |
| 18 | L02 | P113 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P114 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P115 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P118 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P119 | Other | 8 | 0 | 8 |
| 18 | L02 | P121 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P169 | Other | 8 | 0 | 8 |
| 18 | L02 | P178 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P179 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P180 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P181 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P182 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P183 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P184 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P185 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P186 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P187 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P188 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P189 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P190 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P191 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P192 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P193 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P194 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P196 | Launcher child | 0 | 8 | 1 |
| 18 | L02 | P197 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P200 | Other | 0 | 8 | 1 |
| 18 | L02 | P202 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P203 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P204 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P205 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P206 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P207 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P208 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P210 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P211 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P212 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P213 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P214 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P215 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P216 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P218 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P219 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P220 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P221 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P228 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P230 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P231 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P232 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P234 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P235 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P238 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P239 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P240 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P241 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P243 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P244 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P245 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P247 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P248 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P249 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P251 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P252 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P253 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P254 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P255 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P256 | Other | 8 | 0 | 8 |
| 18 | L02 | P259 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P260 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P261 | Other | 8 | 0 | 8 |
| 18 | L02 | P262 | Other | 8 | 0 | 8 |
| 18 | L02 | P263 | Other | 8 | 0 | 8 |
| 18 | L02 | P264 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P266 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P267 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P268 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P269 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P270 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P271 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P272 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P274 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P276 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P277 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P278 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P279 | Launcher child | 8 | 0 | 8 |
| 18 | L02 | P280 | Other | 8 | 0 | 8 |
| 18 | L02 | P285 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P287 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P288 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P289 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P290 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P291 | Other | 0 | 8 | 1 |
| 18 | L02 | P297 | Other | 0 | 8 | 1 |
| 18 | L02 | P302 | Other | 0 | 8 | 1 |
| 18 | L02 | P303 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P312 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P318 | PID 1 child | 8 | 0 | 8 |
| 18 | L02 | P327 | PID 1 child | 8 | 0 | 8 |
| 19 | L2112 | P106 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P109 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P110 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P121 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P182 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P184 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P185 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P187 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P188 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P194 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P197 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P200 | Other | 20 | 0 | 20 |
| 19 | L2112 | P203 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P204 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P207 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P208 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P213 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P218 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P220 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P221 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P230 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P231 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P240 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P241 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P243 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P244 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P248 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P251 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P252 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P253 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P255 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P259 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P268 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P269 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P270 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P277 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P278 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P279 | Launcher child | 20 | 0 | 20 |
| 19 | L2112 | P287 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P290 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P303 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P318 | PID 1 child | 20 | 0 | 20 |
| 19 | L2112 | P327 | PID 1 child | 20 | 0 | 20 |
| 20 | L1271 | P001 | Other | 8 | 0 | 8 |
| 20 | L1271 | P081 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P082 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P083 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P084 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P086 | Other | 8 | 0 | 8 |
| 20 | L1271 | P088 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P089 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P090 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P091 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P106 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P109 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P110 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P112 | Other | 8 | 0 | 8 |
| 20 | L1271 | P114 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P119 | Other | 8 | 0 | 8 |
| 20 | L1271 | P121 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P178 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P179 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P180 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P181 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P182 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P183 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P184 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P185 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P186 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P187 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P188 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P189 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P190 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P191 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P192 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P193 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P194 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P196 | Launcher child | 0 | 8 | 1 |
| 20 | L1271 | P197 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P200 | Other | 0 | 8 | 1 |
| 20 | L1271 | P202 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P203 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P204 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P205 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P206 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P207 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P208 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P210 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P211 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P212 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P213 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P214 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P215 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P216 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P218 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P219 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P220 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P221 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P228 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P230 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P231 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P232 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P234 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P235 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P238 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P239 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P240 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P241 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P243 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P244 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P245 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P247 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P248 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P249 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P251 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P252 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P253 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P255 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P256 | Other | 8 | 0 | 8 |
| 20 | L1271 | P259 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P263 | Other | 8 | 0 | 8 |
| 20 | L1271 | P264 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P266 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P267 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P268 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P269 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P270 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P271 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P272 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P276 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P277 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P278 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P279 | Launcher child | 8 | 0 | 8 |
| 20 | L1271 | P285 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P287 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P288 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P289 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P290 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P291 | Other | 0 | 8 | 1 |
| 20 | L1271 | P297 | Other | 0 | 8 | 1 |
| 20 | L1271 | P302 | Other | 0 | 8 | 1 |
| 20 | L1271 | P303 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P312 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P318 | PID 1 child | 8 | 0 | 8 |
| 20 | L1271 | P327 | PID 1 child | 8 | 0 | 8 |
| 21 | L2235 | P090 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P109 | Launcher child | 32 | 0 | 32 |
| 21 | L2235 | P110 | Launcher child | 32 | 0 | 32 |
| 21 | L2235 | P121 | Launcher child | 32 | 0 | 32 |
| 21 | L2235 | P181 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P182 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P184 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P185 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P187 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P188 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P194 | Launcher child | 32 | 0 | 32 |
| 21 | L2235 | P200 | Other | 32 | 0 | 32 |
| 21 | L2235 | P203 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P206 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P207 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P216 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P221 | Launcher child | 32 | 0 | 32 |
| 21 | L2235 | P241 | Launcher child | 32 | 0 | 32 |
| 21 | L2235 | P243 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P251 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P253 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P268 | Launcher child | 32 | 0 | 32 |
| 21 | L2235 | P276 | PID 1 child | 32 | 0 | 32 |
| 21 | L2235 | P312 | PID 1 child | 32 | 0 | 32 |
| 22 | L1487 | P082 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P083 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P084 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P086 | Other | 8 | 0 | 8 |
| 22 | L1487 | P088 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P089 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P090 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P091 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P106 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P109 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P110 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P112 | Other | 8 | 0 | 8 |
| 22 | L1487 | P114 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P119 | Other | 8 | 0 | 8 |
| 22 | L1487 | P121 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P178 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P179 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P180 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P181 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P182 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P183 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P184 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P185 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P186 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P187 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P188 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P189 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P190 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P191 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P193 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P194 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P196 | Launcher child | 0 | 8 | 1 |
| 22 | L1487 | P197 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P200 | Other | 0 | 8 | 1 |
| 22 | L1487 | P202 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P203 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P204 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P205 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P206 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P207 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P208 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P211 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P212 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P213 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P215 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P216 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P218 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P219 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P220 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P221 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P228 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P230 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P231 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P234 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P235 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P238 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P239 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P240 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P241 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P243 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P244 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P245 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P247 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P248 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P249 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P251 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P252 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P253 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P255 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P256 | Other | 8 | 0 | 8 |
| 22 | L1487 | P259 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P263 | Other | 8 | 0 | 8 |
| 22 | L1487 | P264 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P266 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P267 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P268 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P269 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P270 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P271 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P272 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P276 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P277 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P278 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P279 | Launcher child | 8 | 0 | 8 |
| 22 | L1487 | P285 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P287 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P288 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P289 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P290 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P291 | Other | 0 | 8 | 1 |
| 22 | L1487 | P297 | Other | 0 | 8 | 1 |
| 22 | L1487 | P302 | Other | 0 | 8 | 1 |
| 22 | L1487 | P303 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P312 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P318 | PID 1 child | 8 | 0 | 8 |
| 22 | L1487 | P327 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P082 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P083 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P084 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P086 | Other | 8 | 0 | 8 |
| 23 | L1539 | P088 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P089 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P090 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P091 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P106 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P109 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P110 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P112 | Other | 8 | 0 | 8 |
| 23 | L1539 | P114 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P119 | Other | 8 | 0 | 8 |
| 23 | L1539 | P121 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P178 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P179 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P180 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P181 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P182 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P183 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P184 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P185 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P186 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P187 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P188 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P189 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P190 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P191 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P193 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P194 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P196 | Launcher child | 0 | 8 | 1 |
| 23 | L1539 | P197 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P200 | Other | 0 | 8 | 1 |
| 23 | L1539 | P202 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P203 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P204 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P205 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P206 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P207 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P208 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P211 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P212 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P213 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P215 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P216 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P218 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P219 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P220 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P221 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P228 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P230 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P231 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P234 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P235 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P238 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P239 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P240 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P241 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P243 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P244 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P245 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P247 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P248 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P249 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P251 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P252 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P253 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P255 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P256 | Other | 8 | 0 | 8 |
| 23 | L1539 | P259 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P263 | Other | 8 | 0 | 8 |
| 23 | L1539 | P264 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P266 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P267 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P268 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P269 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P270 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P271 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P272 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P276 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P277 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P278 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P279 | Launcher child | 8 | 0 | 8 |
| 23 | L1539 | P285 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P287 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P288 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P289 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P290 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P291 | Other | 0 | 8 | 1 |
| 23 | L1539 | P297 | Other | 0 | 8 | 1 |
| 23 | L1539 | P302 | Other | 0 | 8 | 1 |
| 23 | L1539 | P303 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P312 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P318 | PID 1 child | 8 | 0 | 8 |
| 23 | L1539 | P327 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P082 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P084 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P086 | Other | 8 | 0 | 8 |
| 24 | L2136 | P088 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P089 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P090 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P091 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P106 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P109 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P110 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P112 | Other | 8 | 0 | 8 |
| 24 | L2136 | P114 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P119 | Other | 8 | 0 | 8 |
| 24 | L2136 | P121 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P178 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P179 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P180 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P181 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P182 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P183 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P184 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P185 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P186 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P187 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P188 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P189 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P190 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P193 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P194 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P196 | Launcher child | 0 | 8 | 1 |
| 24 | L2136 | P197 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P200 | Other | 0 | 8 | 1 |
| 24 | L2136 | P202 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P203 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P204 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P205 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P206 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P207 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P208 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P212 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P213 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P215 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P216 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P218 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P219 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P220 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P221 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P228 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P230 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P231 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P232 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P234 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P235 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P238 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P239 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P240 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P241 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P243 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P244 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P245 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P247 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P248 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P249 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P251 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P252 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P253 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P255 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P256 | Other | 8 | 0 | 8 |
| 24 | L2136 | P259 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P263 | Other | 8 | 0 | 8 |
| 24 | L2136 | P264 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P266 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P267 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P268 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P269 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P270 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P271 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P272 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P276 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P277 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P278 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P279 | Launcher child | 8 | 0 | 8 |
| 24 | L2136 | P285 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P287 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P288 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P289 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P290 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P291 | Other | 0 | 8 | 1 |
| 24 | L2136 | P297 | Other | 0 | 8 | 1 |
| 24 | L2136 | P302 | Other | 0 | 8 | 1 |
| 24 | L2136 | P303 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P312 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P318 | PID 1 child | 8 | 0 | 8 |
| 24 | L2136 | P327 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P082 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P083 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P084 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P086 | Other | 8 | 0 | 8 |
| 25 | L2107 | P088 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P089 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P090 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P091 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P106 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P109 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P110 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P114 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P119 | Other | 8 | 0 | 8 |
| 25 | L2107 | P121 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P178 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P181 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P182 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P183 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P184 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P185 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P186 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P187 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P188 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P189 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P190 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P191 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P192 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P193 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P194 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P196 | Launcher child | 0 | 8 | 1 |
| 25 | L2107 | P197 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P200 | Other | 0 | 8 | 1 |
| 25 | L2107 | P202 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P203 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P204 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P206 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P207 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P212 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P213 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P215 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P216 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P218 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P219 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P220 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P221 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P228 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P230 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P231 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P234 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P235 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P238 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P239 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P240 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P241 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P243 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P244 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P245 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P248 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P249 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P251 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P252 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P253 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P255 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P259 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P263 | Other | 8 | 0 | 8 |
| 25 | L2107 | P267 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P268 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P269 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P270 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P271 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P272 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P276 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P277 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P278 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P279 | Launcher child | 8 | 0 | 8 |
| 25 | L2107 | P285 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P287 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P289 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P290 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P291 | Other | 0 | 8 | 1 |
| 25 | L2107 | P297 | Other | 0 | 8 | 1 |
| 25 | L2107 | P302 | Other | 0 | 8 | 1 |
| 25 | L2107 | P303 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P312 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P318 | PID 1 child | 8 | 0 | 8 |
| 25 | L2107 | P327 | PID 1 child | 8 | 0 | 8 |
| 26 | L1928 | P090 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P109 | Launcher child | 24 | 0 | 24 |
| 26 | L1928 | P110 | Launcher child | 24 | 0 | 24 |
| 26 | L1928 | P114 | Launcher child | 24 | 0 | 24 |
| 26 | L1928 | P121 | Launcher child | 24 | 0 | 24 |
| 26 | L1928 | P181 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P182 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P185 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P187 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P188 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P189 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P193 | Launcher child | 24 | 0 | 24 |
| 26 | L1928 | P194 | Launcher child | 24 | 0 | 24 |
| 26 | L1928 | P196 | Launcher child | 0 | 24 | 4 |
| 26 | L1928 | P197 | Launcher child | 24 | 0 | 24 |
| 26 | L1928 | P200 | Other | 0 | 24 | 4 |
| 26 | L1928 | P203 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P207 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P213 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P221 | Launcher child | 24 | 0 | 24 |
| 26 | L1928 | P243 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P249 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P251 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P253 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P259 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P263 | Other | 24 | 0 | 24 |
| 26 | L1928 | P288 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P289 | PID 1 child | 24 | 0 | 24 |
| 26 | L1928 | P291 | Other | 0 | 24 | 4 |
| 26 | L1928 | P297 | Other | 0 | 24 | 4 |
| 26 | L1928 | P302 | Other | 0 | 24 | 4 |
| 27 | L2062 | P082 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P084 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P086 | Other | 8 | 0 | 8 |
| 27 | L2062 | P089 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P090 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P091 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P106 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P109 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P110 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P119 | Other | 8 | 0 | 8 |
| 27 | L2062 | P121 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P178 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P182 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P183 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P184 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P185 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P186 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P188 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P189 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P190 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P193 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P194 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P196 | Launcher child | 0 | 8 | 1 |
| 27 | L2062 | P197 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P200 | Other | 0 | 8 | 1 |
| 27 | L2062 | P202 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P203 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P204 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P206 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P207 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P212 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P213 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P215 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P216 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P218 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P220 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P221 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P228 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P230 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P231 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P235 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P238 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P240 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P243 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P244 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P245 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P248 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P249 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P251 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P252 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P253 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P255 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P259 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P267 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P268 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P270 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P271 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P272 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P277 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P278 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P279 | Launcher child | 8 | 0 | 8 |
| 27 | L2062 | P285 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P287 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P290 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P291 | Other | 0 | 8 | 1 |
| 27 | L2062 | P297 | Other | 0 | 8 | 1 |
| 27 | L2062 | P302 | Other | 0 | 8 | 1 |
| 27 | L2062 | P303 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P312 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P318 | PID 1 child | 8 | 0 | 8 |
| 27 | L2062 | P327 | PID 1 child | 8 | 0 | 8 |
| 28 | L1477 | P090 | PID 1 child | 28 | 0 | 28 |
| 28 | L1477 | P109 | Launcher child | 28 | 0 | 28 |
| 28 | L1477 | P110 | Launcher child | 28 | 0 | 28 |
| 28 | L1477 | P114 | Launcher child | 28 | 0 | 28 |
| 28 | L1477 | P121 | Launcher child | 28 | 0 | 28 |
| 28 | L1477 | P185 | PID 1 child | 28 | 0 | 28 |
| 28 | L1477 | P193 | Launcher child | 28 | 0 | 28 |
| 28 | L1477 | P194 | Launcher child | 28 | 0 | 28 |
| 28 | L1477 | P197 | Launcher child | 28 | 0 | 28 |
| 28 | L1477 | P200 | Other | 28 | 0 | 28 |
| 28 | L1477 | P203 | PID 1 child | 28 | 0 | 28 |
| 28 | L1477 | P243 | PID 1 child | 28 | 0 | 28 |
| 28 | L1477 | P249 | PID 1 child | 28 | 0 | 28 |
| 28 | L1477 | P251 | PID 1 child | 28 | 0 | 28 |
| 28 | L1477 | P253 | PID 1 child | 28 | 0 | 28 |
| 28 | L1477 | P259 | PID 1 child | 28 | 0 | 28 |
| 28 | L1477 | P288 | PID 1 child | 28 | 0 | 28 |
| 29 | L1711 | P001 | Other | 4 | 0 | 4 |
| 29 | L1711 | P081 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P082 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P083 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P084 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P086 | Other | 4 | 0 | 4 |
| 29 | L1711 | P088 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P089 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P090 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P091 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P106 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P109 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P110 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P112 | Other | 4 | 0 | 4 |
| 29 | L1711 | P114 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P119 | Other | 4 | 0 | 4 |
| 29 | L1711 | P121 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P178 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P179 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P180 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P181 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P182 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P183 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P184 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P185 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P186 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P187 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P188 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P189 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P190 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P191 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P192 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P193 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P194 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P196 | Launcher child | 0 | 4 | 0 |
| 29 | L1711 | P197 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P200 | Other | 0 | 4 | 0 |
| 29 | L1711 | P202 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P203 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P204 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P205 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P206 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P207 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P208 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P210 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P211 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P212 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P213 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P214 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P215 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P216 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P218 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P219 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P220 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P221 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P228 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P230 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P231 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P232 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P234 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P235 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P238 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P239 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P240 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P241 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P243 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P244 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P245 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P247 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P248 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P249 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P251 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P252 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P253 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P254 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P255 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P256 | Other | 4 | 0 | 4 |
| 29 | L1711 | P259 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P260 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P262 | Other | 4 | 0 | 4 |
| 29 | L1711 | P263 | Other | 4 | 0 | 4 |
| 29 | L1711 | P264 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P266 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P267 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P268 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P269 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P270 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P271 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P272 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P276 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P277 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P278 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P279 | Launcher child | 4 | 0 | 4 |
| 29 | L1711 | P285 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P287 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P288 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P289 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P290 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P291 | Other | 0 | 4 | 0 |
| 29 | L1711 | P297 | Other | 0 | 4 | 0 |
| 29 | L1711 | P302 | Other | 0 | 4 | 0 |
| 29 | L1711 | P303 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P312 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P318 | PID 1 child | 4 | 0 | 4 |
| 29 | L1711 | P327 | PID 1 child | 4 | 0 | 4 |
| 30 | L2223 | P090 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P109 | Launcher child | 16 | 0 | 16 |
| 30 | L2223 | P110 | Launcher child | 16 | 0 | 16 |
| 30 | L2223 | P114 | Launcher child | 16 | 0 | 16 |
| 30 | L2223 | P121 | Launcher child | 16 | 0 | 16 |
| 30 | L2223 | P179 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P180 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P182 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P185 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P186 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P187 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P188 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P189 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P196 | Launcher child | 0 | 16 | 3 |
| 30 | L2223 | P197 | Launcher child | 16 | 0 | 16 |
| 30 | L2223 | P200 | Other | 0 | 16 | 3 |
| 30 | L2223 | P203 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P205 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P221 | Launcher child | 16 | 0 | 16 |
| 30 | L2223 | P241 | Launcher child | 16 | 0 | 16 |
| 30 | L2223 | P243 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P248 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P251 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P253 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P259 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P276 | PID 1 child | 16 | 0 | 16 |
| 30 | L2223 | P291 | Other | 0 | 16 | 3 |
| 30 | L2223 | P297 | Other | 0 | 16 | 3 |
| 30 | L2223 | P302 | Other | 0 | 16 | 3 |
| 30 | L2223 | P312 | PID 1 child | 16 | 0 | 16 |

</details>

## RELRO relocation targets in the top 20 local ELFs

The row cells show **records / known write bytes / destination pages**. For ARM relative relocations, the file word supplies the implicit addend. ELF executable-section flags distinguish own code from own data, including Thumb pointers. The unresolved relative class includes targets outside the available allocated section boundaries. External lookup counts undefined symbol references. Candidates export a compatible dynamic symbol and appear with the consumer in at least one captured process. Symbol version filtering narrows the candidate set. The snapshot cannot identify actual binding targets or loaded executables outside the retained ELF set. The last column counts imported symbol names without a retained co-mapped provider, per library. The total candidate count is a union.

Widths are counted for known ARM word writes. There are 0 records with unsupported widths or encodings, listed in the local analysis. Page counts measure distinct relocation destinations within a library and class. The page union avoids double-counting classes that intersect the same page. These ELF counts describe possible writes, while smaps measures observed residency.

| Library | Code relative | Data relative | Other relative | External lookup | Other relocation | Page union | Candidate target libraries | Names without candidates |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1253 | 6,080 / 24,320 / 34 | 10,765 / 43,060 / 41 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 43 | 0 | 0 |
| L1252 | 1,269 / 5,076 / 15 | 8,014 / 32,056 / 22 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 22 | 0 | 0 |
| L185 | 15,031 / 60,124 / 28 | 21,285 / 85,140 / 67 | 0 / 0 / 0 | 145 / 580 / 12 | 0 / 0 / 0 | 76 | 1 | 0 |
| L2951 | 328,847 / 1,315,388 / 500 | 92,956 / 371,824 / 233 | 1 / 4 / 1 | 11,467 / 45,868 / 262 | 506 / 2,024 / 11 | 577 | 111 | 9 |
| L2118 | 254 / 1,016 / 5 | 657 / 2,628 / 5 | 0 / 0 / 0 | 0 / 0 / 0 | 2,727 / 10,908 / 5 | 5 | 0 | 0 |
| L1633 | 1,633 / 6,532 / 9 | 4,098 / 16,392 / 10 | 0 / 0 / 0 | 304 / 1,216 / 5 | 0 / 0 / 0 | 10 | 1 | 0 |
| L2504 | 15 / 60 / 1 | 3,276 / 13,104 / 5 | 0 / 0 / 0 | 0 / 0 / 0 | 213 / 852 / 3 | 5 | 0 | 0 |
| L1629 | 4,006 / 16,024 / 9 | 2,123 / 8,492 / 9 | 0 / 0 / 0 | 1,141 / 4,564 / 9 | 0 / 0 / 0 | 9 | 2 | 0 |
| L1530 | 129 / 516 / 3 | 1,433 / 5,732 / 3 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 3 | 0 | 0 |
| L973 | 7 / 28 / 2 | 7,652 / 30,608 / 16 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 16 | 0 | 0 |
| L1408 | 5,712 / 22,848 / 19 | 4,321 / 17,284 / 19 | 0 / 0 / 0 | 1,657 / 6,628 / 18 | 2,839 / 11,356 / 18 | 19 | 6 | 0 |
| L983 | 117 / 468 / 3 | 328 / 1,312 / 3 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 3 | 0 | 0 |
| L1054 | 2 / 8 / 1 | 1,348 / 5,392 / 2 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 2 | 0 | 0 |
| L2113 | 865 / 3,460 / 4 | 1,257 / 5,028 / 5 | 0 / 0 / 0 | 27 / 108 / 2 | 0 / 0 / 0 | 5 | 1 | 0 |
| L1489 | 101 / 404 / 2 | 1,076 / 4,304 / 3 | 0 / 0 / 0 | 67 / 268 / 2 | 319 / 1,276 / 2 | 3 | 1 | 0 |
| L2420 | 2 / 8 / 1 | 3,263 / 13,052 / 12 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 12 | 0 | 0 |
| L01 | 16 / 64 / 1 | 4 / 16 / 2 | 0 / 0 / 0 | 0 / 0 / 0 | 3 / 12 / 1 | 2 | 0 | 0 |
| L02 | 373 / 1,492 / 2 | 608 / 2,432 / 2 | 0 / 0 / 0 | 22 / 88 / 1 | 73 / 292 / 2 | 2 | 1 | 0 |
| L2112 | 861 / 3,444 / 3 | 1,158 / 4,632 / 5 | 0 / 0 / 0 | 26 / 104 / 2 | 0 / 0 / 0 | 5 | 1 | 0 |
| L1271 | 337 / 1,348 / 2 | 28 / 112 / 2 | 0 / 0 / 0 | 223 / 892 / 2 | 777 / 3,108 / 2 | 2 | 4 | 3 |
| Total | 365,657 / 1,462,628 / 644 | 165,650 / 662,600 / 466 | 1 / 4 / 1 | 15,079 / 60,316 / 315 | 7,457 / 29,828 / 44 | 821 | 116 | 12 |

## Savings hypotheses

**S.** For a library absent from the launcher, subtract the largest child mapping's private dirty count from the sum across its children. This bounds the potential sharing of identical relocated pages if those mappings survive fork. It assumes that every smaller private dirty set can be covered by the largest one. Confirm loader ordering, symbol equivalence and the absence of intervening execution that drops the inherited mappings. PID 1 children below could share through this mechanism only with a common preloading parent that preserves mappings through startup.

| PID 1 child | RELRO private (KiB) | Example mapped library from the top 30 |
| --- | --- | --- |
| P243 | 2372 | L1253 |
| P251 | 2036 | L1253 |
| P182 | 1988 | L1253 |
| P253 | 1932 | L1253 |
| P203 | 1900 | L1253 |
| P185 | 1812 | L1253 |
| P090 | 1800 | L1253 |
| P259 | 1700 | L1253 |
| P188 | 1576 | L1253 |
| P189 | 1384 | L1253 |

**T.** The relative-vtable class includes only own-code relative writes within sized `_ZTV*` symbols. The pointer-table class includes own-code, own-data or external lookup writes within other sized object symbols, excluding `_ZTI*`. These bytes estimate relocation slots that could change. The page bound counts pages whose recorded writes all fall in the combined candidate set. The resident bound per process caps the candidate pages at its measured private dirty total. Stripping can hide candidates. Confirm ABI compatibility and remeasure after a rebuild.

| Library | Relative-vtable write bytes | Pointer-table write bytes | Pages wholly covered by candidate writes |
| --- | --- | --- | --- |
| L1253 | 0 | 0 | 0 |
| L1252 | 0 | 1156 | 0 |
| L185 | 160 | 60 | 0 |
| L2951 | 0 | 0 | 0 |
| L2118 | 28 | 364 | 0 |
| L1633 | 3784 | 252 | 0 |
| L2504 | 0 | 32 | 0 |
| L1629 | 15564 | 0 | 0 |
| L1530 | 0 | 0 | 0 |
| L973 | 0 | 0 | 0 |
| L1408 | 0 | 1456 | 0 |
| L983 | 0 | 0 | 0 |
| L1054 | 0 | 0 | 0 |
| L2113 | 0 | 0 | 0 |
| L1489 | 360 | 0 | 0 |
| L2420 | 0 | 0 | 0 |
| L01 | 0 | 40 | 0 |
| L02 | 0 | 948 | 0 |
| L2112 | 0 | 0 | 0 |
| L1271 | 336 | 0 | 0 |
| Total | 20232 | 4308 | 0 |

**F.** 96,344 KiB is the maximum observed RELRO private dirty that any fixed-placement approach could affect in this join. This bound takes no position on eligibility, actual relocation skipping or security policy. The platform's load-address randomization policy is for its security owner to decide.

### Top 10 measured-scope opportunities

These are separate upper-bound hypotheses. S and T can overlap and should be measured independently.

| Rank | Library | Option | Estimated upper bound (KiB) | Verification needed |
| --- | --- | --- | --- | --- |
| 1 | L1253 | S | 2580 | Confirm children retain the parent's mapping across startup and share identical relocated pages. |
| 2 | L185 | S | 1216 | Confirm children retain the parent's mapping across startup and share identical relocated pages. |
| 3 | L1252 | S | 1056 | Confirm children retain the parent's mapping across startup and share identical relocated pages. |
| 4 | L1633 | S | 484 | Confirm children retain the parent's mapping across startup and share identical relocated pages. |
| 5 | L1408 | S | 456 | Confirm children retain the parent's mapping across startup and share identical relocated pages. |
| 6 | L1629 | S | 396 | Confirm children retain the parent's mapping across startup and share identical relocated pages. |
| 7 | L973 | S | 384 | Confirm children retain the parent's mapping across startup and share identical relocated pages. |
| 8 | L2113 | S | 260 | Confirm children retain the parent's mapping across startup and share identical relocated pages. |
| 9 | L2112 | S | 240 | Confirm children retain the parent's mapping across startup and share identical relocated pages. |
| 10 | L2420 | S | 240 | Confirm children retain the parent's mapping across startup and share identical relocated pages. |

[TV memory coverage](../task3/relro_scan_tv_full.md) · [RELRO layout inputs](../task3/relro_reduction_inputs.md)
