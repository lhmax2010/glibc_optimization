# Dedicated TV allocator experiment

**All seven scored runs used MFC. Retain the product allocator default.** At +600 seconds the mean disabled-minus-stock system Pss difference was −249 KiB. System busy CPU and page faults both increased on average, and the stock and disabled ranges overlapped. [Scored run evidence](evidence/scored_playback.json)

## Reference and playback workload

TV-C uses TV-B as the allocator reference. The OS build identifiers differ, and the loader and libc SHA-256 digests match across the two TVs. The controller required the private onboard eMMC serial and device-tree TV model to match after every connection. [Binary and identity checks](evidence/registration.json)

The 1080p H.264 clip on TV-C uses MFC hardware decoding. The earlier 4K H.264 tests used DVDE. The 4K comparison comes from the playback runbook and was not repeated in this experiment. Scoring accepts either decoder when its STREAMON belongs to the active media service. The first scored run fixes the decoder for the series. The video sink must report EOS 628.3–632.3 seconds after STREAMON. [Rehearsal decoder events](evidence/decoder_qualification.json) · [Rehearsal receipt](evidence/playback.json) · [Scored run evidence](evidence/scored_playback.json)

## Rehearsal and scoring

The previous stock rehearsal used MFC with a media-service PID match and 630.251 seconds to video sink EOS. The PM accepted that rehearsal under the revised rule. The controller went directly to scored runs. [Rehearsal decoder events](evidence/decoder_qualification.json) · [Rehearsal receipt](evidence/playback.json)

| Order | Configuration | Attempt | Decoder | PID matched | STREAMON → EOS (s) | Outcome |
| ---: | --- | ---: | --- | --- | ---: | --- |
| 1 | stock | 1 | MFC | Yes | — | missed playback offset |
| 1 | stock | 2 | MFC | Yes | 630.29 | Scored |
| 2 | off | 1 | MFC | Yes | 630.27 | Scored |
| 3 | stock | 1 | MFC | Yes | 630.22 | Scored |
| 4 | off | 1 | MFC | Yes | 630.32 | Scored |
| 5 | stock | 1 | MFC | Yes | 630.29 | Scored |
| 6 | off | 1 | MFC | Yes | 630.28 | Scored |
| 7 | restored | 1 | MFC | Yes | 630.28 | Scored |

[Scored run evidence](evidence/scored_playback.json)

Sequence 1, attempt 1. The host polled the decoder log at the +60 s deadline. The sweep began at +67.68 s. The scheduler now keeps log polling deferred through the deadline until the memory sweep starts. [Scored run evidence](evidence/scored_playback.json)

## Allocator results

Each workload run used a fresh boot and the same verified clip. Idle sampling began at 480 seconds of uptime. Playback sampling was scheduled from the verified decoder STREAMON timestamp. S01–S07 are the seven systemd-managed services on the playback path. APP is the separately measured player. The disabled condition changes only the service environments. [Scored run evidence](evidence/scored_playback.json)

The primary comparison uses original runs 1, 3 and 5 and disabled runs 2, 4 and 6. Run 7 is the restoration check. Tables show the available sample count with each mean and range. A dash means no observation. System Pss is the sum across processes that supplied Pss fields. The JSON records sweep coverage, timing and per-role counts. [Scored run evidence](evidence/scored_playback.json) · [Table calculation](evidence/scored_tables.py)

System busy CPU excludes idle and I/O wait. Playback CPU and fault deltas use counter reads nearest the media-service timestamps. Per-role deltas require the same process identities at both endpoints. System counters are timestamped at the first request in each sweep. Per-role read times are interpolated from the host request brackets and device uptime. For a process that exits near EOS, its last available observation is used if it falls within eight seconds. The receipt gives actual timing offsets so these deltas can be interpreted as estimates. [Scored run evidence](evidence/scored_playback.json)

### Idle at 480 seconds of uptime

