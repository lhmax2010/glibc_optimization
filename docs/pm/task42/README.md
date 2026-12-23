# Task 42 · Early RELRO publication on TV-D

**Early publication worked on all six enabled boots. Q01 still took more than one second on all nine measured boots.** X03 exited successfully in every measured boot. The five ordered services started after Q01 exited in every case. The trial cannot establish behavior with a subsecond Q01.

| State | Selection | Idle net proxy | Playback net proxy | Median Q01 | Median initialization target active |
|---|---|---:|---:|---:|---:|
| D | Selection absent | Reference | Reference | 3.674 s | 12.549 s |
| E2 | L1253 and L1252 | 3,600 KiB | 3,208 KiB | 4.538 s | 12.960 s |
| E30 | Ranked list including E2 | 6,604 KiB | 6,064 KiB | 3.105 s | 17.405 s |

The net proxy is the drop in selected RELRO private dirty memory less allocated cache blocks. **E2 is the stronger starting point for further timing tests.** All 504 screened E2 observations showed shared residency. E30 saved another 3,004 KiB at idle and 2,856 KiB in playback by this measure, with later initialization on all three E30 boots. The timing difference is observational. The two lists overlap and their savings cannot be added.

This comparison uses the same candidate runtime and experimental units throughout. D includes H01 and V01. Stock and the candidate without units are functional controls only. Boot numbers follow the actual order in the tables. Each state has three boots. This single-device experiment does not establish a production default.

## S0 · Entry and control

The stock entry had F3 from earlier playback. The extra on-demand unit was recorded without a reset. One stock reboot returned F2 and the manager bulk query succeeded. Both hardware identifiers matched on each connection. The two stock subpackages, runtime digests, relative link and performance target matched. Of the inventoried paths, 314 matched and 39 were absent as before. Both package verification outputs matched byte for byte.

All 26 USB checks passed on TV-D. The delivery matched the approved build with patches 0001–0009, the loader configuration marker and three empty section differences. Only the installed subpackages were upgraded. A01 was retained by hard link with a separate copy. The rescue runtime and pre-existing shell were prepared before the transaction. A fresh ordinary shell worked. The versioned performance target, relative link, build identity, content and metadata passed. PID 1 and two resident service processes mapped the candidate loader and runtime. The control boot played once with no experiment units or selection. The runtime policy and policy-file digests matched entry.

The approved clip was placed by the ordinary account after verifying absence. Its SHA-256 matched. Ownership, mode and label were recorded and checked again before every playback. The host did not receive packages or runtime binaries from the USB device.

## S1 · Early publication and late verification

The static ARMv7 helper uses the Task 33 GCC 14.2 toolchain, softfp and NEON. ELF inspection found no interpreter or dynamic segment. The helper is root-owned with mode 0700. Both preset lists are root-owned with mode 0644 inside the 0700 trial directory. The host test uses scratch files and simulated attributes. Guard refusal, D, missing and malformed state, wrong mode, symbolic link, invalid list, both enabled presets and a pre-existing destination passed. The TV copy matched the build digest. Site constants and the verification script remain in the private evidence.

Both units are oneshots that remain active after exit. Q01 calls H01 directly with default dependencies disabled. The initialization target wants Q01, ordered before that target and Y01, U17, Y05, U01 and Y03. The candidate control confirmed those five early services. Q02 runs V01 after initialization and is wanted by the multi-user target. Neither file declares a hard dependency. The live manager supplied the service slice for Q01 and the slice and initialization target for Q02. Neither had a reverse hard requirement. The host parser reported the unavailable device executable path. The device manager loaded both definitions and the expected graph after reload.

The host namespace check precedes consumption of a root-owned 0600 state token. D publishes nothing. Before each planned reboot the driver removed any previous selection and cache, then wrote the next token. An unplanned reboot with an existing selection was not tested. Enabled H01 writes one volatile grant, L01 → C01 rwxat. It stages under a private 0700 parent, sets the domain owner and 0700 mode, C01 and transmutation, then publishes the 0711 root parent with the floor label. It copies a validated preset into a root-owned 0644 selection by exclusive rename. File operations and the event log run on the critical path. Policy enumeration and process scanning do not.

After initialization V01 compares the sorted runtime rule digest and count against the stock set or that set plus the one grant, checks persistent policy digests, scans process labels and checks directories, selection bytes and published file metadata. Its failure path removes the selection. Verification follows publication, so consumers may already have started by then. The PM reported the vendor source checks complete. The trial treated the web label as unavailable to tasks and the hat label as requiring privileged mediation. V01 still rejected either label, the other two reserved labels and C01 in the process scan. No special-label acquisition or synthetic isolation test was repeated. Product use still needs Route B review.

Manual E2 rehearsal took 4.9556 ms in H01, below the 100 ms reporting threshold. V01 took 1.58 s. The live check verified exactly one addition and no removals. The rehearsal selection and directories were retired and the first D boot confirmed the original rule set.

## Boot timing and X03

All times are monotonic seconds after boot unless marked ms. Unit elapsed time spans the main process start and exit timestamps recorded by the manager. H01 measures entry to its final event in user space. The intervals outside those marks do not identify what the manager, scheduler or storage was doing. V01 uses uptime at 10 ms resolution.

### Critical path

| Boot | Q01 start | Q01 exit | Q01 elapsed | Q01 start to H01 entry | H01 elapsed (ms) | Last mark to Q01 exit | Init active |
|---|---|---|---|---|---|---|---|
| D-1 | 7.52708 | 11.20143 | 3.67434 | 2.92642 | 4.94233 | 0.74298 | 12.27121 |
| E2-1 | 6.93592 | 11.47353 | 4.53761 | 3.02090 | 1087.44058 | 0.42926 | 12.21499 |
| E30-1 | 9.25357 | 12.35815 | 3.10458 | 0.88329 | 260.86150 | 1.96043 | 15.62481 |
| D-2 | 7.58250 | 11.46719 | 3.88469 | 3.50725 | 7.12667 | 0.37031 | 12.63555 |
| E30-2 | 7.96971 | 11.58896 | 3.61925 | 3.11714 | 355.99167 | 0.14612 | 17.48095 |
| E2-2 | 6.10311 | 12.34965 | 6.24654 | 2.16220 | 1228.44017 | 2.85590 | 13.09620 |
| D-3 | 7.85726 | 10.67878 | 2.82152 | 2.28192 | 321.40375 | 0.21819 | 12.54853 |
| E30-3 | 5.62625 | 8.40733 | 2.78108 | 1.05603 | 1717.42675 | 0.00763 | 17.40548 |
| E2-3 | 9.05482 | 12.29965 | 3.24482 | 2.15410 | 537.91100 | 0.55281 | 12.95975 |

