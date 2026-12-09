# Dependency and table changes in two archived libraries

## Object locations on the TV

The unit is a 4 KiB image page. The matcher reconstructs ARM relocation destinations, compares the complete within-object offset sequence (including entry stride), relocation types and available string or symbol targets, and requires a unique placement. A unique multi-anchor match or an equal-sized exported object corroborates identity. Ambiguous intervals and destinations outside matched objects remain unassigned. Same-order writes alone cannot validate a stripped local table. This method can miss changed, shortened or inlined objects. A counted page still requires every attributed write on it to disappear and its replacement to avoid equivalent writable storage. [Matching and whole-page test](evidence/align_tables.py) · [Relative intervals and full per-page ledger](evidence/pages.json)

| Library | Located / examined objects | Written RELRO pages | All three categories, public → TV | Eligible top 15, public → TV |
| --- | --- | --- | --- | --- |
| L1253 | 442 / 1510 | 43 | 37 → 8 | 7 → 8 |
| L1252 | 404 / 783 | 22 | 20 → 6 | 6 → 6 |

The archived public debug packages describe reference builds. In particular, the older public and TV objects have different upstream patch levels. The TV match test is applied independently to every object. The public comparison uses Task 8 object order and categories. Per-page entries in the ledger map relative page numbers to object aliases and write counts. The category dictionary gives the type of each matched object. Counts are candidates supported by the matching rule, with incomplete coverage of the stripped images. [Public object definitions and category rules](../task8/relro_table_attribution.md)

## TV page ledger

The page number is relative to the lowest loadable image page. Each category lists all matched objects that receive at least one write on the page. The unassigned column counts individual dynamic writes. The JSON preserves write counts for each object and the list of unmatched public aliases. [Machine-readable ledger](evidence/pages.json)

### L1253