| Memory (KiB) | Stock mean [min, max] (n) | Disabled mean [min, max] (n) | Disabled − stock | Restored | Restored − stock |
| --- | ---: | ---: | ---: | ---: | ---: |
| MemAvailable | 1,113,292 [1,111,384, 1,115,780] (3) | 1,108,348 [1,103,224, 1,117,108] (3) | -4,944 | 1,114,408 | 1,116 |
| System Pss | 417,306 [415,443, 419,209] (3) | 415,169 [411,063, 417,712] (3) | -2,137 | 416,486 | -820 |
| S01 Pss | — | — | — | — | — |
| S01 Private_Dirty | — | — | — | — | — |
| S02 Pss | 2,563.67 [2,393, 2,663] (3) | 2,577.33 [2,421, 2,670] (3) | 13.67 | 2,656 | 92.33 |
| S02 Private_Dirty | 650.67 [644, 664] (3) | 652 [636, 660] (3) | 1.33 | 664 | 13.33 |
| S03 Pss | 1,031.33 [1,020, 1,039] (3) | 1,047.33 [1,039, 1,055] (3) | 16 | 1,031 | -0.33 |
| S03 Private_Dirty | 568 [564, 572] (3) | 570.67 [568, 572] (3) | 2.67 | 560 | -8 |
| S04 Pss | 861 [858, 863] (3) | 862.33 [862, 863] (3) | 1.33 | 862 | 1 |
| S04 Private_Dirty | 472 [472, 472] (3) | 472 [472, 472] (3) | 0 | 472 | 0 |
| S05 Pss | 6,578.33 [6,100, 7,004] (3) | 5,820 [5,319, 6,652] (3) | -758.33 | 5,712 | -866.33 |
| S05 Private_Dirty | 3,696 [3,184, 4,140] (3) | 2,932 [2,432, 3,780] (3) | -764 | 2,800 | -896 |
| S06 Pss | 1,990.33 [1,980, 2,001] (3) | 2,030.67 [2,029, 2,033] (3) | 40.33 | 1,992 | 1.67 |
| S06 Private_Dirty | 1,541.33 [1,532, 1,552] (3) | 1,581.33 [1,580, 1,584] (3) | 40 | 1,544 | 2.67 |
| S07 Pss | 798.67 [797, 801] (3) | 798.33 [793, 805] (3) | -0.33 | 797 | -1.67 |
| S07 Private_Dirty | 518.67 [516, 520] (3) | 520 [516, 524] (3) | 1.33 | 520 | 1.33 |
| APP Pss | — | — | — | — | — |
| APP Private_Dirty | — | — | — | — | — |

### STREAMON +60 seconds

| Memory (KiB) | Stock mean [min, max] (n) | Disabled mean [min, max] (n) | Disabled − stock | Restored | Restored − stock |
| --- | ---: | ---: | ---: | ---: | ---: |
| MemAvailable | 1,055,894.67 [1,052,516, 1,057,588] (3) | 1,057,056 [1,055,064, 1,059,064] (3) | 1,161.33 | 1,055,576 | -318.67 |
| System Pss | 468,498 [466,782, 470,096] (3) | 468,297.33 [467,759, 469,165] (3) | -200.67 | 467,838 | -660 |
| S01 Pss | 35,644.67 [35,627, 35,670] (3) | 35,638.33 [35,626, 35,649] (3) | -6.33 | 35,655 | 10.33 |
| S01 Private_Dirty | 28,986.67 [28,968, 29,012] (3) | 28,980 [28,968, 28,992] (3) | -6.67 | 28,996 | 9.33 |
| S02 Pss | 2,548.33 [2,378, 2,648] (3) | 2,561.67 [2,405, 2,654] (3) | 13.33 | 2,641 | 92.67 |
| S02 Private_Dirty | 650.67 [644, 664] (3) | 652 [636, 660] (3) | 1.33 | 664 | 13.33 |
| S03 Pss | 1,308.67 [1,307, 1,311] (3) | 1,311.33 [1,307, 1,315] (3) | 2.67 | 1,307 | -1.67 |
| S03 Private_Dirty | 708 [708, 708] (3) | 710.67 [704, 716] (3) | 2.67 | 704 | -4 |
| S04 Pss | 1,183.67 [1,181, 1,185] (3) | 1,201 [1,201, 1,201] (3) | 17.33 | 1,181 | -2.67 |
| S04 Private_Dirty | 666.67 [664, 668] (3) | 684 [684, 684] (3) | 17.33 | 664 | -2.67 |
| S05 Pss | 7,647.33 [7,299, 7,956] (3) | 7,135.67 [6,775, 7,740] (3) | -511.67 | 7,023 | -624.33 |
| S05 Private_Dirty | 4,522.67 [4,156, 4,844] (3) | 3,902.67 [3,476, 4,612] (3) | -620 | 3,788 | -734.67 |
| S06 Pss | 2,015 [2,008, 2,024] (3) | 2,056.67 [2,056, 2,057] (3) | 41.67 | 2,012 | -3 |
| S06 Private_Dirty | 1,554.67 [1,548, 1,564] (3) | 1,596 [1,596, 1,596] (3) | 41.33 | 1,552 | -2.67 |
| S07 Pss | 794.33 [793, 797] (3) | 794 [789, 801] (3) | -0.33 | 793 | -1.33 |
| S07 Private_Dirty | 518.67 [516, 520] (3) | 520 [516, 524] (3) | 1.33 | 520 | 1.33 |
| APP Pss | 22,684.33 [22,670, 22,695] (3) | 23,592.33 [22,684, 25,376] (3) | 908 | 22,685 | 0.67 |
| APP Private_Dirty | 13,308 [13,288, 13,328] (3) | 13,321.33 [13,312, 13,332] (3) | 13.33 | 13,296 | -12 |