Q01 above 1 s, retained under the protocol — D-1, E2-1, E30-1, D-2, E30-2, E2-2, D-3, E30-3, E2-3.

### Verification and boot completion

| Boot | Q02 start | Q02 exit | Q02 elapsed | V01 elapsed | Z02 start | Manager finish |
|---|---|---|---|---|---|---|
| D-1 | 31.890 | 36.075 | 4.185 | 4.160 | 4.856 | 118.096 |
| E2-1 | 33.148 | 37.367 | 4.219 | 4.200 | 3.740 | 116.220 |
| E30-1 | 32.910 | 39.652 | 6.742 | 6.730 | 3.348 | 118.352 |
| D-2 | 33.941 | 36.948 | 3.008 | 2.980 | 5.632 | 113.103 |
| E30-2 | 34.691 | 38.625 | 3.934 | 3.910 | 2.980 | 116.865 |
| E2-2 | 34.241 | 39.957 | 5.715 | 5.690 | 3.840 | 115.268 |
| D-3 | 32.522 | 37.279 | 4.758 | 4.700 | 4.316 | 113.889 |
| E30-3 | 32.904 | 39.637 | 6.733 | 6.710 | 3.252 | 117.663 |
| E2-3 | 34.386 | 37.681 | 3.296 | 3.250 | 5.304 | 114.088 |

### Manager phases

| Boot | Security start | Security finish | Generators start | Generators finish |
|---|---|---|---|---|
| D-1 | 4.736 | 4.742 | 5.153 | 5.254 |
| E2-1 | 3.613 | 3.620 | 4.089 | 4.255 |
| E30-1 | 3.081 | 3.086 | 3.632 | 3.735 |
| D-2 | 5.564 | 5.572 | 5.662 | 5.710 |
| E30-2 | 2.820 | 2.825 | 3.264 | 3.326 |
| E2-2 | 3.644 | 3.650 | 3.775 | 3.940 |
| D-3 | 4.096 | 4.101 | 4.259 | 4.320 |
| E30-3 | 3.126 | 3.131 | 3.230 | 3.537 |
| E2-3 | 4.933 | 4.938 | 5.054 | 5.122 |

### Service main start and active times

| Boot | Y01 start | Y01 active | U17 start | U17 active | Y05 start | Y05 active | U01 start | U01 active | Y03 start | Y03 active |
|---|---|---|---|---|---|---|---|---|---|---|
| D-1 | 11.820 | 11.820 | 11.827 | 11.830 | 11.883 | 11.883 | 11.902 | 11.902 | 12.202 | 12.202 |
| E2-1 | 11.789 | 11.789 | 11.794 | 11.794 | 11.824 | 11.824 | 11.830 | 11.830 | 11.807 | 11.807 |
| E30-1 | 12.773 | 12.773 | 13.074 | 13.074 | 13.110 | 13.140 | 13.151 | 13.151 | 13.787 | 13.788 |
| D-2 | 11.655 | 11.655 | 11.667 | 11.667 | 11.759 | 11.759 | 11.871 | 11.872 | 12.043 | 12.049 |
| E30-2 | 11.725 | 11.725 | 11.734 | 11.734 | 11.823 | 11.835 | 11.861 | 11.861 | 11.930 | 11.930 |
| E2-2 | 12.870 | 12.870 | 12.878 | 12.878 | 12.994 | 13.007 | 13.013 | 13.013 | 13.073 | 13.074 |
| D-3 | 11.826 | 11.826 | 11.921 | 11.921 | 12.129 | 12.130 | 12.162 | 12.162 | 12.397 | 12.397 |
| E30-3 | 10.823 | 10.848 | 11.295 | 11.300 | 13.774 | 13.775 | 15.374 | 15.374 | 16.786 | 16.786 |
| E2-3 | 14.065 | 14.066 | 14.082 | 14.083 | 14.197 | 14.197 | 14.211 | 14.211 | 14.172 | 14.172 |

### State medians [minimum–maximum]

N2 is the historical late setup from Task 41, boots 2, 4 and 6. Its two scripts performed different work. The elapsed intervals compare unit timing only. A dash means no corresponding measurement.

| Event or interval | D | E2 | E30 | N2 |
|---|---|---|---|---|
| Q01 start | 7.582 [7.527–7.857] | 6.936 [6.103–9.055] | 7.970 [5.626–9.254] | 7.629 [6.958–10.257] |
| Q01 exit | 11.201 [10.679–11.467] | 12.300 [11.474–12.350] | 11.589 [8.407–12.358] | 12.557 [12.506–14.718] |
| Q01 elapsed | 3.674 [2.822–3.885] | 4.538 [3.245–6.247] | 3.105 [2.781–3.619] | 5.599 [2.249–7.089] |
| Q02 start | 32.522 [31.890–33.941] | 34.241 [33.148–34.386] | 32.910 [32.904–34.691] | 33.293 [32.527–33.338] |
| Q02 exit | 36.948 [36.075–37.279] | 37.681 [37.367–39.957] | 39.637 [38.625–39.652] | 34.031 [33.805–34.361] |
| Q02 elapsed | 4.185 [3.008–4.758] | 4.219 [3.296–5.715] | 6.733 [3.934–6.742] | 1.068 [0.693–1.278] |
| Init active | 12.549 [12.271–12.636] | 12.960 [12.215–13.096] | 17.405 [15.625–17.481] | 13.320 [12.696–14.724] |
| Z02 start | 4.856 [4.316–5.632] | 3.840 [3.740–5.304] | 3.252 [2.980–3.348] | 5.296 [4.804–5.336] |
| Manager finish | 113.889 [113.103–118.096] | 115.268 [114.088–116.220] | 117.663 [116.865–118.352] | 114.743 [113.344–117.040] |
| Security start | 4.736 [4.096–5.564] | 3.644 [3.613–4.933] | 3.081 [2.820–3.126] | 5.140 [4.649–5.229] |
| Security finish | 4.742 [4.101–5.572] | 3.650 [3.620–4.938] | 3.086 [2.825–3.131] | 5.145 [4.654–5.235] |
| Generators start | 5.153 [4.259–5.662] | 4.089 [3.775–5.054] | 3.264 [3.230–3.632] | 5.226 [4.771–5.389] |
| Generators finish | 5.254 [4.320–5.710] | 4.255 [3.940–5.122] | 3.537 [3.326–3.735] | 5.290 [4.843–5.436] |
| Y01 start | 11.820 [11.655–11.826] | 12.870 [11.789–14.065] | 11.725 [10.823–12.773] | 13.598 [12.657–16.041] |
| Y01 active | 11.820 [11.655–11.826] | 12.870 [11.789–14.066] | 11.725 [10.848–12.773] | 13.598 [12.657–16.041] |
| U17 start | 11.827 [11.667–11.921] | 12.878 [11.794–14.082] | 11.734 [11.295–13.074] | 13.605 [12.665–16.077] |
| U17 active | 11.830 [11.667–11.921] | 12.878 [11.794–14.083] | 11.734 [11.300–13.074] | 13.605 [12.671–16.078] |
| Y05 start | 11.883 [11.759–12.129] | 12.994 [11.824–14.197] | 13.110 [11.823–13.774] | 13.657 [12.705–16.456] |
| Y05 active | 11.883 [11.759–12.130] | 13.007 [11.824–14.197] | 13.140 [11.835–13.775] | 13.657 [12.705–16.459] |
| U01 start | 11.902 [11.871–12.162] | 13.013 [11.830–14.211] | 13.151 [11.861–15.374] | 13.843 [12.709–16.476] |
| U01 active | 11.902 [11.872–12.162] | 13.013 [11.830–14.211] | 13.151 [11.861–15.374] | 13.844 [12.709–16.476] |
| Y03 start | 12.202 [12.043–12.397] | 13.073 [11.807–14.172] | 13.787 [11.930–16.786] | 13.636 [12.744–16.281] |
| Y03 active | 12.202 [12.049–12.397] | 13.074 [11.807–14.172] | 13.788 [11.930–16.786] | 13.636 [12.745–16.282] |
| H01 elapsed (ms) | 7.127 [4.942–321.404] | 1,087.441 [537.911–1,228.440] | 355.992 [260.862–1,717.427] | — |
| V01 elapsed | 4.160 [2.980–4.700] | 4.200 [3.250–5.690] | 6.710 [3.910–6.730] | — |
| Q01 start to H01 entry | 2.926 [2.282–3.507] | 2.162 [2.154–3.021] | 1.056 [0.883–3.117] | — |
| Last mark to Q01 exit | 0.370 [0.218–0.743] | 0.553 [0.429–2.856] | 0.146 [0.008–1.960] | — |