| Relative page | Writing objects by category | Unassigned writes |
| ---: | --- | ---: |
| 514 | Function pointers (O25) · Operation or type descriptors (O440, O500–O501, O686, O927–O930, O932, O1416–O1417) · String pointers (O301) · Structs with embedded pointers (O10, O24, O1338–O1339, O1457) | 76 |
| 515 | Operation or type descriptors (O441, O687, O692–O695, O933–O935, O939–O941, O1418, O1430) · Structs with embedded pointers (O39, O84, O894) | 294 |
| 516 | Operation or type descriptors (O27, O37, O64, O145, O317, O445, O502–O504, O688–O691, O938, O950, O955, O1419–O1420, O1429) · String pointers (O421) · Structs with embedded pointers (O15) | 118 |
| 517 | Operation or type descriptors (O83, O93, O144, O442–O444, O505–O509, O696–O703, O942–O948, O951–O952, O954) · Structs with embedded pointers (O13, O65, O1017) | 87 |
| 518 | Operation or type descriptors (O78, O103–O104, O110, O318, O446–O447, O510–O512, O704–O707, O957–O966, O1435) · Structs with embedded pointers (O60, O65, O85, O130) | 104 |
| 519 | Operation or type descriptors (O12, O319–O320, O513–O514, O644, O709–O711, O885, O967, O1340–O1341, O1458) · Structs with embedded pointers (O08, O149–O150) | 125 |
| 520 | Operation or type descriptors (O113–O116, O275, O714) · Structs with embedded pointers (O08, O23, O52, O476, O1018–O1019) | 275 |
| 521 | Operation or type descriptors (O737, O1342–O1343) · Structs with embedded pointers (O03, O07) | 8 |
| 522 | Structs with embedded pointers (O07, O816) | 46 |
| 523 | — | 101 |
| 524 | — | 105 |
| 525 | Structs with embedded pointers (O19) | 82 |
| 526 | Structs with embedded pointers (O11, O16, O19, O302) | 59 |
| 527 | Operation or type descriptors (O31, O452, O477) · Structs with embedded pointers (O01, O30, O61, O95, O131, O515) | 34 |
| 528 | Structs with embedded pointers (O01) | 0 |
| 529 | Structs with embedded pointers (O01) | 0 |
| 530 | Structs with embedded pointers (O01) | 0 |
| 531 | Structs with embedded pointers (O01) | 0 |
| 532 | Structs with embedded pointers (O01) | 0 |
| 533 | Structs with embedded pointers (O01) | 0 |
| 534 | Structs with embedded pointers (O01, O1020) | 44 |
| 535 | Operation or type descriptors (O134, O146–O147, O321, O448–O449, O516–O518, O520, O645, O715–O716, O718–O722, O972–O979, O981–O982, O1439–O1440) · Structs with embedded pointers (O56, O73, O102, O662, O817, O1346) | 95 |
| 536 | Operation or type descriptors (O38, O79, O117, O135, O146, O519, O521–O522, O723, O980) · String pointers (O1347) · Structs with embedded pointers (O17, O34, O46, O75, O303, O453) | 95 |
| 537 | Operation or type descriptors (O80, O322–O323, O450, O725–O730, O890, O984–O1000, O1446, O1448–O1449) · String pointers (O1348–O1350) · Structs with embedded pointers (O40, O304, O407, O525, O663) | 108 |
| 538 | Operation or type descriptors (O29, O94, O105, O523, O731, O764, O769, O778, O780, O1001–O1011, O1450–O1454) · Structs with embedded pointers (O26, O33, O304) | 92 |
| 539 | Operation or type descriptors (O05, O81, O148, O451, O524, O732–O736, O1012–O1014, O1455–O1456) · Structs with embedded pointers (O41) | 147 |
| 540 | Operation or type descriptors (O04–O05, O20, O32, O47, O74, O128, O457, O1029) | 12 |
| 541 | Operation or type descriptors (O02, O06, O21, O47, O101, O300, O891, O1030–O1031) | 20 |
| 542 | Operation or type descriptors (O02) | 0 |
| 543 | Operation or type descriptors (O02) | 0 |
| 544 | Operation or type descriptors (O02, O89, O136, O478, O818) | 308 |
| 545 | Operation or type descriptors (O118, O137, O479–O482) | 426 |
| 546 | Operation or type descriptors (O305–O306) | 466 |
| 547 | Operation or type descriptors (O119, O306, O483) · Structs with embedded pointers (O1352) | 445 |
| 548 | Operation or type descriptors (O781–O813, O1336–O1337) · Structs with embedded pointers (O53) | 220 |
| 549 | Operation or type descriptors (O1358–O1359) · Structs with embedded pointers (O53) | 440 |
| 550 | Operation or type descriptors (O670) | 443 |
| 551 | Operation or type descriptors (O62, O76, O90, O120–O122, O138–O141, O307–O308, O425–O426, O671) | 188 |
| 552 | Operation or type descriptors (O22, O35, O48, O57, O63, O71, O91, O309) · Structs with embedded pointers (O667, O1353) | 157 |
| 553 | Operation or type descriptors (O22, O28, O36, O43, O50, O55, O124, O427, O675) | 135 |
| 554 | Operation or type descriptors (O14, O125, O142, O310, O428, O431, O489–O490, O677–O678) | 202 |
| 555 | Operation or type descriptors (O44–O45, O142, O311–O312, O432–O436, O491, O684–O685, O920–O921) · String pointers (O1462) | 209 |
| 556 | Operation or type descriptors (O77, O92, O127, O143, O314–O316, O438–O439, O469, O498–O499, O666, O867, O926) · Structs with embedded pointers (O09) | 107 |

### L1252