### STREAMON +300 seconds

| Memory (KiB) | Stock mean [min, max] (n) | Disabled mean [min, max] (n) | Disabled − stock | Restored | Restored − stock |
| --- | ---: | ---: | ---: | ---: | ---: |
| MemAvailable | 1,066,157.33 [1,062,560, 1,068,052] (3) | 1,068,466.67 [1,067,556, 1,069,128] (3) | 2,309.33 | 1,060,300 | -5,857.33 |
| System Pss | 467,279.67 [465,552, 469,243] (3) | 467,046.33 [466,457, 468,011] (3) | -233.33 | 466,193 | -1,086.67 |
| S01 Pss | 35,349 [35,297, 35,410] (3) | 35,384.67 [35,316, 35,456] (3) | 35.67 | 35,401 | 52 |
| S01 Private_Dirty | 28,688 [28,636, 28,748] (3) | 28,724 [28,656, 28,796] (3) | 36 | 28,740 | 52 |
| S02 Pss | 2,549 [2,379, 2,648] (3) | 2,562.33 [2,406, 2,655] (3) | 13.33 | 2,641 | 92 |
| S02 Private_Dirty | 650.67 [644, 664] (3) | 652 [636, 660] (3) | 1.33 | 664 | 13.33 |
| S03 Pss | 1,309.33 [1,308, 1,312] (3) | 1,312 [1,308, 1,316] (3) | 2.67 | 1,308 | -1.33 |
| S03 Private_Dirty | 708 [708, 708] (3) | 710.67 [704, 716] (3) | 2.67 | 704 | -4 |
| S04 Pss | 1,184 [1,181, 1,186] (3) | 1,201.33 [1,201, 1,202] (3) | 17.33 | 1,181 | -3 |
| S04 Private_Dirty | 666.67 [664, 668] (3) | 684 [684, 684] (3) | 17.33 | 664 | -2.67 |
| S05 Pss | 7,631.67 [7,285, 7,938] (3) | 7,108 [6,744, 7,714] (3) | -523.67 | 7,001 | -630.67 |
| S05 Private_Dirty | 4,544 [4,176, 4,864] (3) | 3,910.67 [3,484, 4,620] (3) | -633.33 | 3,804 | -740 |
| S06 Pss | 2,016 [2,009, 2,025] (3) | 2,057.33 [2,057, 2,058] (3) | 41.33 | 2,012 | -4 |
| S06 Private_Dirty | 1,554.67 [1,548, 1,564] (3) | 1,596 [1,596, 1,596] (3) | 41.33 | 1,552 | -2.67 |
| S07 Pss | 794.33 [793, 797] (3) | 794.33 [789, 801] (3) | 0 | 793 | -1.33 |
| S07 Private_Dirty | 518.67 [516, 520] (3) | 520 [516, 524] (3) | 1.33 | 520 | 1.33 |
| APP Pss | 22,593.67 [22,454, 22,670] (3) | 23,349 [22,458, 25,126] (3) | 755.33 | 22,429 | -164.67 |
| APP Private_Dirty | 13,300 [13,284, 13,316] (3) | 13,298.67 [13,288, 13,308] (3) | -1.33 | 13,292 | -8 |