### H01 event timestamps

The first column of times gives absolute entry in seconds. All other marks give cumulative milliseconds since that entry. D stops after state consumption.

| Boot | Entry | start | consumed | state | list | grant | stage | domain | published | selected | done |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rehearsal | 1190.230428 | 1.6172 | 3.0293 | 3.0861 | 3.1824 | 3.3894 | 3.6932 | 3.7957 | 3.8977 | 4.9338 | 4.9556 |
| D-1 | 10.453505 | 1.5023 | 4.8672 | 4.9329 | — | — | — | — | — | — | 4.9423 |
| E2-1 | 9.956822 | 423.3113 | 1033.1365 | 1033.2107 | 1067.6581 | 1067.8320 | 1081.4691 | 1081.7821 | 1081.8582 | 1087.1418 | 1087.4406 |
| E30-1 | 10.136857 | 4.4810 | 49.3476 | 49.4063 | 257.6828 | 258.0182 | 258.7424 | 258.9578 | 259.0427 | 260.8259 | 260.8615 |
| D-2 | 11.089750 | 4.8505 | 7.0683 | 7.1182 | — | — | — | — | — | — | 7.1267 |
| E30-2 | 11.086849 | 24.2757 | 159.1355 | 159.1979 | 162.1176 | 165.4823 | 165.8607 | 166.0146 | 166.0973 | 355.9474 | 355.9917 |
| E2-2 | 8.265308 | 10.0374 | 16.2611 | 16.3209 | 290.9099 | 322.8943 | 1083.0358 | 1083.4000 | 1226.6310 | 1228.4083 | 1228.4402 |
| D-3 | 10.139180 | 244.7566 | 321.3342 | 321.3947 | — | — | — | — | — | — | 321.4038 |
| E30-3 | 6.682277 | 6.5322 | 867.1873 | 867.2447 | 1140.0194 | 1140.3302 | 1142.1360 | 1142.4736 | 1142.5560 | 1717.3710 | 1717.4268 |
| E2-3 | 11.208925 | 295.4148 | 533.0033 | 533.0640 | 534.7655 | 535.0568 | 535.4303 | 535.5578 | 535.6320 | 537.8674 | 537.9110 |

### V01 and repeat scans

The event marks use uptime in seconds. Each verification started after the initialization target became active. D skips publication-specific checks. The last column counts readable process labels at the independent stable check.

| Boot | Start | Runtime rules | Policy files | Scan | Directories | Selection | Cache files | Done | Stable labels |
|---|---|---|---|---|---|---|---|---|---|
| D-1 | 31.91 | 35.98 | 36.00 | 36.07 | — | — | — | 36.07 | 341 |
| E2-1 | 33.16 | 37.11 | 37.15 | 37.23 | 37.26 | 37.30 | 37.36 | 37.36 | 338 |
| E30-1 | 32.92 | 38.63 | 38.66 | 38.76 | 38.79 | 38.84 | 39.65 | 39.65 | 336 |
| D-2 | 33.96 | 36.85 | 36.87 | 36.94 | — | — | — | 36.94 | 343 |
| E30-2 | 34.71 | 37.64 | 37.66 | 37.73 | 37.75 | 37.78 | 38.62 | 38.62 | 341 |
| E2-2 | 34.26 | 39.74 | 39.76 | 39.83 | 39.86 | 39.89 | 39.95 | 39.95 | 342 |
| D-3 | 32.57 | 37.18 | 37.20 | 37.27 | — | — | — | 37.27 | 336 |
| E30-3 | 32.92 | 38.58 | 38.62 | 38.70 | 38.73 | 38.77 | 39.63 | 39.63 | 347 |
| E2-3 | 34.42 | 37.48 | 37.50 | 37.57 | 37.60 | 37.62 | 37.67 | 37.67 | 337 |

### Initializer and manager observations

X03 initializes a diagnostic module. The last three columns use the ±2 s window around its exit in the manager snapshot. They count distinct other starts, name target starts and count other exit-code failures. PID-filtered log excerpts are private and limited to 40 lines. The snapshot can miss unloaded jobs.

