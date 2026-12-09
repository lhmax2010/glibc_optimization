# Native preload sharing on armv7l

The Task 4 snapshot shows inherited dirty pages in the managed family. It cannot identify a confirmed common-loader or hardware-loader application cohort. On the 14 unresolved direct children, the conditional upper bound is **9,336 KiB** if all used the common loader or **11,016 KiB** if all used the hardware loader. Assigning some to each type requires keeping two sets of shared pages. Neither figure is a measured reduction.

## Managed family

The archived status records identify launcher P086, its child P196 and the four direct children below. Three children map managed application executables. P302 maps the same executable as P196 and has no observed children. It may be a waiting loader. Counters cover the intersection of parent and child image mappings with an ELF join.

| Child | Common mapped images | RELRO Private_Dirty (KiB) | RELRO Shared_Dirty (KiB) |
| --- | --- | --- | --- |
| P200 | 215 | 0 | 1444 |
| P291 | 215 | 0 | 1444 |
| P297 | 215 | 0 | 1444 |
| P302 | 215 | 0 | 1444 |

The pooled dirty-sharing fraction is 5,776 / 5,776 = 100%. These are four observations of shared mappings. Summing them does not measure physical memory. This supports fork inheritance on this kernel. The estimate below transfers that RELRO ratio to writable pages as an optimistic assumption. Later writes can break sharing.

## Direct children and preload closure

The supplied loader configuration names the five common roots L923, L922, L1043, L192, L189. The hardware configuration adds L1315, L1024, L1099, L1091. The mask below follows this order. Each bit indicates a mapping observed in that process. Recursive DT_NEEDED traversal of the archived ELFs yielded 141 and 191 distinct images respectively, including L189 in each set. L189 is in the image inventory but absent from the mapped ELF archive and all snapshot paths. Its dependency edges are unknown. Both closures and all savings are scoped to the recovered graph.

The supplied source review places preloads after exec in native candidates and before fork in the managed loader. Status and executable mappings identify loader roles. None of the 14 remaining direct children maps even the four recoverable common roots together. P194 maps all four but its executable identifies a launcher loader. The snapshot contains neither a loader-type record for the applications nor load timestamps. The two residual columns measure other matched library pages, which can include executable dependencies as well as later loads. All four memory columns measure RELRO + RW Private_Dirty in KiB.

| Process | Observed role | Root mask | Common closure | Hardware closure | Outside common | Outside hardware |
| --- | --- | --- | --- | --- | --- | --- |
| P109 | Unresolved application | 011100100 | 1080 | 1232 | 1404 | 1252 |
| P110 | Web loader | 011100010 | 1752 | 2196 | 6264 | 5820 |
| P114 | Unresolved application | 011100100 | 1068 | 1208 | 872 | 732 |
| P121 | Unresolved application | 001000011 | 1640 | 2276 | 5036 | 4400 |
| P193 | Application-defined loader | 011100000 | 992 | 1000 | 136 | 128 |
| P194 | Launcher loader | 111100110 | 1020 | 1272 | 1096 | 844 |
| P196 | Managed hydra | 010001000 | 16 | 16 | 0 | 0 |
| P197 | Unresolved application | 000000000 | 1028 | 1072 | 620 | 576 |
| P221 | Unresolved application | 000000001 | 968 | 1272 | 1780 | 1476 |
| P230 | Unresolved application | 000000000 | 612 | 748 | 452 | 316 |
| P231 | Unresolved application | 000000000 | 584 | 712 | 408 | 280 |
| P241 | Unresolved application | 000000000 | 596 | 724 | 496 | 368 |
| P244 | Unresolved application | 000000000 | 632 | 764 | 528 | 396 |
| P266 | Unresolved application | 000000000 | 404 | 416 | 76 | 64 |
| P268 | Unresolved application | 000000000 | 608 | 824 | 940 | 724 |
| P271 | Unresolved application | 000000000 | 556 | 596 | 292 | 252 |
| P277 | Unresolved application | 000000000 | 580 | 708 | 736 | 608 |
| P279 | Unresolved application | 000000000 | 632 | 760 | 436 | 308 |

## Saving model

For each type and image, subtract the largest per-process dirty footprint from the sum over assigned processes. Keep one instance of each image per type. For an unobserved mixed assignment, the all-hardware scenario bounds the combined saving within this recovered graph because the hardware closure contains the common closure. Additional hydra parent resources, changed load order, libraries outside the closure, allocations on the heap, stacks, shared pages already counted, and future COW writes generate no credit. Confirm native loader identity and take a matched Pss measurement before budgeting a saving.

| Assignment | RELRO only (KiB) | Assuming RELRO sharing transfers to RW (KiB) | After parent RSS, RELRO / combined (KiB) |
| --- | ---: | ---: | --- |
| Confirmed native applications in Task 4 | 0 | 0 | 0 / 0 (no new parent) |
| All 14 common | 8,204 | 9,336 | -13,372 / -12,240 |
| All 14 hw | 9,744 | 11,016 | -11,832 / -10,560 |

The parent charge uses the full 21,576 KiB observed RSS of P196 as a proxy for one additional parent. RSS includes shared pages. The native parent's incremental physical cost is unknown. Negative values are scenario costs. An existing parent would change the charge. [Scenario calculation](../task9/evidence/model.py) · [Device identity check](../task9/product_checks.md)

A zero in the confirmed row means no qualifying pair was identified. The two 14-process scenarios use the same processes and cannot be added. Allowing every measured image as a possible preload dependency gives a looser 17,416 KiB upper bound across the 14 candidates. This covers the missing dependency edges within the matched memory, even if some residual libraries turn out to be preload dependencies.

## Recovered dependency membership