| Relative page | Writing objects by category | Unassigned writes |
| ---: | --- | ---: |
| 362 | Operation or type descriptors (O14, O121, O132–O133, O155, O389–O391, O393, O466, O470–O475, O501–O502) · String pointers (O107) · Structs with embedded pointers (O04–O05, O12) | 27 |
| 363 | Operation or type descriptors (O156, O394–O397, O476–O500, O503–O520, O757–O759) · Structs with embedded pointers (O21, O31, O62, O152, O387) | 220 |
| 364 | Operation or type descriptors (O57, O63, O66, O81, O110, O122–O125, O134–O138, O158–O164, O399–O404, O406–O408, O410–O411, O523, O527) · Structs with embedded pointers (O463) | 115 |
| 365 | Operation or type descriptors (O57, O64, O68, O126, O157, O165, O398, O412, O560) · Structs with embedded pointers (O08–O09, O40, O42, O52–O53, O55, O67, O341, O464–O465) | 83 |
| 366 | Operation or type descriptors (O07, O111–O112, O139–O140, O150, O167–O169, O381, O415, O569–O570) · Structs with embedded pointers (O03, O33, O54, O85, O116) | 131 |
| 367 | Operation or type descriptors (O73–O74) · Structs with embedded pointers (O02–O03, O16, O108) | 179 |
| 368 | Operation or type descriptors (O71–O73, O106) · Structs with embedded pointers (O25, O34) | 169 |
| 369 | Structs with embedded pointers (O06) | 217 |
| 370 | Operation or type descriptors (O75) · Structs with embedded pointers (O01, O06, O10, O13, O119–O120) | 91 |
| 371 | Structs with embedded pointers (O01) | 0 |
| 372 | Structs with embedded pointers (O01) | 0 |
| 373 | Structs with embedded pointers (O01) | 0 |
| 374 | Structs with embedded pointers (O01) | 0 |
| 375 | Structs with embedded pointers (O01) | 0 |
| 376 | Structs with embedded pointers (O01) | 0 |
| 377 | Operation or type descriptors (O142–O143, O418–O422, O583–O589) · Structs with embedded pointers (O01, O131, O701) | 49 |
| 378 | Operation or type descriptors (O79, O83, O113, O127–O128, O141, O145, O151, O172–O173, O175–O177, O179, O416–O418, O423, O425–O426, O575–O582, O590–O592, O594, O596–O597, O604–O609, O765–O766) · Structs with embedded pointers (O24, O37, O48, O59, O86, O153, O363, O702) | 62 |
| 379 | Operation or type descriptors (O35, O49, O76–O77, O80, O82, O144, O146, O178, O180, O424, O598–O603, O611–O614) · String pointers (O783) · Structs with embedded pointers (O11, O18, O28, O32, O36, O39) | 32 |
| 380 | Operation or type descriptors (O50, O78, O114, O147, O182–O184, O432–O433) · String pointers (O711–O712, O755) · Structs with embedded pointers (O11, O20, O26, O29, O56, O60, O87, O117–O118, O149, O154) | 91 |
| 381 | Operation or type descriptors (O51, O84, O129–O130, O148, O185–O192, O434–O441, O629–O634, O637, O639–O645, O647–O654, O772–O774) · Structs with embedded pointers (O19, O27, O30, O118) | 107 |
| 382 | Operation or type descriptors (O22, O58, O65, O115, O192–O194, O214, O219, O386, O442–O460, O655–O663, O665–O683, O776–O780) · Structs with embedded pointers (O109) | 61 |
| 383 | Operation or type descriptors (O227, O460–O462, O684–O687, O781–O782) · Structs with embedded pointers (O15, O17) | 10 |

## Mapping processes and dependency evidence

Each process row below gives the direct co-mapped DT_NEEDED intermediaries and the count of distinct compatible undefined symbol names, including ELF versions, for each. A versionless reference can match a default export. Counts predict possible static resolution. Actual bindings, dynamic lookup and first-use times require different observations. Category b means an intermediate importer was found. With the root missing its exclusivity is provisional. Category c means no importer was recovered. [Snapshot extraction](evidence/dependencies.py) · [Per-process evidence](evidence/dependencies.json)

| Library | Mapped | Dual | a / b / c | Root ELF recovered |
| --- | --- | --- | --- | --- |
| L1253 | 63 | 46 | 0 / 61 / 2 | 0 |
| L1252 | 50 | 46 | 0 / 47 / 3 | 0 |

The two tables cover 67 distinct processes. Across either target, 63 had at least one recovered intermediary, and 4 had none. A dual-mapped process appears once for each target in the library counts.