| Boot | X03 start–exit | Duration | Exit code | PID lines | Other starts | Targets | Other failures |
|---|---|---|---|---|---|---|---|
| D-1 | 7.747–18.067 | 10.320 | 0 | 2 | 26 | — | 0 |
| E2-1 | 6.958–15.688 | 8.730 | 0 | 1 | 24 | — | 0 |
| E30-1 | 9.281–24.126 | 14.846 | 0 | 1 | 12 | — | 0 |
| D-2 | 10.404–13.719 | 3.315 | 0 | 1 | 24 | Y05, U01, Y03 | 0 |
| E30-2 | 8.018–18.099 | 10.080 | 0 | 2 | 30 | — | 1 |
| E2-2 | 6.125–17.093 | 10.968 | 0 | 1 | 28 | — | 0 |
| D-3 | 9.064–13.765 | 4.701 | 0 | 1 | 34 | Y01, U17, Y05, U01, Y03 | 1 |
| E30-3 | 6.533–19.083 | 12.550 | 0 | 2 | 28 | — | 1 |
| E2-3 | 9.843–14.634 | 4.791 | 0 | 1 | 35 | Y01, U17, Y05, U01, Y03 | 0 |

| Boot | Stable managers | Same five namespaces as PID 1 | Other Q01 forks logged | Guard exit | Rule lines | Labels scanned | Exited unread |
|---|---|---|---|---|---|---|---|
| D-1 | 2 | 2 | 1 | Yes | 6987 | 333 | 1 |
| E2-1 | 2 | 2 | 1 | Yes | 6988 | 343 | 1 |
| E30-1 | 2 | 2 | 1 | Yes | 6988 | 340 | 1 |
| D-2 | 2 | 2 | 1 | Yes | 6987 | 347 | 1 |
| E30-2 | 2 | 2 | 1 | Yes | 6988 | 333 | 1 |
| E2-2 | 2 | 2 | 1 | Yes | 6988 | 344 | 1 |
| D-3 | 2 | 2 | 1 | Yes | 6987 | 329 | 1 |
| E30-3 | 2 | 2 | 1 | Yes | 6988 | 350 | 1 |
| E2-3 | 2 | 2 | 1 | Yes | 6988 | 330 | 1 |

All three other exit-code events shown above belong to the same known F2 member. The stable check compares PID, mount, user, network and UTS namespaces. A guard exit records rejection without publishing. Every stable repeat scan found zero prohibited process labels. Each enabled boot retained exactly the original 6,987 rows plus the approved row and each D boot retained the original rows alone. Persistent policy hashes agreed at all nine checks. It does not identify the parent of a short-lived process after that process has exited.

## S2 · Frozen selection and limits

The first D boot reproduced the Task 40 list, ordering and individual limits. The rerank excluded T005 because of an unsupported character. L1056 filled the last slot. Both E2 names ranked first. On-device dynamic name checks preceded the E30 preset. The scan excluded the loader, the C runtime and libraries with fewer than two median eligible mappings.

For each idle sweep, B is the protected span in KiB and n is the count of eligible mapping processes. The per-library ceiling is min(B × (n − 1), Σ min(B, RELRO Private_Dirty per process)). The table shows separate medians over the three idle sweeps and sums the library ceilings. It describes the reference population, which can change on later boots.

| Rank | Library | Mappings | Pages / process | Ceiling KiB |
|---|---|---|---|---|
| 1 | L1253 | 16 | 43 | 2580 |
| 2 | L1252 | 13 | 22 | 1056 |
| 3 | L1633 | 15 | 11 | 616 |
| 4 | T004 | 15 | 9 | 504 |
| 5 | L2504 | 20 | 5 | 380 |
| 6 | L973 | 6 | 16 | 320 |
| 7 | L1530 | 21 | 4 | 320 |
| 8 | L2113 | 15 | 5 | 280 |
| 9 | L983 | 21 | 3 | 240 |
| 10 | L1054 | 21 | 3 | 240 |
| 11 | L1408 | 4 | 19 | 228 |
| 12 | L1489 | 20 | 3 | 228 |
| 13 | L2112 | 12 | 5 | 220 |
| 14 | T015 | 21 | 2 | 160 |
| 15 | L1487 | 21 | 2 | 160 |
| 16 | L1539 | 21 | 2 | 160 |
| 17 | T018 | 21 | 2 | 160 |
| 18 | T019 | 6 | 8 | 160 |
| 19 | L1928 | 7 | 6 | 144 |
| 20 | L2107 | 18 | 2 | 136 |
| 21 | L1477 | 5 | 7 | 112 |
| 22 | T023 | 15 | 2 | 112 |
| 23 | L2223 | 7 | 4 | 96 |
| 24 | L2420 | 3 | 12 | 96 |
| 25 | L1262 | 12 | 2 | 88 |
| 26 | L1829 | 12 | 2 | 88 |
| 27 | T028 | 8 | 3 | 84 |
| 28 | L1019 | 21 | 1 | 80 |
| 29 | L1029 | 21 | 1 | 80 |
| 30 | L1056 | 21 | 1 | 80 |
|  | First two |  |  | 3636 |
|  | All 30 |  |  | 9208 |

## S3 · Memory measurements

The strict screen matches the real, effective and saved UID and primary GID, L01 and empty inherited, permitted and effective capability sets. D01 uses the historical effective UID, label and zero effective capabilities. RELRO totals use the device program headers and the repository scanner. For cache-backed VMAs the reducer checks inode, read-only permissions, load bias and offset, then includes their private dirty bytes in the corresponding library and aggregate. A shared page counts once per process mapping. It is not a count of unique physical pages.

Every sweep had a successful sync and drop-caches receipt immediately beforehand. Each row gives the median of three sweeps after summing within each sweep. Summary cells give the median [minimum–maximum] of boot medians. Differences subtract state medians. Dirty columns are RELRO Private_Dirty in KiB. Pss is in KiB. Adjusted Pss excludes the same assembly family as the historical control. Pair covers the first two libraries and list covers all 30 even when the selector is absent or narrower.

### Idle

| Boot | Pair dirty | Pair shared pages | List dirty | List shared pages | Screen dirty | D01 dirty | System dirty | Pss | Adjusted Pss |
|---|---|---|---|---|---|---|---|---|---|
| D-1 | 3896 | 0 | 10036 | 0 | 23140 | 23940 | 95296 | 397918 | 389922 |
| E2-1 | 28 | 314 | 6168 | 314 | 19280 | 20080 | 91436 | 396428 | 389420 |
| E30-1 | 28 | 314 | 2284 | 859 | 15360 | 16160 | 87516 | 391356 | 386832 |
| D-2 | 3896 | 0 | 10036 | 0 | 23148 | 23948 | 95676 | 403453 | 397865 |
| E30-2 | 28 | 314 | 2484 | 823 | 15580 | 16380 | 87736 | 391893 | 385029 |
| E2-2 | 28 | 314 | 6168 | 314 | 19272 | 20072 | 91800 | 396531 | 388415 |
| D-3 | 3896 | 0 | 10036 | 0 | 23148 | 23948 | 95676 | 394431 | 390096 |
| E30-3 | 28 | 314 | 2620 | 798 | 15712 | 16512 | 87868 | 386239 | 382863 |
| E2-3 | 24 | 316 | 6164 | 316 | 19268 | 20068 | 91796 | 391618 | 388866 |
| E2 − D | -3868 | 314 | -3868 | 314 | -3876 | -3876 | -3880 | -1490 | -1230 |
| E30 − D | -3868 | 314 | -7552 | 823 | -7568 | -7568 | -7940 | -6562 | -5067 |