### STREAMON +600 seconds

| Memory (KiB) | Stock mean [min, max] (n) | Disabled mean [min, max] (n) | Disabled − stock | Restored | Restored − stock |
| --- | ---: | ---: | ---: | ---: | ---: |
| MemAvailable | 1,072,194.67 [1,069,984, 1,073,728] (3) | 1,073,425.33 [1,072,476, 1,074,128] (3) | 1,230.67 | 1,071,284 | -910.67 |
| System Pss | 467,430.67 [465,979, 469,149] (3) | 467,181.33 [466,558, 468,339] (3) | -249.33 | 466,060 | -1,370.67 |
| S01 Pss | 35,343.67 [35,288, 35,389] (3) | 35,356.67 [35,308, 35,412] (3) | 13 | 35,385 | 41.33 |
| S01 Private_Dirty | 28,682.67 [28,628, 28,728] (3) | 28,696 [28,648, 28,752] (3) | 13.33 | 28,724 | 41.33 |
| S02 Pss | 2,549 [2,379, 2,648] (3) | 2,562.33 [2,406, 2,655] (3) | 13.33 | 2,641 | 92 |
| S02 Private_Dirty | 650.67 [644, 664] (3) | 652 [636, 660] (3) | 1.33 | 664 | 13.33 |
| S03 Pss | 1,309.33 [1,308, 1,312] (3) | 1,312 [1,308, 1,316] (3) | 2.67 | 1,308 | -1.33 |
| S03 Private_Dirty | 708 [708, 708] (3) | 710.67 [704, 716] (3) | 2.67 | 704 | -4 |
| S04 Pss | 1,184 [1,181, 1,186] (3) | 1,201.33 [1,201, 1,202] (3) | 17.33 | 1,181 | -3 |
| S04 Private_Dirty | 666.67 [664, 668] (3) | 684 [684, 684] (3) | 17.33 | 664 | -2.67 |
| S05 Pss | 7,633 [7,293, 7,934] (3) | 7,108 [6,744, 7,714] (3) | -525 | 7,009 | -624 |
| S05 Private_Dirty | 4,545.33 [4,184, 4,860] (3) | 3,910.67 [3,484, 4,620] (3) | -634.67 | 3,812 | -733.33 |
| S06 Pss | 2,016 [2,009, 2,025] (3) | 2,057.33 [2,057, 2,058] (3) | 41.33 | 2,012 | -4 |
| S06 Private_Dirty | 1,554.67 [1,548, 1,564] (3) | 1,596 [1,596, 1,596] (3) | 41.33 | 1,552 | -2.67 |
| S07 Pss | 794.33 [793, 797] (3) | 794.33 [789, 801] (3) | 0 | 793 | -1.33 |
| S07 Private_Dirty | 518.67 [516, 520] (3) | 520 [516, 524] (3) | 1.33 | 520 | 1.33 |
| APP Pss | 22,532.33 [22,390, 22,610] (3) | 23,287.33 [22,395, 25,052] (3) | 755 | 22,349 | -183.33 |
| APP Private_Dirty | 13,238.67 [13,224, 13,252] (3) | 13,242.67 [13,228, 13,252] (3) | 4 | 13,212 | -26.67 |

### Playback CPU and faults