| Library | Role | a | b (root unverified when absent) | c |
| --- | --- | --- | --- | --- |
| L1253 | PID 1 child | 0 | 40 | 1 |
| L1253 | Launcher child | 0 | 16 | 1 |
| L1253 | Other | 0 | 5 | 0 |
| L1252 | PID 1 child | 0 | 33 | 3 |
| L1252 | Launcher child | 0 | 13 | 0 |
| L1252 | Other | 0 | 1 | 0 |

| Library / process | Role | Class | Executable → target path | Direct intermediate aliases (compatible names) | Unique names | Dual | Target dirty KiB |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L1253 / P090 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 530 | no | 172 |
| L1253 / P106 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 180 |
| L1253 / P109 | Launcher child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491), L2329 (20), L767 (6) | 541 | yes | 172 |
| L1253 / P110 | Launcher child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L1666 (17), L1667 (40), L2058 (37), L2113 (491), L2448 (20), L767 (6) | 565 | yes | 180 |
| L1253 / P114 | Launcher child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 530 | no | 172 |
| L1253 / P121 | Launcher child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491), L2329 (20), L767 (6) | 541 | yes | 180 |
| L1253 / P181 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 530 | no | 172 |
| L1253 / P182 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491), L767 (6) | 540 | yes | 180 |
| L1253 / P183 | PID 1 child | b | Unresolved | L1203 (126), L2058 (37), L2113 (491), L2329 (20), L2505 (197), L2545 (101) | 717 | yes | 188 |
| L1253 / P184 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 172 |
| L1253 / P185 | PID 1 child | b | Unresolved | L1203 (126), L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491), L2505 (197) | 683 | yes | 172 |
| L1253 / P187 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 530 | yes | 180 |
| L1253 / P188 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491), L767 (6) | 540 | yes | 172 |
| L1253 / P189 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 530 | yes | 172 |
| L1253 / P193 | Launcher child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491) | 537 | no | 172 |
| L1253 / P194 | Launcher child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491) | 537 | yes | 172 |
| L1253 / P196 | Launcher child | b | Unresolved | L1354 (9), L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 531 | no | 0 |
| L1253 / P197 | Launcher child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491), L31 (39) | 548 | yes | 172 |
| L1253 / P200 | Other | b | Unresolved | L1354 (9), L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491), L2329 (20), L767 (6) | 541 | yes | 0 |
| L1253 / P203 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L1666 (17), L1667 (40), L2058 (37), L2113 (491), L767 (6) | 558 | yes | 172 |
| L1253 / P204 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 172 |
| L1253 / P206 | PID 1 child | b | Unresolved | L2058 (37) | 37 | yes | 172 |
| L1253 / P207 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 530 | yes | 172 |
| L1253 / P213 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491), L2329 (20), L767 (6) | 541 | yes | 172 |
| L1253 / P216 | PID 1 child | b | Unresolved | L2058 (37) | 37 | yes | 172 |
| L1253 / P218 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 180 |
| L1253 / P220 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 172 |
| L1253 / P221 | Launcher child | b | Unresolved | L2058 (37), L2113 (491), L2329 (20), L767 (6) | 507 | yes | 180 |
| L1253 / P228 | PID 1 child | b | Unresolved | L1203 (126), L2113 (491), L2409 (3), L2412 (60), L2505 (197), L2545 (101) | 724 | no | 172 |
| L1253 / P230 | Launcher child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 172 |
| L1253 / P231 | Launcher child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 172 |
| L1253 / P232 | PID 1 child | c | Unresolved | — | 0 | no | 172 |
| L1253 / P240 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 180 |
| L1253 / P241 | Launcher child | c | Unresolved | L2453 (0) | 0 | yes | 172 |
| L1253 / P243 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L1666 (17), L1667 (40), L2058 (37), L2113 (491), L767 (6) | 558 | yes | 172 |
| L1253 / P244 | Launcher child | b | Unresolved | L1666 (17), L1667 (40), L2058 (37), L2113 (491), L767 (6) | 523 | yes | 172 |
| L1253 / P248 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L2329 (20), L767 (6) | 507 | yes | 172 |
| L1253 / P249 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491) | 537 | no | 172 |
| L1253 / P251 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491), L2329 (20) | 538 | yes | 172 |
| L1253 / P252 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 172 |
| L1253 / P253 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 530 | yes | 172 |
| L1253 / P255 | PID 1 child | b | Unresolved | L1203 (126), L2113 (491), L2142 (4), L2505 (197) | 645 | yes | 172 |
| L1253 / P259 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491), L767 (6) | 540 | yes | 172 |
| L1253 / P263 | Other | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2058 (37), L2113 (491), L2545 (101) | 600 | no | 172 |
| L1253 / P267 | PID 1 child | b | Unresolved | L1667 (40) | 40 | no | 172 |
| L1253 / P268 | Launcher child | b | Unresolved | L1666 (17), L1667 (40), L2058 (37), L2113 (491), L767 (6) | 523 | yes | 172 |
| L1253 / P269 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 172 |
| L1253 / P270 | PID 1 child | b | Unresolved | L1666 (17), L1667 (40) | 45 | yes | 172 |
| L1253 / P271 | Launcher child | b | Unresolved | L1666 (17), L1667 (40), L18 (11), L2058 (37), L2545 (101) | 178 | no | 172 |
| L1253 / P272 | PID 1 child | b | Unresolved | L09 (2), L1667 (40), L2105 (29), L2113 (491), L2545 (101) | 585 | no | 172 |
| L1253 / P277 | Launcher child | b | Unresolved | L1666 (17), L1667 (40), L2058 (37), L2113 (491), L2545 (101), L58 (25), L767 (6) | 593 | yes | 172 |
| L1253 / P278 | PID 1 child | b | Unresolved | L2058 (37) | 37 | yes | 172 |
| L1253 / P279 | Launcher child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 172 |
| L1253 / P287 | PID 1 child | b | Unresolved | L1203 (126), L1667 (40), L2058 (37), L2113 (491), L2142 (4), L2329 (20), L2426 (13), L2505 (197), L767 (6) | 663 | yes | 172 |
| L1253 / P288 | PID 1 child | b | Unresolved | L100 (88), L1383 (27), L1397 (27), L1414 (43), L2113 (491), L2545 (101) | 626 | no | 172 |
| L1253 / P289 | PID 1 child | b | Unresolved | L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 530 | no | 172 |
| L1253 / P290 | PID 1 child | b | Unresolved | L1666 (17), L1667 (40), L2058 (37), L2113 (491), L2453 (0), L767 (6) | 523 | yes | 172 |
| L1253 / P291 | Other | b | Unresolved | L1354 (9), L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 531 | no | 0 |
| L1253 / P297 | Other | b | Unresolved | L1354 (9), L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 531 | no | 0 |
| L1253 / P302 | Other | b | Unresolved | L1354 (9), L1383 (27), L1397 (27), L1414 (43), L2113 (491) | 531 | no | 0 |
| L1253 / P303 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 180 |
| L1253 / P318 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 180 |
| L1253 / P327 | PID 1 child | b | Unresolved | L2058 (37), L2113 (491), L767 (6) | 504 | yes | 180 |
| L1252 / P106 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 104 |
| L1252 / P109 | Launcher child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 88 |
| L1252 / P110 | Launcher child | b | Unresolved | L12 (3), L1262 (172), L2112 (432), L2115 (14), L2319 (143) | 626 | yes | 104 |
| L1252 / P121 | Launcher child | b | Unresolved | L1260 (4), L1262 (172), L1927 (2), L2112 (432), L2115 (14), L2319 (143), L2514 (15) | 630 | yes | 104 |
| L1252 / P182 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14), L2240 (6), L2288 (103) | 586 | yes | 104 |
| L1252 / P183 | PID 1 child | b | Unresolved | L2115 (14), L2319 (143) | 151 | yes | 96 |
| L1252 / P184 | PID 1 child | b | Unresolved | L1262 (172), L1927 (2), L2112 (432), L2115 (14), L39 (11) | 542 | yes | 88 |
| L1252 / P185 | PID 1 child | b | Unresolved | L2112 (432), L2115 (14) | 436 | yes | 88 |
| L1252 / P186 | PID 1 child | c | Unresolved | — | 0 | no | 92 |
| L1252 / P187 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432) | 534 | yes | 96 |
| L1252 / P188 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14), L2954 (6) | 538 | yes | 88 |
| L1252 / P189 | PID 1 child | b | Unresolved | L1058 (3), L2959 (2) | 5 | yes | 88 |
| L1252 / P194 | Launcher child | b | Unresolved | L1262 (172), L2112 (432) | 534 | yes | 88 |
| L1252 / P197 | Launcher child | b | Unresolved | L2112 (432), L2115 (14) | 436 | yes | 88 |
| L1252 / P200 | Other | b | Unresolved | L1262 (172), L1432 (12), L2112 (432), L2115 (14) | 538 | yes | 104 |
| L1252 / P202 | PID 1 child | c | Unresolved | — | 0 | no | 88 |
| L1252 / P203 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14), L2319 (143) | 624 | yes | 88 |
| L1252 / P204 | PID 1 child | b | Unresolved | L1262 (172), L1661 (15), L2051 (6), L2112 (432), L2115 (14), L3022 (16) | 538 | yes | 88 |
| L1252 / P206 | PID 1 child | b | Unresolved | L90 (6) | 6 | yes | 88 |
| L1252 / P207 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432) | 534 | yes | 92 |
| L1252 / P208 | PID 1 child | b | Unresolved | L2112 (432) | 432 | no | 88 |
| L1252 / P213 | PID 1 child | b | Unresolved | L1262 (172), L14 (163), L2112 (432), L2115 (14), L2319 (143), L929 (106) | 726 | yes | 92 |
| L1252 / P216 | PID 1 child | b | Unresolved | L2115 (14) | 14 | yes | 88 |
| L1252 / P218 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 104 |
| L1252 / P220 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 88 |
| L1252 / P221 | Launcher child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14), L33 (1) | 535 | yes | 104 |
| L1252 / P230 | Launcher child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 88 |
| L1252 / P231 | Launcher child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 88 |
| L1252 / P240 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 104 |
| L1252 / P241 | Launcher child | b | Unresolved | L1262 (172), L2112 (432) | 534 | yes | 88 |
| L1252 / P243 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14), L2319 (143) | 624 | yes | 88 |
| L1252 / P244 | Launcher child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 92 |
| L1252 / P248 | PID 1 child | b | Unresolved | L1262 (172), L1927 (2), L2112 (432), L2115 (14) | 537 | yes | 88 |
| L1252 / P251 | PID 1 child | b | Unresolved | L1262 (172), L1432 (12), L2112 (432), L2115 (14) | 538 | yes | 88 |
| L1252 / P252 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 96 |
| L1252 / P253 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2514 (15) | 538 | yes | 88 |
| L1252 / P255 | PID 1 child | b | Unresolved | L2112 (432) | 432 | yes | 88 |
| L1252 / P259 | PID 1 child | b | Unresolved | L12 (3), L1262 (172), L1927 (2), L2112 (432), L2115 (14), L2319 (143) | 628 | yes | 88 |
| L1252 / P268 | Launcher child | b | Unresolved | L1058 (3), L1262 (172), L2112 (432), L2115 (14), L2319 (143) | 626 | yes | 88 |
| L1252 / P269 | PID 1 child | b | Unresolved | L1262 (172), L1927 (2), L2112 (432), L2115 (14), L39 (11) | 542 | yes | 88 |
| L1252 / P270 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432) | 534 | yes | 88 |
| L1252 / P274 | PID 1 child | c | Unresolved | — | 0 | no | 88 |
| L1252 / P277 | Launcher child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14), L57 (32), L59 (17), L858 (10) | 542 | yes | 88 |
| L1252 / P278 | PID 1 child | b | Unresolved | L2112 (432) | 432 | yes | 88 |
| L1252 / P279 | Launcher child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 88 |
| L1252 / P287 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14), L2319 (143) | 624 | yes | 88 |
| L1252 / P290 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 88 |
| L1252 / P303 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 104 |
| L1252 / P318 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 104 |
| L1252 / P327 | PID 1 child | b | Unresolved | L1262 (172), L2112 (432), L2115 (14) | 535 | yes | 104 |