| Metric | D | E2 | E30 |
|---|---|---|---|
| Pair dirty | 3,896 [3,896–3,896] | 28 [24–28] | 28 [28–28] |
| Pair shared pages | 0 [0–0] | 314 [314–316] | 314 [314–314] |
| List dirty | 10,036 [10,036–10,036] | 6,168 [6,164–6,168] | 2,484 [2,284–2,620] |
| List shared pages | 0 [0–0] | 314 [314–316] | 823 [798–859] |
| Screen dirty | 23,148 [23,140–23,148] | 19,272 [19,268–19,280] | 15,580 [15,360–15,712] |
| D01 dirty | 23,948 [23,940–23,948] | 20,072 [20,068–20,080] | 16,380 [16,160–16,512] |
| System dirty | 95,676 [95,296–95,676] | 91,796 [91,436–91,800] | 87,736 [87,516–87,868] |
| Pss | 397,918 [394,431–403,453] | 396,428 [391,618–396,531] | 391,356 [386,239–391,893] |
| Adjusted Pss | 390,096 [389,922–397,865] | 388,866 [388,415–389,420] | 385,029 [382,863–386,832] |

| State | Reference KiB | Dirty decrease KiB | Cache KiB | Net proxy KiB | Net / ceiling |
|---|---|---|---|---|---|
| E2 | 3636 | 3868 | 268 | 3600 | 99.0% |
| E30 | 9208 | 7552 | 948 | 6604 | 71.7% |

The proxy subtracts median allocated cache blocks (du after idle or after playback) once from the corresponding selected-library dirty decrease. It does not include metadata outside those files or private costs elsewhere. Differences in mapping populations can move the ratio away from the reference prediction. Do not add these figures to system Pss changes.

| State | Library | Mapped in screen | Hit | Earlier miss | Other miss | Outside screen | Dirty KiB | Shared pages |
|---|---|---|---|---|---|---|---|---|
| E2 | L1253 | 16 | 16 | 0 | 0 | 42 | 24 | 98 |
| E2 | L1252 | 13 | 13 | 0 | 0 | 33 | 4 | 216 |
| E30 | L1253 | 16 | 16 | 0 | 0 | 42 | 24 | 98 |
| E30 | L1252 | 13 | 13 | 0 | 0 | 33 | 4 | 216 |
| E30 | L1633 | 15 | 3 | 0 | 12 | 28 | 288 | 3 |
| E30 | T004 | 15 | 0 | 0 | 15 | 28 | 512 | 0 |
| E30 | L2504 | 20 | 20 | 0 | 0 | 62 | 0 | 40 |
| E30 | L973 | 6 | 5 | 0 | 1 | 15 | 76 | 20 |
| E30 | L1530 | 21 | 18 | 0 | 3 | 69 | 52 | 54 |
| E30 | L2113 | 15 | 15 | 0 | 0 | 35 | 12 | 30 |
| E30 | L983 | 21 | 21 | 0 | 0 | 72 | 0 | 42 |
| E30 | L1054 | 21 | 21 | 0 | 0 | 70 | 0 | 63 |
| E30 | L1408 | 4 | 0 | 0 | 4 | 10 | 232 | 0 |
| E30 | L1489 | 20 | 0 | 0 | 20 | 60 | 160 | 0 |
| E30 | L2112 | 12 | 12 | 0 | 0 | 27 | 12 | 24 |
| E30 | T015 | 21 | 0 | 0 | 21 | 75 | 168 | 0 |
| E30 | L1487 | 21 | 21 | 0 | 0 | 69 | 0 | 42 |
| E30 | L1539 | 21 | 21 | 0 | 0 | 69 | 0 | 42 |
| E30 | T018 | 21 | 0 | 0 | 21 | 67 | 168 | 0 |
| E30 | T019 | 6 | 0 | 0 | 6 | 18 | 172 | 0 |
| E30 | L1928 | 7 | 6 | 0 | 1 | 22 | 24 | 12 |
| E30 | L2107 | 18 | 13 | 0 | 5 | 62 | 40 | 26 |
| E30 | L1477 | 5 | 4 | 0 | 1 | 11 | 108 | 4 |
| E30 | T023 | 15 | 0 | 0 | 15 | 49 | 120 | 0 |
| E30 | L2223 | 7 | 0 | 0 | 7 | 20 | 80 | 0 |
| E30 | L2420 | 3 | 3 | 0 | 0 | 15 | 0 | 6 |
| E30 | L1262 | 12 | 12 | 0 | 0 | 22 | 0 | 24 |
| E30 | L1829 | 12 | 12 | 0 | 0 | 22 | 0 | 24 |
| E30 | T028 | 8 | 7 | 0 | 1 | 29 | 64 | 7 |
| E30 | L1019 | 21 | 21 | 0 | 0 | 68 | 0 | 21 |
| E30 | L1029 | 21 | 21 | 0 | 0 | 71 | 0 | 21 |
| E30 | L1056 | 21 | 21 | 0 | 0 | 75 | 0 | 21 |

Counts use the same two-stage medians. Each column is independent. A hit needs a shared clean or shared dirty page in the corresponding cache image. Earlier means the process started before Q01 main start. Timing alone does not establish the reason for a miss. Other misses have unverified causes. Outside counts excluded mapping processes separately. D has no cache.

### Playback

| Boot | Pair dirty | Pair shared pages | List dirty | List shared pages | Screen dirty | D01 dirty | System dirty | Pss | Adjusted Pss |
|---|---|---|---|---|---|---|---|---|---|
| D-1 | 3636 | 0 | 9496 | 0 | 22080 | 22880 | 98288 | 457386 | 449390 |
| E2-1 | 160 | 225 | 6020 | 225 | 18604 | 19404 | 94812 | 451476 | 444468 |
| E30-1 | 160 | 225 | 2288 | 742 | 14872 | 15672 | 91080 | 446368 | 441844 |
| D-2 | 3636 | 0 | 9496 | 0 | 22080 | 22880 | 98660 | 456789 | 451201 |
| E30-2 | 160 | 225 | 2484 | 708 | 15068 | 15868 | 91276 | 446896 | 440032 |
| E2-2 | 160 | 225 | 6020 | 225 | 18604 | 19404 | 95184 | 451309 | 443193 |
| D-3 | 3636 | 0 | 9496 | 0 | 22080 | 22880 | 98660 | 454394 | 450059 |
| E30-3 | 160 | 225 | 2620 | 684 | 15204 | 16004 | 91412 | 446767 | 443391 |
| E2-3 | 156 | 227 | 6016 | 227 | 18600 | 19400 | 95180 | 446344 | 443592 |
| E2 − D | -3476 | 225 | -3476 | 225 | -3476 | -3476 | -3480 | -5480 | -6467 |
| E30 − D | -3476 | 225 | -7012 | 708 | -7012 | -7012 | -7384 | -10022 | -8215 |

