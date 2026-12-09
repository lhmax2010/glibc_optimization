# Sampling detector and compiler runtime memory

The saved TV snapshot attempted 331 processes. The 330 readable smaps files include 113 with mappings and 217 empty files. Core ELF checksums matched the saved snapshot. All 113 processes with mappings map compiler runtime L03. The measurements below are in KiB unless the column lists 4 KiB pages. [Snapshot scope](../task4/relro_sharing_analysis.md#observed-process-groups)

## Compiler runtime mapping and dependency evidence

The archived ELF layout has one writable load page and no RELRO for L03. The table therefore gives RW values, with RELRO RSS, Private_Dirty, Pss and Swap all zero for every mapping. The join uses the existing ELF addresses and permissions, identifies the offset-zero mapping of each object, and sums complete matching smaps VMAs. It reproduced all 14,976 archived per-process RELRO joins across the full library set. [Scanner accounting](../../../tools/relro_scan/scan.py#L331-L452)

We paired each process’s mapped file set with the saved ELF SONAME and DT_NEEDED records. In 106 processes, at least one other mapped object explicitly needs L03. That edge would still call for the runtime if the object stays loaded. In the other seven, each has one executable file mapping without saved dynamic tags. Those seven are candidates for the detector’s startup open, with executable dependencies and other dynamic loader users unresolved. A positive DT_NEEDED edge is static dependency evidence. The snapshot does not record loader namespaces or the original order of loading.

| Runtime mapping group | Processes | RW RSS | RW Private_Dirty | RW Pss | RW Swap |
| --- | ---: | ---: | ---: | ---: | ---: |
| Observed incoming DT_NEEDED | 106 | 324 | 96 | 324 | 100 |
| No observed edge, incomplete graph | 7 | 8 | 8 | 8 | 20 |
| All mapped | 113 | 332 | 104 | 332 | 120 |

The seven unresolved processes contribute **at most 8 KiB RW Private_Dirty and Pss and 20 KiB RW Swap** to the proposed removal. That bound assumes all seven would drop the library. No process is established as startup-open-only by these inputs. The scope is the requested data segments. Changes in sharing and file-backed code residency cannot be inferred from these data counters.

## Detector-only residency and combined bound

The source review describes a roughly 132 KiB guarded reservation per process plus small metadata and signal handling state. If every process with mappings reserves it, that is 14,916 KiB of virtual address space. The snapshot has no detector-tagged VMA. An exact whole-VMA search for contiguous 132 KiB unnamed private spans, with an inaccessible VMA at both ends and only inaccessible or RW VMAs inside, yielded three shapes in two processes. Two had zero RSS and Private_Dirty. The third had 100 KiB in both counters and does not establish ownership. Merged or changed protections can obscure reservation boundaries. None of these shapes is assigned to the detector. Capping each process’s envelope at one 132 KiB range gives a pool-only upper bound of 12,968 KiB RSS and 12,364 KiB Private_Dirty.

The per-process envelope below is the RSS and Private_Dirty of anonymous private VMAs (including heap and stack, excluding separately attributed ELF continuations), plus the writable mappings attributed to the two core runtime ELFs. It bounds detector storage under the reviewed anonymous and core-data allocation model. The sum is **0–128,444 KiB RSS** (0–32,111 pages), with **0–106,088 KiB Private_Dirty** (0–26,522 pages). Adding the L03 candidate data gives a deliberately loose **0–128,452 KiB RSS envelope**, with up to **106,096 KiB Private_Dirty**. The envelope includes ordinary anonymous memory and can double-count shared physical pages across processes. Actual savings are unresolved. A controlled detector on/off repeat with mapping labels or allocator attribution can narrow the bound.

## Per-process snapshot

Each row below maps L03. The dependency column gives the count of observed mapped ELFs with an incoming DT_NEEDED edge and up to three examples. A dash means the root graph is incomplete and no such edge was found. Pool-shape values are whole-VMA RSS / Private_Dirty pages, with multiple spans separated by commas. Envelope pages remain upper bounds.

| Process | L03 RW RSS | L03 RW Private_Dirty | L03 RW Pss | L03 RW Swap | Requiring ELFs, count and examples | 132 KiB shapes, RSS / dirty pages | Detector RSS / dirty ceiling pages |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| P001 | 4 | 4 | 4 | 0 | 19 (L1029, L1056, L1159) | — | 800 / 771 |
| P081 | 4 | 0 | 4 | 0 | 19 (L1056, L1159, L1160) | — | 10 / 4 |
| P082 | 0 | 0 | 0 | 4 | 57 (L1018, L1019, L1029) | — | 844 / 677 |
| P083 | 0 | 0 | 0 | 4 | 26 (L1056, L1159, L1160) | — | 82 / 71 |
| P084 | 0 | 0 | 0 | 4 | 61 (L1018, L1019, L1029) | — | 576 / 451 |
| P085 | 0 | 0 | 0 | 4 | — | — | 1 / 0 |
| P086 | 4 | 0 | 4 | 0 | 55 (L1018, L1019, L1029) | — | 37 / 31 |
| P088 | 4 | 0 | 4 | 0 | 70 (L1018, L1019, L1029) | — | 129 / 117 |
| P089 | 0 | 0 | 0 | 4 | 74 (L1018, L1019, L1029) | — | 15 / 2 |
| P090 | 4 | 0 | 4 | 0 | 204 (L05, L06, L10) | — | 910 / 751 |
| P091 | 0 | 0 | 0 | 4 | 58 (L1018, L1019, L1029) | — | 44 / 32 |
| P106 | 4 | 4 | 4 | 0 | 115 (L1018, L1019, L1029) | — | 208 / 208 |
| P109 | 4 | 0 | 4 | 0 | 286 (L05, L06, L1000) | — | 401 / 236 |
| P110 | 4 | 4 | 4 | 0 | 352 (L05, L06, L1000) | — | 2,256 / 2,164 |
| P112 | 4 | 4 | 4 | 0 | 47 (L1019, L1029, L1056) | — | 59 / 59 |
| P113 | 0 | 0 | 0 | 4 | — | — | 26 / 24 |
| P114 | 4 | 0 | 4 | 0 | 207 (L05, L06, L1018) | — | 276 / 171 |
| P115 | 4 | 4 | 4 | 0 | — | — | 30 / 30 |
| P118 | 0 | 0 | 0 | 4 | — | — | 1 / 0 |
| P119 | 0 | 0 | 0 | 4 | 67 (L1018, L1019, L1029) | — | 123 / 82 |
| P121 | 4 | 4 | 4 | 0 | 408 (L05, L06, L1002) | 0 / 0 | 3,757 / 3,703 |
| P169 | 0 | 0 | 0 | 4 | — | — | 3 / 2 |
| P178 | 4 | 0 | 4 | 0 | 59 (L1018, L1019, L1029) | — | 55 / 37 |
| P179 | 4 | 0 | 4 | 0 | 66 (L1018, L1019, L1029) | — | 49 / 30 |
| P180 | 4 | 0 | 4 | 0 | 63 (L1018, L1019, L1029) | — | 64 / 32 |
| P181 | 4 | 0 | 4 | 0 | 100 (L1007, L1018, L1019) | — | 60 / 46 |
| P182 | 4 | 4 | 4 | 0 | 242 (L05, L06, L1002) | — | 559 / 486 |
| P183 | 4 | 4 | 4 | 0 | 163 (L1018, L1019, L1029) | — | 362 / 268 |
| P184 | 4 | 0 | 4 | 0 | 128 (L1007, L1018, L1019) | — | 116 / 69 |
| P185 | 4 | 0 | 4 | 0 | 231 (L1007, L1018, L1019) | — | 266 / 149 |
| P186 | 4 | 4 | 4 | 0 | 114 (L1018, L1019, L1029) | — | 259 / 233 |
| P187 | 4 | 4 | 4 | 0 | 147 (L1007, L1018, L1019) | — | 470 / 406 |
| P188 | 4 | 0 | 4 | 0 | 204 (L1007, L1018, L1019) | — | 278 / 179 |
| P189 | 4 | 0 | 4 | 0 | 175 (L1000, L1002, L1018) | — | 272 / 200 |
| P190 | 0 | 0 | 0 | 4 | 59 (L1018, L1019, L1029) | — | 71 / 64 |
| P191 | 4 | 0 | 4 | 0 | 54 (L1019, L1029, L1056) | — | 121 / 96 |
| P192 | 4 | 0 | 4 | 0 | 17 (L1056, L1159, L1160) | — | 12 / 5 |
| P193 | 0 | 0 | 0 | 4 | 142 (L1018, L1019, L1029) | — | 32 / 23 |
| P194 | 4 | 0 | 4 | 0 | 233 (L05, L06, L1007) | — | 209 / 96 |
| P196 | 0 | 0 | 0 | 4 | 183 (L1000, L1001, L1002) | — | 312 / 17 |
| P197 | 4 | 0 | 4 | 0 | 180 (L1018, L1019, L1029) | — | 364 / 334 |
| P200 | 4 | 4 | 4 | 0 | 423 (L05, L06, L1000) | 0 / 0, 25 / 25 | 5,278 / 4,847 |
| P202 | 4 | 0 | 4 | 0 | 80 (L1018, L1019, L1029) | — | 107 / 82 |
| P203 | 4 | 4 | 4 | 0 | 257 (L07, L1000, L1002) | — | 107 / 70 |
| P204 | 4 | 0 | 4 | 0 | 128 (L1018, L1019, L1029) | — | 276 / 217 |
| P205 | 4 | 0 | 4 | 0 | 63 (L1019, L1029, L1056) | — | 70 / 42 |
| P206 | 4 | 0 | 4 | 0 | 128 (L101, L1018, L1019) | — | 177 / 126 |
| P207 | 4 | 0 | 4 | 0 | 171 (L1007, L1018, L1019) | — | 161 / 126 |
| P208 | 4 | 0 | 4 | 0 | 45 (L1019, L1029, L1056) | — | 65 / 51 |
| P210 | 0 | 0 | 0 | 4 | 18 (L1029, L1056, L1159) | — | 88 / 85 |
| P211 | 0 | 0 | 0 | 4 | 42 (L1002, L1019, L1056) | — | 2 / 1 |
| P212 | 4 | 0 | 4 | 0 | 64 (L1018, L1019, L1029) | — | 27 / 15 |
| P213 | 4 | 0 | 4 | 0 | 157 (L1018, L1019, L1029) | — | 112 / 60 |
| P214 | 0 | 0 | 0 | 4 | 19 (L1029, L1056, L1159) | — | 74 / 54 |
| P215 | 4 | 0 | 4 | 0 | 84 (L1018, L1019, L1029) | — | 92 / 66 |
| P216 | 4 | 0 | 4 | 0 | 133 (L1007, L1018, L1019) | — | 122 / 86 |
| P218 | 4 | 4 | 4 | 0 | 115 (L1018, L1019, L1029) | — | 93 / 93 |
| P219 | 4 | 0 | 4 | 0 | 92 (L08, L1019, L1026) | — | 199 / 120 |
| P220 | 0 | 0 | 0 | 4 | 112 (L1018, L1019, L1029) | — | 39 / 22 |
| P221 | 4 | 4 | 4 | 0 | 254 (L1007, L1010, L1016) | — | 603 / 531 |
| P228 | 4 | 0 | 4 | 0 | 122 (L1018, L1019, L1029) | — | 218 / 180 |
| P230 | 4 | 0 | 4 | 0 | 119 (L1018, L1019, L1029) | — | 73 / 45 |
| P231 | 4 | 0 | 4 | 0 | 109 (L1018, L1019, L1029) | — | 56 / 46 |
| P232 | 0 | 0 | 0 | 4 | 16 (L1029, L1056, L1159) | — | 1 / 1 |
| P234 | 4 | 4 | 4 | 0 | 75 (L1018, L1019, L1029) | — | 136 / 136 |
| P235 | 0 | 0 | 0 | 4 | 85 (L1018, L1019, L1029) | — | 2 / 1 |
| P238 | 4 | 0 | 4 | 0 | 81 (L1002, L1018, L1019) | — | 117 / 99 |
| P239 | 4 | 0 | 4 | 0 | 60 (L1019, L1029, L1056) | — | 65 / 52 |
| P240 | 4 | 4 | 4 | 0 | 115 (L1018, L1019, L1029) | — | 93 / 93 |
| P241 | 4 | 0 | 4 | 0 | 114 (L1018, L1019, L1029) | — | 89 / 62 |
| P243 | 4 | 0 | 4 | 0 | 334 (L1000, L1001, L1002) | — | 517 / 396 |
| P244 | 4 | 0 | 4 | 0 | 133 (L1000, L1002, L1018) | — | 109 / 67 |
| P245 | 0 | 0 | 0 | 4 | 59 (L1018, L1019, L1029) | — | 20 / 13 |
| P247 | 4 | 0 | 4 | 0 | 62 (L1019, L1029, L1056) | — | 74 / 48 |
| P248 | 4 | 0 | 4 | 0 | 152 (L1018, L1019, L1029) | — | 171 / 131 |
| P249 | 4 | 0 | 4 | 0 | 150 (L1002, L1018, L1019) | — | 119 / 72 |
| P251 | 4 | 0 | 4 | 0 | 282 (L1007, L1010, L1016) | — | 253 / 116 |
| P252 | 4 | 0 | 4 | 0 | 132 (L1007, L1018, L1019) | — | 160 / 98 |
| P253 | 4 | 0 | 4 | 0 | 223 (L1007, L1018, L1019) | — | 160 / 80 |
| P254 | 0 | 0 | 0 | 4 | 3 (L1878, L2118, L2299) | — | 1 / 0 |
| P255 | 4 | 0 | 4 | 0 | 107 (L1018, L1019, L1029) | — | 53 / 36 |
| P256 | 0 | 0 | 0 | 4 | 50 (L1018, L1019, L1029) | — | 32 / 20 |
| P259 | 4 | 0 | 4 | 0 | 216 (L1018, L1019, L1029) | — | 61 / 32 |
| P260 | 0 | 0 | 0 | 4 | 2 (L1348, L2118) | — | 1 / 0 |
| P261 | 0 | 0 | 0 | 4 | — | — | 1 / 1 |
| P262 | 0 | 0 | 0 | 4 | 2 (L1348, L2118) | — | 2 / 1 |
| P263 | 0 | 0 | 0 | 4 | 100 (L1018, L1019, L1029) | — | 238 / 190 |
| P264 | 0 | 0 | 0 | 4 | 50 (L1018, L1019, L1029) | — | 2 / 1 |
| P266 | 4 | 0 | 4 | 0 | 71 (L1018, L1019, L1029) | — | 66 / 42 |
| P267 | 4 | 0 | 4 | 0 | 79 (L1018, L1019, L1029) | — | 51 / 31 |
| P268 | 4 | 0 | 4 | 0 | 185 (L1007, L1018, L1019) | — | 155 / 102 |
| P269 | 4 | 0 | 4 | 0 | 93 (L1018, L1019, L1029) | — | 178 / 164 |
| P270 | 4 | 4 | 4 | 0 | 108 (L1018, L1019, L1029) | — | 93 / 81 |
| P271 | 4 | 0 | 4 | 0 | 108 (L1018, L1019, L1029) | — | 98 / 66 |
| P272 | 0 | 0 | 0 | 4 | 87 (L09, L1018, L1019) | — | 27 / 17 |
| P274 | 0 | 0 | 0 | 4 | 4 (L1251, L1252, L1904) | — | 2 / 1 |
| P276 | 4 | 0 | 4 | 0 | 98 (L1007, L1018, L1019) | — | 68 / 45 |
| P277 | 4 | 0 | 4 | 0 | 173 (L1018, L1019, L1029) | — | 138 / 93 |
| P278 | 4 | 0 | 4 | 0 | 97 (L1001, L1018, L1019) | — | 36 / 25 |
| P279 | 4 | 0 | 4 | 0 | 112 (L1018, L1019, L1029) | — | 105 / 87 |
| P280 | 4 | 4 | 4 | 0 | — | — | 43 / 43 |
| P285 | 4 | 4 | 4 | 0 | 74 (L1018, L1019, L1029) | — | 116 / 116 |
| P287 | 4 | 0 | 4 | 0 | 165 (L1018, L1019, L1029) | — | 136 / 99 |
| P288 | 0 | 0 | 0 | 4 | 117 (L100, L1018, L1019) | — | 22 / 8 |
| P289 | 4 | 0 | 4 | 0 | 111 (L1018, L1019, L1029) | — | 55 / 29 |
| P290 | 4 | 0 | 4 | 0 | 141 (L1001, L1002, L1018) | — | 170 / 125 |
| P291 | 4 | 4 | 4 | 0 | 209 (L05, L06, L1000) | — | 2,210 / 1,620 |
| P297 | 4 | 4 | 4 | 0 | 210 (L05, L06, L1000) | — | 1,115 / 738 |
| P302 | 4 | 4 | 4 | 0 | 185 (L1000, L1001, L1002) | — | 1,769 / 1,500 |
| P303 | 4 | 4 | 4 | 0 | 115 (L1018, L1019, L1029) | — | 93 / 93 |
| P312 | 4 | 4 | 4 | 0 | 139 (L1000, L1002, L1007) | — | 144 / 144 |
| P318 | 4 | 4 | 4 | 0 | 115 (L1018, L1019, L1029) | — | 93 / 93 |
| P327 | 4 | 4 | 4 | 0 | 115 (L1018, L1019, L1029) | — | 93 / 93 |

Empty smaps provided no mapping evidence for these process aliases.

P002, P003, P004, P005, P006, P007, P008, P009, P010, P011, P012, P013, P014, P015, P016, P017, P018, P019, P020, P021, P022, P023, P024, P025,
P026, P027, P028, P029, P030, P031, P032, P033, P034, P035, P036, P037, P038, P039, P040, P041, P042, P043, P044, P045, P046, P047, P048, P049,
P050, P051, P052, P053, P054, P055, P056, P057, P058, P059, P060, P061, P062, P063, P064, P065, P066, P067, P068, P069, P070, P071, P072, P073,
P074, P075, P076, P077, P078, P079, P080, P087, P092, P093, P094, P095, P096, P097, P098, P099, P100, P101, P102, P103, P104, P105, P107, P108,
P111, P116, P117, P120, P122, P123, P124, P125, P126, P127, P128, P129, P130, P131, P132, P133, P134, P135, P136, P137, P138, P139, P140, P141,
P142, P143, P144, P145, P146, P147, P148, P149, P150, P151, P152, P153, P154, P155, P156, P157, P158, P159, P160, P161, P162, P163, P164, P165,
P166, P167, P168, P170, P171, P172, P173, P174, P175, P176, P177, P195, P198, P199, P201, P209, P217, P222, P223, P224, P225, P226, P227, P229,
P233, P236, P237, P242, P246, P250, P257, P258, P265, P273, P275, P281, P282, P283, P284, P286, P292, P293, P294, P295, P296, P298, P299, P300,
P301, P304, P305, P306, P307, P308, P309, P310, P311, P313, P314, P315, P316, P317, P319, P320, P321, P322, P323, P324, P325, P326, P328, P329,
P330.

The attempted read for P331 did not return smaps or status.