## First-use loading and version migration

Each process can avoid at most its target dirty KiB in the preceding table. The gross column credits a process to every observed importer. The sole-edge ceiling credits it only if that intermediary is the only recovered direct dependency. Missing roots and explicit loads can eliminate the saving even there. Rows overlap. [Direct dependencies and process caps](evidence/dependencies.json)

| Target | Intermediary | Co-mapped processes | Gross overlapping KiB | Sole observed edge KiB |
| --- | --- | --- | --- | --- |
| L1253 | L2058 | 43 | 7320 | 516 |
| L1252 | L2112 | 43 | 3988 | 264 |
| L1253 | L1667 | 12 | 2072 | 172 |
| L1252 | L2115 | 36 | 3368 | 88 |
| L1252 | L90 | 1 | 88 | 88 |
| L1253 | L2113 | 55 | 8704 | 0 |
| L1253 | L767 | 31 | 5240 | 0 |
| L1253 | L1383 | 30 | 4332 | 0 |
| L1253 | L1397 | 30 | 4332 | 0 |
| L1253 | L1414 | 30 | 4332 | 0 |
| L1252 | L1262 | 38 | 3548 | 0 |
| L1253 | L1666 | 9 | 1556 | 0 |
| L1253 | L2329 | 9 | 1408 | 0 |
| L1253 | L2545 | 7 | 1220 | 0 |
| L1253 | L1203 | 5 | 876 | 0 |
| L1253 | L2505 | 5 | 876 | 0 |
| L1252 | L2319 | 9 | 836 | 0 |
| L1252 | L1927 | 5 | 456 | 0 |
| L1253 | L2142 | 2 | 344 | 0 |
| L1252 | L12 | 2 | 192 | 0 |
| L1252 | L1432 | 2 | 192 | 0 |
| L1252 | L2514 | 2 | 192 | 0 |
| L1253 | L2448 | 1 | 180 | 0 |
| L1252 | L1058 | 2 | 176 | 0 |
| L1252 | L39 | 2 | 176 | 0 |
| L1253 | L09 | 1 | 172 | 0 |
| L1253 | L100 | 1 | 172 | 0 |
| L1253 | L18 | 1 | 172 | 0 |
| L1253 | L2105 | 1 | 172 | 0 |
| L1253 | L2409 | 1 | 172 | 0 |
| L1253 | L2412 | 1 | 172 | 0 |
| L1253 | L2426 | 1 | 172 | 0 |
| L1253 | L31 | 1 | 172 | 0 |
| L1253 | L58 | 1 | 172 | 0 |
| L1252 | L1260 | 1 | 104 | 0 |
| L1252 | L2240 | 1 | 104 | 0 |
| L1252 | L2288 | 1 | 104 | 0 |
| L1252 | L33 | 1 | 104 | 0 |
| L1252 | L14 | 1 | 92 | 0 |
| L1252 | L929 | 1 | 92 | 0 |
| L1252 | L1661 | 1 | 88 | 0 |
| L1252 | L2051 | 1 | 88 | 0 |
| L1252 | L2954 | 1 | 88 | 0 |
| L1252 | L2959 | 1 | 88 | 0 |
| L1252 | L3022 | 1 | 88 | 0 |
| L1252 | L57 | 1 | 88 | 0 |
| L1252 | L59 | 1 | 88 | 0 |
| L1252 | L858 | 1 | 88 | 0 |
| L1253 | L1354 | 5 | 0 | 0 |