| Metric | D | E2 | E30 |
|---|---|---|---|
| Pair dirty | 3,636 [3,636–3,636] | 160 [156–160] | 160 [160–160] |
| Pair shared pages | 0 [0–0] | 225 [225–227] | 225 [225–225] |
| List dirty | 9,496 [9,496–9,496] | 6,020 [6,016–6,020] | 2,484 [2,288–2,620] |
| List shared pages | 0 [0–0] | 225 [225–227] | 708 [684–742] |
| Screen dirty | 22,080 [22,080–22,080] | 18,604 [18,600–18,604] | 15,068 [14,872–15,204] |
| D01 dirty | 22,880 [22,880–22,880] | 19,404 [19,400–19,404] | 15,868 [15,672–16,004] |
| System dirty | 98,660 [98,288–98,660] | 95,180 [94,812–95,184] | 91,276 [91,080–91,412] |
| Pss | 456,789 [454,394–457,386] | 451,309 [446,344–451,476] | 446,767 [446,368–446,896] |
| Adjusted Pss | 450,059 [449,390–451,201] | 443,592 [443,193–444,468] | 441,844 [440,032–443,391] |

| State | Reference KiB | Dirty decrease KiB | Cache KiB | Net proxy KiB | Net / ceiling |
|---|---|---|---|---|---|
| E2 | 3636 | 3476 | 268 | 3208 | 88.2% |
| E30 | 9208 | 7012 | 948 | 6064 | 65.9% |

The proxy subtracts median allocated cache blocks (du after idle or after playback) once from the corresponding selected-library dirty decrease. It does not include metadata outside those files or private costs elsewhere. Differences in mapping populations can move the ratio away from the reference prediction. Do not add these figures to system Pss changes.

| State | Library | Mapped in screen | Hit | Earlier miss | Other miss | Outside screen | Dirty KiB | Shared pages |
|---|---|---|---|---|---|---|---|---|
| E2 | L1253 | 15 | 15 | 0 | 0 | 43 | 156 | 30 |
| E2 | L1252 | 12 | 12 | 0 | 0 | 35 | 4 | 195 |
| E30 | L1253 | 15 | 15 | 0 | 0 | 43 | 156 | 30 |
| E30 | L1252 | 12 | 12 | 0 | 0 | 35 | 4 | 195 |
| E30 | L1633 | 14 | 3 | 0 | 11 | 29 | 268 | 3 |
| E30 | T004 | 14 | 0 | 0 | 14 | 29 | 476 | 0 |
| E30 | L2504 | 19 | 19 | 0 | 0 | 63 | 0 | 38 |
| E30 | L973 | 6 | 5 | 0 | 1 | 17 | 76 | 20 |
| E30 | L1530 | 20 | 17 | 0 | 3 | 70 | 52 | 51 |
| E30 | L2113 | 14 | 14 | 0 | 0 | 36 | 12 | 28 |
| E30 | L983 | 20 | 20 | 0 | 0 | 73 | 0 | 40 |
| E30 | L1054 | 20 | 20 | 0 | 0 | 71 | 0 | 60 |
| E30 | L1408 | 4 | 0 | 0 | 4 | 11 | 232 | 0 |
| E30 | L1489 | 19 | 0 | 0 | 19 | 61 | 152 | 0 |
| E30 | L2112 | 11 | 11 | 0 | 0 | 29 | 12 | 22 |
| E30 | T015 | 20 | 0 | 0 | 20 | 76 | 160 | 0 |
| E30 | L1487 | 20 | 20 | 0 | 0 | 70 | 0 | 40 |
| E30 | L1539 | 20 | 20 | 0 | 0 | 70 | 0 | 40 |
| E30 | T018 | 20 | 0 | 0 | 20 | 68 | 160 | 0 |
| E30 | T019 | 6 | 0 | 0 | 6 | 18 | 172 | 0 |
| E30 | L1928 | 7 | 6 | 0 | 1 | 23 | 24 | 12 |
| E30 | L2107 | 17 | 12 | 0 | 5 | 63 | 40 | 24 |
| E30 | L1477 | 5 | 4 | 0 | 1 | 13 | 108 | 4 |
| E30 | T023 | 14 | 0 | 0 | 14 | 50 | 112 | 0 |
| E30 | L2223 | 7 | 0 | 0 | 7 | 22 | 80 | 0 |
| E30 | L2420 | 3 | 3 | 0 | 0 | 17 | 0 | 6 |
| E30 | L1262 | 11 | 11 | 0 | 0 | 24 | 0 | 22 |
| E30 | L1829 | 11 | 11 | 0 | 0 | 24 | 0 | 22 |
| E30 | T028 | 7 | 6 | 0 | 1 | 30 | 56 | 6 |
| E30 | L1019 | 20 | 20 | 0 | 0 | 69 | 0 | 20 |
| E30 | L1029 | 20 | 20 | 0 | 0 | 72 | 0 | 20 |
| E30 | L1056 | 20 | 20 | 0 | 0 | 76 | 0 | 20 |

Counts use the same two-stage medians. Each column is independent. A hit needs a shared clean or shared dirty page in the corresponding cache image. Earlier means the process started before Q01 main start. Timing alone does not establish the reason for a miss. Other misses have unverified causes. Outside counts excluded mapping processes separately. D has no cache.

## Coverage checks and publication

Each row pools observed process–library pairs across the three sweeps in that scene and boot. A repeated process contributes once per sweep. Only enabled names count. A remap means an image-backed VMA exists. A hit also requires shared residency. The three miss columns count process–library observations. Earlier and unexplained apply within the screen. Outside covers all other processes mapping those names. Per-process records remain private.