| Counter | Stock mean [min, max] (n) | Disabled mean [min, max] (n) | Disabled − stock | Restored | Restored − stock |
| --- | ---: | ---: | ---: | ---: | ---: |
| System busy CPU (s) | 429.31 [356.1, 493.3] (3) | 464.32 [338.21, 645.98] (3) | 35 | 494.75 | 65.43 |
| System total CPU (s) | 2,305.64 [2,235.06, 2,366.6] (3) | 2,350.3 [2,201.96, 2,557.21] (3) | 44.66 | 2,367.64 | 62 |
| System faults/s | 3,368.87 [3,336.56, 3,430.18] (3) | 3,402.2 [3,339.74, 3,455.94] (3) | 33.34 | 3,414.88 | 46.02 |
| System major faults/s | 1.71 [1.66, 1.76] (3) | 1.73 [1.67, 1.81] (3) | 0.02 | 1.71 | 0 |
| S01 CPU (s) | 93.8 [88.83, 97.09] (3) | 90.29 [87.3, 92.56] (3) | -3.5 | 90.37 | -3.43 |
| S01 minor faults | 667,094.67 [666,692, 667,381] (3) | 704,933.67 [682,929, 719,242] (3) | 37,839 | 681,815 | 14,720.33 |
| S02 CPU (s) | 0.12 [0.12, 0.12] (3) | 0.15 [0.13, 0.18] (3) | 0.02 | 0.12 | 0 |
| S02 minor faults | 433 [405, 468] (3) | 435.67 [413, 466] (3) | 2.67 | 417 | -16 |
| S03 CPU (s) | 0.05 [0.05, 0.06] (3) | 0.05 [0.05, 0.06] (3) | 0 | 0.05 | 0 |
| S03 minor faults | 114.67 [112, 116] (3) | 121.67 [118, 127] (3) | 7 | 114 | -0.67 |
| S04 CPU (s) | 0.01 [0, 0.02] (3) | 0.01 [0.01, 0.02] (3) | 0 | 0.01 | 0 |
| S04 minor faults | 61 [55, 68] (3) | 59.33 [55, 63] (3) | -1.67 | 59 | -2 |
| S05 CPU (s) | 32.11 [31.44, 32.66] (3) | 31.99 [31.56, 32.37] (3) | -0.12 | 30.58 | -1.53 |
| S05 minor faults | 325.67 [256, 375] (3) | 213.33 [157, 301] (3) | -112.33 | 238 | -87.67 |
| S06 CPU (s) | 0.27 [0.26, 0.28] (3) | 0.26 [0.24, 0.28] (3) | -0.01 | 0.25 | -0.02 |
| S06 minor faults | 232.33 [217, 252] (3) | 210.33 [207, 215] (3) | -22 | 227 | -5.33 |
| S07 CPU (s) | 0 [0, 0.01] (3) | 0.01 [0, 0.01] (3) | 0 | 0 | 0 |
| S07 minor faults | 20.67 [20, 21] (3) | 25.33 [19, 36] (3) | 4.67 | 20 | -0.67 |
| APP CPU (s) | 30.03 [29.59, 30.49] (3) | 29.72 [29.44, 30] (2) | -0.31 | 29.47 | -0.56 |
| APP minor faults | 5,280 [3,295, 6,291] (3) | 5,080 [3,656, 6,504] (2) | -200 | 5,610 | 330 |

In sequence 2, the first disabled boot, APP’s last matching counter read was 28.452 seconds before EOS. Its partial interval recorded 28.308 CPU seconds and 2,989 minor faults. The APP disabled means therefore use two complete endpoint estimates. All seven configured roles contributed all three repeats in each condition. [Scored run evidence](evidence/scored_playback.json)

## Interpretation

At +600 seconds, system Pss decreased by 249.33 KiB and MemAvailable increased by 1,230.67 KiB with eager release disabled. Over playback, system busy CPU time increased by 35 CPU seconds and the fault rate increased by 33.34 faults/s. [Scored run evidence](evidence/scored_playback.json)

Restored minus the initial stock mean was -1,370.67 KiB for +600-second system Pss, 65.43 CPU seconds for busy CPU and 46.02 faults/s. [Scored run evidence](evidence/scored_playback.json)

The three adjacent disabled-minus-stock differences in +600-second system Pss were 579, -810, -517 KiB. [Scored run evidence](evidence/scored_playback.json)

Across the configured service roles, +600-second Private_Dirty decreased by 557.33 KiB. APP was outside the configuration change. [Scored run evidence](evidence/scored_playback.json)

S01 used 3.50 fewer CPU seconds on average with eager release disabled, but its mean minor-fault count rose by 37,839. At system level, the restoration differences in Pss, busy CPU and fault rate were larger in magnitude than the disabled-minus-stock differences. This experiment gives no repeatable system-level benefit that would justify disabling eager release across these services. Longer sessions would be needed to assess a service-specific policy. [Scored run evidence](evidence/scored_playback.json)

## Device recovery

The controller verified that all trial drop-ins were absent, the original unit-file SHA-256 values matched the backups, and the live service environments matched stock on the restoration boot. It removed the test clip and confirmed its absence, verified ordinary UID 5001, and disconnected from TV-C. [Scored run evidence](evidence/scored_playback.json)