All L1252 intermediary aliases are listed above. Migrating every remaining user of the old ABI could avoid up to 4,260 KiB in 46 already-dual processes, assuming zero incremental footprint for the new ABI. In the 4 old-only processes, 356 KiB is exposed before charging the replacement. At the observed median new-library footprint of 172 KiB per process, the modeled old-only net is -332 KiB. The population estimate is 3928 KiB under those assumptions. ABI changes, initialization and remaining explicit loads can change both terms. [Per-process inputs](evidence/dependencies.json)

## Build options

These rows use source guards in the matching public package and only TV pages wholly assigned to guarded objects. The private key maps each source alias to its package path. Partial initializer guards and declaration-only headers receive no whole-object credit. A zero is a count under the present attribution. Linker repacking after reconfiguration has not been measured.

| Library | Option scope / function lost | Guard predicate (names aliased) | Guard evidence | Matched objects | Fully covered TV pages |
| --- | --- | --- | --- | --- | --- |
| L1253 | both curve and finite-field groups / Group capability advertisement for both families | either family enabled (both must be disabled for removal) | S002:23 | 1 | 2 |
| L1253 | diagnostic strings / Human-readable function or reason text | diagnostic strings enabled (negative disable guard) | S007:15, S008:15, S009:15, S011:17 | 36 | 0 |
| L1253 | message envelopes / Message-envelope processing | message envelopes enabled (negative disable guard) | S011:15 | 1 | 0 |
| L1253 | certificate management / Certificate management protocol | certificate management enabled (negative disable guard) | S013:15 | 1 | 0 |
| L1253 | curve groups / Elliptic-curve capability advertisement | curve groups enabled (negative disable guard) | S018:15, S176:788 | 16 | 0 |
| L1253 | finite-field groups / Finite-field key-exchange capability advertisement | finite-field groups enabled (negative disable guard) | S042:15, S176:772 | 9 | 0 |
| L1252 | diagnostic strings / Human-readable function or reason text | diagnostic strings enabled (negative disable guard) | S002:14, S004:14, S005:14, S007:14 | 56 | 0 |
| L1252 | message envelopes / Message-envelope processing | message envelopes enabled (negative disable guard) | S148:15 | 2 | 0 |
| L1252 | finite-field groups / Finite-field key-exchange capability advertisement | finite-field groups enabled (negative disable guard) | S149:15 | 1 | 0 |
| L1252 | curve groups / Elliptic-curve capability advertisement | curve groups enabled (negative disable guard) | S150:16 | 2 | 0 |