| Boot | Scene | Screened | Remap | Hits | Rate | Earlier | Unexplained | Outside |
|---|---|---|---|---|---|---|---|---|
| E2-1 | idle | 87 | 87 | 87 | 100.0% | 0 | 0 | 225 |
| E2-1 | play | 81 | 81 | 81 | 100.0% | 0 | 0 | 234 |
| E30-1 | idle | 1316 | 1079 | 941 | 71.5% | 0 | 375 | 3945 |
| E30-1 | play | 1248 | 1023 | 891 | 71.4% | 0 | 357 | 4056 |
| E30-2 | idle | 1316 | 1028 | 887 | 67.4% | 0 | 429 | 3945 |
| E30-2 | play | 1248 | 975 | 840 | 67.3% | 0 | 408 | 4056 |
| E2-2 | idle | 87 | 87 | 87 | 100.0% | 0 | 0 | 225 |
| E2-2 | play | 81 | 81 | 81 | 100.0% | 0 | 0 | 234 |
| E30-3 | idle | 1316 | 1022 | 878 | 66.7% | 0 | 438 | 3945 |
| E30-3 | play | 1248 | 969 | 831 | 66.6% | 0 | 417 | 4056 |
| E2-3 | idle | 87 | 87 | 87 | 100.0% | 0 | 0 | 225 |
| E2-3 | play | 81 | 81 | 81 | 100.0% | 0 | 0 | 234 |

E30 showed shared residency in 2,706 of 3,948 screened idle observations and 2,562 of 3,744 playback observations. A further 423 idle and 405 playback observations had an image mapping without a shared page at sampling time. These cases count as misses under the specified definition. Zero screened misses predated the start of Q01.

At three audit points (before idle, after idle and after playback), each enabled library had one visible image and record. Their inode, digest and size remained unchanged within each boot. The VMA columns count explicit digest checks through live mapping links. Every checked link matched its published image. The reducer separately checked the image inode and range in each full sweep.

| Boot | Images | Image bytes | Records | Record bytes | Allocated KiB | Pre-idle VMAs | Idle VMAs | After VMAs |
|---|---|---|---|---|---|---|---|---|
| E2-1 | 2 | 266240 | 2 | 256 | 268 | 27 | 27 | 27 |
| E30-1 | 30 | 847872 | 30 | 3840 | 948 | 372 | 372 | 372 |
| E30-2 | 30 | 847872 | 30 | 3840 | 948 | 339 | 231 | 355 |
| E2-2 | 2 | 266240 | 2 | 256 | 268 | 27 | 27 | 27 |
| E30-3 | 30 | 847872 | 30 | 3840 | 948 | 334 | 349 | 230 |
| E2-3 | 2 | 266240 | 2 | 256 | 268 | 27 | 27 | 21 |

The 3,191 direct VMA digest checks covered 94 distinct boot-specific backing files. All 7,140 remapped VMA observations in the full sweeps matched one of those files by boot, device, inode and image name. Across the full sweeps, 6,420 of 6,600 remapped process–library observations also matched a PID and image name at one or more separate live digest checks in the same boot. The live checks and full sweeps were asynchronous. A shorter live enumeration does not prove an unmap or file change. Complete digest coverage between checks is unverified. No out-of-screen image mapping was observed. Direct file reads between checks are unverified.

| Boot | Libraries remapped | With starts ≤100 ms apart | Example closest pair | Minimum gap ms |
|---|---|---|---|---|
| E2-1 | 2 | 2 | L1253 | 4 |
| E30-1 | 28 | 20 | L1487 | 4 |
| E30-2 | 30 | 21 | L1029 | 4 |
| E2-2 | 2 | 2 | L1253 | 4 |
| E30-3 | 30 | 23 | L1056 | 4 |
| E2-3 | 2 | 2 | L1253 | 4 |

E30-1 published images for T015 and T018 but neither appeared in the six remap snapshots. Earlier mappings of those two images are unverified. The concurrency proxy compares distinct process start ticks within each library at 250 Hz. It cannot establish simultaneous publication. One visible generation per library survived all three audits. The number of producers, losing publication attempts, fallback reasons and loader-internal phase timings are unverified. No diagnostic environment was injected into services.

## Playback and sample timing

The CPU interval spans detection of MFC stream start through the last read near sink EOS. System busy core-seconds exclude idle and I/O wait. Media CPU adds user and system ticks for the same process instance. Both use 250 ticks/s. No manual service restart or failed-state reset was used.

| Boot | CPU window s | Busy core-s | Media CPU s | EOS s | X01 polls | Median gap s | Max gap s |
|---|---|---|---|---|---|---|---|
| D-1 | 622.430 | 593.588 | 97.620 | 630.315 | 129 | 5.0 | 5.02 |
| E2-1 | 622.920 | 588.820 | 88.748 | 630.304 | 129 | 5.0 | 5.05 |
| E30-1 | 622.500 | 517.064 | 88.996 | 630.393 | 129 | 5.0 | 5.02 |
| D-2 | 622.660 | 554.616 | 88.252 | 630.365 | 128 | 5.0 | 5.02 |
| E30-2 | 622.860 | 552.588 | 93.624 | 630.28 | 129 | 5.0 | 5.04 |
| E2-2 | 623.010 | 590.344 | 88.264 | 630.395 | 129 | 5.0 | 5.06 |
| D-3 | 622.640 | 563.504 | 92.160 | 630.285 | 129 | 5.0 | 5.03 |
| E30-3 | 623.360 | 549.728 | 92.700 | 630.363 | 129 | 5.0 | 5.03 |
| E2-3 | 622.730 | 564.140 | 94.796 | 630.285 | 129 | 5.0 | 5.04 |

| Metric | D | E2 | E30 | E2 − D | E30 − D |
|---|---|---|---|---|---|
| Interval s | 622.640 [622.430–622.660] | 622.920 [622.730–623.010] | 622.860 [622.500–623.360] | 0.280 | 0.220 |
| Busy core-s | 563.504 [554.616–593.588] | 588.820 [564.140–590.344] | 549.728 [517.064–552.588] | 25.316 | -13.776 |
| Media CPU s | 92.160 [88.252–97.620] | 88.748 [88.264–94.796] | 92.700 [88.996–93.624] | -3.412 | 0.540 |

The two sets of start times use uptime for idle and elapsed time from MFC STREAMON for playback. Durations cover the capture window in seconds.

| Boot | Idle 1 | Idle 2 | Idle 3 | Play 1 | Play 2 | Play 3 | Duration |
|---|---|---|---|---|---|---|---|
| D-1 | 481.89 | 530.93 | 580.94 | 60.357 | 300.367 | 600.397 | 25.37 [21.62–27.13] |
| E2-1 | 481.83 | 531.29 | 581.23 | 60.317 | 300.367 | 600.387 | 25.96 [24.68–27.42] |
| E30-1 | 481.88 | 530.93 | 580.97 | 60.351 | 300.371 | 600.401 | 26.10 [25.12–27.60] |
| D-2 | 481.74 | 531.19 | 580.87 | 60.275 | 300.315 | 600.345 | 26.40 [21.46–27.33] |
| E30-2 | 481.82 | 531.05 | 580.93 | 60.296 | 300.356 | 600.346 | 26.88 [22.28–27.84] |
| E2-2 | 482.04 | 531.34 | 581.17 | 60.333 | 300.363 | 600.373 | 26.66 [23.62–27.72] |
| D-3 | 481.95 | 530.96 | 581.0 | 60.299 | 300.339 | 600.369 | 26.82 [22.00–27.33] |
| E30-3 | 481.91 | 531.28 | 581.05 | 60.314 | 300.384 | 600.404 | 25.62 [23.61–27.53] |
| E2-3 | 482.02 | 531.24 | 581.14 | 60.311 | 300.321 | 600.371 | 26.05 [23.62–27.86] |