Common closure (141 images): L01, L02, L03, L189, L192, L696, L700, L908, L910, L914, L915, L922, L923, L956, L961, L983, L1018, L1019, L1029, L1037, L1039, L1040, L1043, L1047, L1054, L1156, L1160, L1253, L1263, L1269, L1270, L1271, L1272, L1276, L1279, L1281, L1282, L1330, L1332, L1347, L1348, L1365, L1380, L1381, L1383, L1384, L1385, L1386, L1387, L1388, L1389, L1390, L1392, L1394, L1396, L1397, L1398, L1401, L1402, L1405, L1406, L1407, L1408, L1412, L1414, L1415, L1418, L1475, L1476, L1477, L1487, L1489, L1498, L1501, L1509, L1515, L1516, L1530, L1533, L1538, L1539, L1605, L1627, L1637, L1651, L1654, L1655, L1706, L1708, L1711, L1745, L1783, L1864, L1878, L1912, L1917, L1928, L1932, L1942, L1944, L1946, L1956, L1966, L1986, L2005, L2019, L2065, L2066, L2068, L2113, L2118, L2136, L2146, L2159, L2168, L2186, L2192, L2194, L2216, L2221, L2299, L2320, L2332, L2334, L2369, L2385, L2434, L2435, L2436, L2437, L2438, L2439, L2480, L2482, L2486, L2488, L2492, L2501, L2502, L2504, L2511.

Additional hardware closure members (50 images): L730, L733, L980, L1024, L1041, L1056, L1091, L1099, L1103, L1107, L1162, L1163, L1277, L1303, L1304, L1315, L1391, L1486, L1528, L1628, L1629, L1633, L1638, L1753, L1763, L1764, L1791, L1792, L1873, L1901, L1929, L1933, L1988, L1989, L2023, L2039, L2041, L2072, L2088, L2096, L2119, L2132, L2183, L2196, L2217, L2419, L2420, L2454, L2456, L2639.

## Child RELRO by parent-mapped image

Each cell gives Private_Dirty / Shared_Dirty in KiB. A dash denotes an absent mapping. Grouped aliases have identical counters in all four children.

| Parent-mapped images | P200 | P291 | P297 | P302 |
| --- | --- | --- | --- | --- |
| L03, L990, L991, L992, L993, L994, L996, L997, L998, L999, L1000, L1001, L1002, L1003, L1004, L1020, L1934 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| L983, L1054, L1165, L1401, L1489 | 0 / 12 | 0 / 12 | 0 / 12 | 0 / 12 |
| L1515, L1530, L2223, L2964 | 0 / 16 | 0 / 16 | 0 / 16 | 0 / 16 |
| L1253 | 0 / 172 | 0 / 172 | 0 / 172 | 0 / 172 |
| L2113, L2118, L2504 | 0 / 20 | 0 / 20 | 0 / 20 | 0 / 20 |
| L1928 | 0 / 24 | 0 / 24 | 0 / 24 | 0 / 24 |
| L1303 | 0 / 28 | 0 / 28 | 0 / 28 | 0 / 28 |
| L1304, L1629 | 0 / 36 | 0 / 36 | 0 / 36 | 0 / 36 |
| L04, L696, L700, L721, L730, L733, L861, L904, L908, L912, L913, L914, L915, L922, L924, L927, L948, L956, L961, L980, L981, L1018, L1019, L1029, L1037, L1041, L1046, L1056, L1156, L1159, L1160, L1162, L1163, L1251, L1263, L1266, L1269, L1270, L1272, L1275, L1276, L1277, L1279, L1280, L1281, L1282, L1296, L1319, L1330, L1332, L1341, L1348, L1349, L1353, L1354, L1355, L1365, L1385, L1386, L1388, L1390, L1392, L1397, L1398, L1402, L1405, L1406, L1407, L1414, L1418, L1498, L1501, L1509, L1516, L1528, L1533, L1538, L1544, L1605, L1627, L1628, L1637, L1638, L1651, L1654, L1655, L1674, L1681, L1682, L1683, L1685, L1699, L1708, L1711, L1745, L1783, L1864, L1878, L1912, L1917, L1929, L1932, L1933, L1942, L1944, L1946, L1952, L1953, L1956, L1966, L1986, L2005, L2015, L2019, L2023, L2030, L2039, L2041, L2061, L2063, L2065, L2066, L2068, L2072, L2087, L2088, L2141, L2146, L2183, L2186, L2192, L2194, L2196, L2216, L2217, L2221, L2224, L2299, L2320, L2332, L2334, L2369, L2385, L2395, L2434, L2435, L2436, L2437, L2438, L2439, L2454, L2456, L2463, L2464, L2480, L2482, L2486, L2488, L2492, L2501, L2502, L2511, L2963 | 0 / 4 | 0 / 4 | 0 / 4 | 0 / 4 |
| L1315 | 0 / 40 | 0 / 40 | 0 / 40 | 0 / 40 |
| L1633 | 0 / 44 | 0 / 44 | 0 / 44 | 0 / 44 |
| L1486 | 0 / 48 | 0 / 48 | 0 / 48 | 0 / 48 |
| L2965 | 0 / 68 | 0 / 68 | 0 / 68 | 0 / 68 |
| L01, L02, L714, L1271, L1308, L1380, L1383, L1487, L1539, L2062, L2107, L2136, L2168, L2188 | 0 / 8 | 0 / 8 | 0 / 8 | 0 / 8 |

Evidence comes from the Task 4 archived status and smaps records, the Task 4 alias join, the Task 6 whole-VMA writable-segment attribution and the supplied loader configuration. The archive covers 330 of 331 attempted processes, including 113 with nonempty maps. [Task 4 process groups](../task4/relro_sharing_analysis.md) · [Task 6 accounting](../task6/service_consolidation_relro.md)