Largest-object coverage is explicit below. A dash indicates that the checks found no enclosing feature guard that removes the entire definition. Conditional rows inside a table can still affect its size. [Definitions, consumers and source aliases](../task8/relro_table_attribution.md)

| Library | Object | Located on TV | Whole-definition guard |
| --- | --- | --- | --- |
| L1253 | O01 | yes | — |
| L1253 | O02 | yes | both curve and finite-field groups |
| L1253 | O03 | yes | — |
| L1253 | O04 | yes | — |
| L1253 | O05 | yes | — |
| L1253 | O06 | yes | — |
| L1253 | O07 | yes | — |
| L1253 | O08 | yes | — |
| L1253 | O09 | yes | diagnostic strings |
| L1253 | O10 | yes | diagnostic strings |
| L1253 | O11 | yes | diagnostic strings |
| L1253 | O12 | yes | — |
| L1253 | O13 | yes | diagnostic strings, message envelopes |
| L1253 | O14 | yes | — |
| L1253 | O15 | yes | diagnostic strings, certificate management |
| L1252 | O01 | yes | — |
| L1252 | O02 | yes | diagnostic strings |
| L1252 | O03 | yes | — |
| L1252 | O04 | yes | diagnostic strings |
| L1252 | O05 | yes | diagnostic strings |
| L1252 | O06 | yes | diagnostic strings |
| L1252 | O07 | yes | — |
| L1252 | O08 | yes | diagnostic strings |
| L1252 | O09 | yes | diagnostic strings |
| L1252 | O10 | yes | diagnostic strings |
| L1252 | O11 | yes | diagnostic strings |
| L1252 | O12 | yes | — |
| L1252 | O13 | yes | — |
| L1252 | O14 | yes | — |
| L1252 | O15 | yes | diagnostic strings |