Each sweep read 106 [105–108] processes with mappings from 329 [322–337] PID candidates, including kernel threads and transient processes. These counts are medians and ranges over 54 sweeps. The first idle sweep targeted 480 s, followed by 530 and 580 s. Playback targets were +60, +300 and +600 s.

## Health checks

F2 was the reference before and during playback. F3 added the on-demand media unit after playback. Smaller sets passed. Every extra failure including X03 would stop the trial. The ready-to-playing column combines the ready, stable, idle, immediately before playback, playing, +60 and +300 checkpoints, all of which agreed for each boot. Post covers both checks after EOS.

| Boot | Early / F2 | Ready to playing / F2 | Post / F3 | Dumps |
|---|---|---|---|---|
| D-1 | F1 | F2 | F3 | 0 |
| E2-1 | F1 | F2 | F3 | 0 |
| E30-1 | F1 | F2 | F3 | 0 |
| D-2 | F1 | F2 | F3 | 0 |
| E30-2 | F1 | F2 | F3 | 0 |
| E2-2 | F1 | F2 | F3 | 0 |
| D-3 | F1 | F2 | F3 | 0 |
| E30-3 | F1 | F2 | F3 | 0 |
| E2-3 | F1 | F2 | F3 | 0 |

| Other checkpoint | Actual | Reference | Dumps |
|---|---|---|---|
| Stock recheck | F2 | F2 | 0 |
| Entry | F2 | F2 | 0 |
| Installed | F1 | F2 | 0 |
| Control | F2 | F2 | 0 |
| Control before | F2 | F2 | 0 |
| Control playing | F2 | F2 | 0 |
| Control post | F3 | F3 | 0 |
| Before unit installation | F3 | F3 | 0 |
| After reload | F3 | F3 | 0 |
| Rehearsal | F3 | F3 | 0 |
| Units removed | F1 | F2 | 0 |
| Stock restored | F2 | F2 | 0 |
| Final before | F2 | F2 | 0 |
| Final playing | F2 | F2 | 0 |
| Final post | F3 | F3 | 0 |
| Handoff | F3 | F3 | 0 |

Candidate control playback reached EOS after 630.313 s. Restored stock reached EOS after 630.257 s. All 11 playbacks were inside 630.3 ± 2 s. X01 was inactive at every poll. Activity between polls is unverified. No new failure, ordering cycle or dump was observed.

## S4 · Return to stock

The selection, cache files and directories, both units and enablement links, H01, V01, lists and trial directory were removed. The last token was consumed. Reload showed both units absent. Reboot cleared volatile logs and cache. All 6,987 rules matched the original set, C01 was absent and persistent policy digests matched.

The database-only downgrade succeeded. A01 returned to its original inode and digest. The approved attribute on the separate directory was checked, removed once and verified. The tool was removed. The rollback plan checked 436 added upper entries including residual setup parents. The zero-length transaction lock had unchanged inode, no active package manager and no open handle before removal.

After reboot, both original subpackages, device and inode checks on process mappings, runtime digests, relative link and performance target matched. All 314 entries matched including visible attributes and 39 paths remained absent. Both package verification outputs matched the stock baseline byte for byte. The clip, temporary tool and rescue copies were removed. The media inventory and all 84 original upper entries matched at handoff.

The device session lasted 243.35 min. The command audit recorded 15 verified identities and a maximum shell request of 446 bytes. Root was turned off, UID 5001 verified, the target disconnected and locks released. The shared transport service remained running. The USB device can be removed.

## Assessment

| Dimension | Finding | Next check |
|---|---|---|
| Function and stability risk | All nine X03 exits were successful. All 11 playbacks reached EOS with no new failure or dump. V01 runs after publication, leaving a period when a failed validation could affect already started processes. No validation failure occurred. | Review that interval and existing mappings with Route B owners before deployment. |
| Memory benefit | E2 realized 99.0% of its idle ceiling and 88.2% during playback. E30 realized 71.7% and 65.9%. Both use the same frozen idle reference. | Inspect residual private writes and foreground residency before expanding the list. |
| Performance cost | Compared with D, median initialization was 0.411 s later on E2 and 4.856 s later on E30. Median manager completion was 1.379 and 3.774 s later. Playback busy CPU moved in opposite directions across enabled states. | Record dispatch, executable startup, storage waits and process reaping separately. Use more boots and a control without either unit to estimate incremental cost. |
| Implementation effort | The trial required a static helper, two ordered units, late verification, a temporary rule, preset selection and rollback. | A product implementation still needs maintained integration, failure handling before first use and platform approval. |

The historical N2 median Q01 duration was 5.599 s. Its initialization target became active at 13.320 s and its manager finished at 114.743 s. The faster Q01 median for E30 did not translate to earlier initialization. The longest measured H01 interval was 1,717.427 ms on E30-3. The longest Q01 interval was 6.247 s on E2-2, including 2.162 s before H01 entry and 2.856 s after its final mark. Neither wall interval measures CPU demand. The cause of those gaps is unverified. The manual rehearsal was on an already running system and should not be used as a boot-time estimate.

The idle D system Pss range spanned 9,022 KiB. Playback D spanned 2,992 KiB. Those ranges, changing process counts and three observations per state limit attribution of whole-system Pss changes. The selected-page and cache accounting is the primary comparison.

## Evidence guide

The public helper and host tests are in [the helper source](../../../tools/relro_boot_helper/relro_boot_helper.c) and [the test translation unit](../../../tools/relro_boot_helper/test.c). The measurement reducer uses [the RELRO scanner](../../../tools/relro_scan/scan.py). The historical late-path measurements are in [Task 41](../task41/README.md) and the selection reference is in [Task 40](../task40/README.md).

The private evidence retains the build commands and checksums, control scripts, per-boot event and manager logs, failure sets, X03 excerpts, X01 timelines, per-sweep data, missed process mappings, mapping-link digests, calculations and restoration checks. The boot prefix runs from b01 through b09 in chronological order. The private generator rebuilds the tables from those records.
