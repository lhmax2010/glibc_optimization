# Budgeted eager page release on armv7l

This is a functional re-implementation of the product’s eager page release on public Tizen glibc (tizen_base d560c22). The measurements below are from the RPi4 reference system.

**Product hypothesis.** Test mode 5 with a 1 MiB per-arena budget first. It retained 93.6% of mode 1’s W1 valley RSS reduction. It recovered 23.3%, 26.8% and 39.9% of the added CPU cost per operation on W2, W3 and W4. Both budgets left most of the CPU and minor-fault penalty in every workload. The 256 KiB budget is the tighter first-valley memory option: it kept 98.9% of the saving, with smaller throughput gains in churn. The product comparison remains open because the TV window was closed. [Product checks](../task8/product_checks.md)

## Measurement

GBS built and packaged the reference armv7l runtime with four make jobs. Before board access, an emulated armv7l test verified the contents of 1,200 allocations across 64 replacement slots with budgets of 0 B, 256 KiB, 1 MiB and the maximum 32-bit value. Walk counts were 1,151, 280, 88 and 0 respectively. A separate W4 smoke run checked distribution weights, slot count, full touch and RSS sampling. The exclusive shared-host lock covered the board session after build and host preparation completed. The ELF dependency listing selected the scratch libc through the explicit patched loader. The loader listed eager_release defaults of mode 0 and budget 1 MiB. The Task 5 lazy-free extension is absent. The treatment used a 1 MiB mmap threshold and a 256 MiB automatic trim threshold in every launch. In the experimental patch, `glibc.malloc.eager_release` selects the arm and `glibc.malloc.eager_release_budget` is in bytes. Explicit-loader invocations enabled `EAGER_RELEASE_STATS=1` and `ALLOC_BENCH_RUN_STATS=1`.

W1 used two release/refill cycles with 384 fully touched 64 KiB slots, 50% interleaved release, and 0.3 s valley delays. Its throughput counts 576 fills and 384 frees over whole-process elapsed time. W2/W3 used one/four workers and 64 live slots per worker. Sizes were uniform over 8 KiB increments through 256 KiB. W4 used one worker, 2,124 slots, and a 90:10 request mix. Small requests were uniform over 16-byte increments through 1,024 B, large requests over 4 KiB increments through 64 KiB. The expected full-set payload was 8.00 MiB. Churn used random slot replacement, full touch, seed 71, 20 measured seconds, with a one-second warmup for W4 to fill the live set and zero warmup for W2/W3. Churn throughput counts completed replacement allocations in the measured interval.

All 81 launches completed successfully in one 18 min 58 s board session. All 54 churn trials supplied 20 successful RSS samples. Both CPU time and minor faults below cover the whole process. The scratch-directory removal check passed and the pre-existing connection was preserved. No packages were installed or system settings changed. There were three repetitions of each arm and a separate W1 trim series. The six-arm order was cyclically shifted by workload and by two more positions per repetition. Restricting that sequence to the three trim arms yielded 5/1 MiB–0–1, 0–1–5/1 MiB and 5/1 MiB–0–1. The first and third trim orders coincide. Entries below show the median [min–max] across independent processes. Whole-run counts include setup, any warmup and teardown. The comparison also normalizes them by completed operations. Exit counters and both valley samples use smaps_rollup. The churn mean RSS uses one evenly spaced smaps_rollup sample per second at the midpoint of each interval. The W1 headline uses the first pre-trim valley. [Exit counters, line 1472](../../../tools/alloc_bench/alloc_bench.c#L1472) · [W4 weights, line 1045](../../../tools/alloc_bench/alloc_bench.c#L1045) · [RSS collection, line 2326](../../../tools/alloc_bench/alloc_bench.c#L2326)

## Footprint and throughput

| Work | Arm | Op/s | Minor faults | Valley or mean RSS (KiB) | Elapsed (s) | CPU (s) |
| --- | --- | --- | --- | --- | --- | --- |
| W1 | 0 | 1,322 [1,318–1,330] | 6,715 [6,706–6,717] | 25,568 [25,568–25,568] | 0.726 [0.722–0.728] | 0.132 [0.130–0.136] |
| W1 | 1 | 1,269 [1,267–1,272] | 9,632 [9,626–9,635] | 14,044 [14,044–14,044] | 0.757 [0.754–0.757] | 0.164 [0.162–0.165] |
| W1 | 2 | 1,285 [1,285–1,292] | 9,633 [9,627–9,633] | 25,572 [25,572–25,572] | 0.747 [0.743–0.747] | 0.155 [0.150–0.155] |
| W1 | 4 | 1,272 [1,267–1,273] | 9,637 [9,632–9,637] | 14,052 [14,052–14,052] | 0.755 [0.754–0.758] | 0.162 [0.162–0.163] |
| W1 | 5 / 256 KiB | 1,268 [1,268–1,280] | 9,587 [9,586–9,588] | 14,172 [14,168–14,172] | 0.757 [0.750–0.757] | 0.165 [0.157–0.165] |
| W1 | 5 / 1 MiB | 1,272 [1,268–1,275] | 9,427 [9,426–9,427] | 14,776 [14,776–14,776] | 0.755 [0.753–0.757] | 0.163 [0.161–0.165] |
| W2 | 0 | 22,264 [22,252–22,284] | 116,671 [116,671–116,671] | 14,513 [14,482–14,568] | 20.213 [20.210–20.213] | 20.240 [20.236–20.268] |
| W2 | 1 | 2,657 [2,634–2,673] | 1,739,459 [1,724,116–1,750,495] | 9,339 [9,337–9,340] | 20.213 [20.212–20.214] | 20.269 [20.256–20.270] |
| W2 | 2 | 5,353 [5,295–5,356] | 3,510,079 [3,471,025–3,511,658] | 13,478 [13,430–13,508] | 20.215 [20.214–20.216] | 20.378 [20.365–20.380] |
| W2 | 4 | 2,648 [2,622–2,661] | 1,732,997 [1,716,293–1,742,248] | 9,275 [9,144–9,393] | 20.214 [20.213–20.214] | 20.261 [20.260–20.284] |
| W2 | 5 / 256 KiB | 2,807 [2,773–2,809] | 1,715,903 [1,694,204–1,717,328] | 9,497 [9,380–9,687] | 20.213 [20.212–20.214] | 20.272 [20.260–20.289] |
| W2 | 5 / 1 MiB | 3,342 [3,321–3,383] | 1,647,474 [1,636,591–1,667,436] | 9,809 [9,719–9,886] | 20.213 [20.213–20.214] | 20.268 [20.248–20.270] |
| W3 | 0 | 22,014 [20,532–22,063] | 127,540 [121,242–128,599] | 49,062 [48,793–49,100] | 20.234 [20.234–20.235] | 78.798 [78.795–78.836] |
| W3 | 1 | 6,629 [6,621–6,739] | 4,337,284 [4,332,306–4,409,448] | 35,705 [35,331–36,008] | 20.230 [20.230–20.234] | 79.003 [78.977–79.022] |
| W3 | 2 | 8,955 [8,887–8,961] | 5,859,639 [5,815,827–5,863,730] | 48,690 [48,415–48,698] | 20.240 [20.231–20.240] | 78.652 [78.432–78.707] |
| W3 | 4 | 6,650 [6,628–6,721] | 4,351,068 [4,337,009–4,397,703] | 35,791 [35,745–35,881] | 20.229 [20.226–20.229] | 78.862 [78.777–78.996] |
| W3 | 5 / 256 KiB | 7,092 [6,976–7,114] | 4,338,863 [4,267,718–4,352,695] | 35,826 [35,619–36,243] | 20.229 [20.227–20.230] | 79.023 [78.950–79.049] |
| W3 | 5 / 1 MiB | 8,155 [8,129–8,345] | 4,030,963 [4,017,335–4,125,648] | 36,499 [36,315–36,875] | 20.227 [20.223–20.230] | 78.929 [78.871–78.955] |
| W4 | 0 | 350,826 [350,228–351,616] | 5,965 [5,292–6,014] | 12,007 [11,978–12,162] | 21.216 [21.215–21.216] | 21.344 [21.336–21.351] |
| W4 | 1 | 86,101 [84,664–86,314] | 1,408,909 [1,387,764–1,409,259] | 9,675 [9,607–9,756] | 21.225 [21.218–21.225] | 21.280 [21.280–21.308] |
| W4 | 2 | 149,110 [147,523–149,722] | 2,442,733 [2,416,292–2,451,873] | 12,005 [12,002–12,078] | 21.224 [21.224–21.225] | 21.390 [21.373–21.423] |
| W4 | 4 | 86,163 [85,821–86,243] | 1,411,584 [1,404,376–1,411,781] | 9,520 [9,519–9,628] | 21.224 [21.224–21.225] | 21.299 [21.283–21.333] |
| W4 | 5 / 256 KiB | 95,794 [95,617–96,624] | 1,277,086 [1,277,085–1,287,674] | 9,723 [9,604–9,787] | 21.231 [21.222–21.234] | 21.334 [21.315–21.360] |
| W4 | 5 / 1 MiB | 123,414 [123,409–124,436] | 1,140,374 [1,140,196–1,147,175] | 9,690 [9,521–9,853] | 21.226 [21.224–21.228] | 21.319 [21.316–21.337] |
| W1 + trim | 0 | 1,245 [1,231–1,258] | 9,586 [9,585–9,587] | 25,568 [25,568–25,568] | 0.771 [0.763–0.780] | 0.180 [0.169–0.187] |
| W1 + trim | 1 | 1,240 [1,239–1,242] | 9,640 [9,639–9,641] | 14,044 [14,044–14,044] | 0.774 [0.773–0.775] | 0.181 [0.180–0.181] |
| W1 + trim | 5 / 1 MiB | 1,238 [1,229–1,262] | 9,612 [9,612–9,613] | 14,776 [14,776–14,776] | 0.776 [0.760–0.781] | 0.184 [0.167–0.186] |

## Advice, walks and exit memory

| Work | Arm | Calls | Requested bytes | Walks | Walk time (ms) | Exit RSS (KiB) | Exit Private_Dirty (KiB) | Exit LazyFree (KiB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W1 | 0 | 0 [0–0] | 0 [0–0] | 0 [0–0] | 0.00 [0.00–0.00] | 1,896 [1,896–1,896] | 1,132 [1,132–1,856] | 0 [0–0] |
| W1 | 1 | 617 [617–617] | 139,984,896 [139,984,896–139,984,896] | 0 [0–0] | 0.00 [0.00–0.00] | 892 [892–892] | 128 [128–128] | 0 [0–0] |
| W1 | 2 | 617 [617–617] | 139,984,896 [139,984,896–139,984,896] | 0 [0–0] | 0.00 [0.00–0.00] | 1,896 [1,896–1,896] | 128 [128–128] | 980 [980–980] |
| W1 | 4 | 615 [615–615] | 37,179,392 [37,179,392–37,179,392] | 0 [0–0] | 0.00 [0.00–0.00] | 900 [900–900] | 136 [136–136] | 0 [0–0] |
| W1 | 5 / 256 KiB | 588 [588–588] | 36,921,344 [36,921,344–36,921,344] | 256 [256–256] | 19.48 [17.85–19.58] | 928 [924–928] | 164 [160–164] | 0 [0–0] |
| W1 | 5 / 1 MiB | 566 [566–566] | 36,253,696 [36,253,696–36,253,696] | 102 [102–102] | 16.03 [15.88–16.15] | 932 [932–932] | 168 [168–168] | 0 [0–0] |
| W2 | 0 | 0 [0–0] | 0 [0–0] | 0 [0–0] | 0.00 [0.00–0.00] | 4,780 [4,780–4,780] | 4,028 [4,028–4,028] | 0 [0–0] |
| W2 | 1 | 53,358 [52,898–53,671] | 10,203,475,968 [10,116,333,568–10,269,249,536] | 0 [0–0] | 0.00 [0.00–0.00] | 900 [900–900] | 148 [148–308] | 0 [0–0] |
| W2 | 2 | 107,498 [106,340–107,548] | 20,561,723,392 [20,347,564,032–20,574,298,112] | 0 [0–0] | 0.00 [0.00–0.00] | 3,972 [3,972–3,972] | 148 [148–308] | 3,072 [3,072–3,072] |
| W2 | 4 | 53,246 [52,725–53,509] | 7,120,297,984 [7,051,878,400–7,158,382,592] | 0 [0–0] | 0.00 [0.00–0.00] | 904 [900–904] | 152 [148–152] | 0 [0–0] |
| W2 | 5 / 256 KiB | 53,957 [53,301–54,004] | 7,052,795,904 [6,963,580,928–7,058,632,704] | 25,691 [25,368–25,715] | 1,698.04 [1,689.53–1,712.10] | 904 [904–904] | 152 [152–152] | 0 [0–0] |
| W2 | 5 / 1 MiB | 57,256 [56,891–57,978] | 6,764,232,704 [6,718,828,544–6,846,222,336] | 10,688 [10,618–10,815] | 1,556.30 [1,538.40–1,569.59] | 904 [904–904] | 152 [152–152] | 0 [0–0] |
| W3 | 0 | 0 [0–0] | 0 [0–0] | 0 [0–0] | 0.00 [0.00–0.00] | 8,164 [7,932–8,452] | 7,412 [7,180–7,700] | 0 [0–0] |
| W3 | 1 | 133,081 [132,979–135,267] | 25,819,828,224 [25,772,367,872–26,273,779,712] | 0 [0–0] | 0.00 [0.00–0.00] | 936 [936–936] | 184 [184–184] | 0 [0–0] |
| W3 | 2 | 179,747 [178,354–179,825] | 34,707,337,216 [34,563,424,256–34,777,227,264] | 0 [0–0] | 0.00 [0.00–0.00] | 8,076 [7,860–8,148] | 184 [184–188] | 7,140 [6,920–7,212] |
| W3 | 4 | 133,787 [133,359–135,213] | 17,877,659,648 [17,820,246,016–18,068,570,112] | 0 [0–0] | 0.00 [0.00–0.00] | 944 [944–944] | 192 [192–192] | 0 [0–0] |
| W3 | 5 / 256 KiB | 136,632 [134,370–136,915] | 17,835,020,288 [17,541,009,408–17,883,820,032] | 64,887 [63,807–65,113] | 6,119.30 [6,107.53–6,135.15] | 948 [944–948] | 196 [192–196] | 0 [0–0] |
| W3 | 5 / 1 MiB | 139,738 [139,290–143,037] | 16,547,983,360 [16,493,162,496–16,936,783,872] | 26,028 [25,939–26,619] | 5,316.59 [5,261.85–5,410.66] | 944 [944–944] | 192 [192–192] | 0 [0–0] |
| W4 | 0 | 0 [0–0] | 0 [0–0] | 0 [0–0] | 0.00 [0.00–0.00] | 1,912 [1,912–1,916] | 1,160 [1,160–1,164] | 0 [0–0] |
| W4 | 1 | 198,325 [194,791–198,621] | 7,709,532,160 [7,557,746,688–7,714,377,728] | 0 [0–0] | 0.00 [0.00–0.00] | 896 [896–896] | 144 [144–144] | 0 [0–0] |
| W4 | 2 | 342,594 [339,341–343,339] | 13,301,899,264 [13,025,693,696–13,330,657,280] | 0 [0–0] | 0.00 [0.00–0.00] | 1,912 [1,912–1,916] | 144 [144–148] | 1,012 [1,012–1,016] |
| W4 | 4 | 177,891 [177,196–178,052] | 5,780,049,920 [5,750,341,632–5,780,676,608] | 0 [0–0] | 0.00 [0.00–0.00] | 900 [900–900] | 148 [148–148] | 0 [0–0] |
| W4 | 5 / 256 KiB | 164,182 [164,013–165,128] | 5,229,780,992 [5,229,670,400–5,273,264,128] | 27,956 [27,913–28,117] | 2,924.23 [2,905.42–2,938.88] | 900 [900–900] | 148 [148–148] | 0 [0–0] |
| W4 | 5 / 1 MiB | 153,578 [153,072–154,350] | 4,669,460,480 [4,668,563,456–4,697,546,752] | 10,074 [10,036–10,189] | 2,309.04 [2,302.04–2,315.09] | 904 [900–904] | 152 [148–152] | 0 [0–0] |
| W1 + trim | 0 | 0 [0–0] | 0 [0–0] | 0 [0–0] | 0.00 [0.00–0.00] | 1,476 [1,476–1,476] | 712 [712–712] | 0 [0–0] |
| W1 + trim | 1 | 625 [625–625] | 141,803,520 [141,803,520–141,803,520] | 0 [0–0] | 0.00 [0.00–0.00] | 892 [892–892] | 128 [128–128] | 0 [0–0] |
| W1 + trim | 5 / 1 MiB | 568 [567–568] | 36,302,848 [36,294,656–36,302,848] | 103 [102–103] | 16.12 [15.26–16.20] | 932 [932–936] | 168 [168–172] | 0 [0–0] |

## W1 pre-trim valleys

| Arm | Cycle 1 RSS / PD / LazyFree (KiB) | Cycle 2 RSS / PD / LazyFree (KiB) |
| --- | --- | --- |
| W1 0 | 25,568 [25,568–25,568] / 24,848 [24,848–25,528] / 0 [0–0] | 25,572 [25,572–25,572] / 24,848 [24,848–25,532] / 0 [0–0] |
| W1 1 | 14,044 [14,044–14,044] / 13,320 [13,320–14,004] / 0 [0–0] | 14,048 [14,048–14,048] / 13,320 [13,320–14,008] / 0 [0–0] |
| W1 2 | 25,572 [25,572–25,572] / 13,320 [13,320–13,320] / 11,468 [11,468–11,468] | 25,576 [25,576–25,576] / 13,320 [13,320–13,320] / 11,528 [11,528–11,528] |
| W1 4 | 14,052 [14,052–14,052] / 13,328 [13,328–13,328] / 0 [0–0] | 14,056 [14,056–14,056] / 13,328 [13,328–13,328] / 0 [0–0] |
| W1 5 / 256 KiB | 14,172 [14,168–14,172] / 13,448 [13,444–13,448] / 0 [0–0] | 14,296 [14,292–14,296] / 13,568 [13,564–13,568] / 0 [0–0] |
| W1 5 / 1 MiB | 14,776 [14,776–14,776] / 14,052 [14,052–14,052] / 0 [0–0] | 14,420 [14,420–14,420] / 13,692 [13,692–13,692] / 0 [0–0] |
| W1 + trim 0 | 25,568 [25,568–25,568] / 24,848 [24,848–24,848] / 0 [0–0] | 25,576 [25,576–25,576] / 24,848 [24,848–24,848] / 0 [0–0] |
| W1 + trim 1 | 14,044 [14,044–14,044] / 13,320 [13,320–13,320] / 0 [0–0] | 14,048 [14,048–14,048] / 13,320 [13,320–13,320] / 0 [0–0] |
| W1 + trim 5 / 1 MiB | 14,776 [14,776–14,776] / 14,052 [14,052–14,052] / 0 [0–0] | 14,420 [14,416–14,420] / 13,692 [13,688–13,692] / 0 [0–0] |

## Budget and cost comparison

Mode 1 advises every consolidated chunk with whole interior pages using MADV_DONTNEED. Mode 2 uses MADV_FREE. Mode 4 skips pages marked as successfully advised in the arm32 bitmap. Mode 5 invalidates the newly freed extent in the bitmap and charges the interior bytes of the consolidated chunk to its arena. If the next charge would exceed the budget, the allocator walks that arena’s unsorted bin, regular bins and top chunk under the arena lock. It advises unmarked page runs, then resets the charge. Repeated merges can charge an address repeatedly. The counter measures accumulated release opportunities. The debug timer covers the walk itself, including advice. [Arena budget comparison and reset, line 184](../../../patches/eager_release/0001-eager-release-variants.patch#L184)

| Work | Mode 1 CPU µs/op vs off | Mode 1 faults/1k ops vs off | CPU penalty removed by 256 KiB / 1 MiB | Fault penalty removed by 256 KiB / 1 MiB |
| --- | --- | --- | --- | --- |
| W1 | 171.10 vs 137.14 (+33.95, +24.8%) | 10033.33 vs 6994.79 (+3038.54, +43.4%) | -0.9% / 5.2% | 1.5% / 7.0% |
| W2 | 381.40 vs 45.47 (+335.93, +738.8%) | 32731.67 vs 262.01 (+32469.66, +12392.7%) | 6.0% / 23.3% | 6.7% / 24.9% |
| W3 | 595.69 vs 178.96 (+416.73, +232.9%) | 32713.95 vs 292.08 (+32421.87, +11100.2%) | 9.2% / 26.8% | 6.6% / 24.7% |
| W4 | 12.36 vs 3.04 (+9.32, +306.2%) | 818.17 vs 0.85 (+817.32, +95976.4%) | 13.0% / 39.9% | 18.6% / 43.6% |

Fractions are based on median per-trial ratios. Negative recovery means additional cost. The memory fraction below compares first-valley RSS with the mode-0 to mode-1 decrease.

- 5 / 256 KiB retained 98.9% of the mode-1 valley reduction (14,172 KiB versus 14,044 KiB for mode 1 and 25,568 KiB for off).
- 5 / 1 MiB retained 93.6% of the mode-1 valley reduction (14,776 KiB versus 14,044 KiB for mode 1 and 25,568 KiB for off).

The clean repeat confirms the W2 cost. Off and mode 1 used about 20.2 CPU seconds in their fixed-duration runs, but throughput fell from 22,264 to 2,657 op/s. CPU per measured operation rose from 45.47 to 381.40 µs, while faults rose from 262 to 32,732 per 1,000 operations. Mode 5 with 1 MiB reached 3,342 op/s and averaged 9,809 KiB RSS, compared with 9,339 KiB for mode 1. On W4 the same budget reached 123,414 versus 86,101 op/s, with mean RSS medians within 16 KiB. The fixed-duration raw fault count reflects both work completed and faults per operation.

## Incremental valley trim

RSS drop measures RSS immediately before minus RSS immediately after malloc_trim(0). Only the trim call is timed.

| Arm | Cycle 1 RSS drop (KiB) | Cycle 1 trim (ms) | Cycle 2 RSS drop (KiB) | Cycle 2 trim (ms) |
| --- | --- | --- | --- | --- |
| 0 | 11,460 [11,460–11,460] | 3.931 [3.378–4.112] | 11,464 [11,464–11,464] | 6.167 [4.791–6.743] |
| 1 | 0 [0–0] | 0.639 [0.632–0.642] | 0 [0–0] | 0.815 [0.644–0.870] |
| 5 / 1 MiB | 724 [724–724] | 0.783 [0.678–0.840] | 360 [360–368] | 0.983 [0.675–1.089] |

Mode 1 left zero additional measurable RSS to release at either valley in all three trim runs. With the 1 MiB budget, explicit trim still released a median of 724 KiB at the first valley and 360 KiB at the second. An explicit trim call can therefore add to the budgeted policy at this release phase. Product benefit and latency require a matched product workload.

¹ The earlier Task 7 series stopped after eight trials with a concurrent host build. Its single W2 off/on runs recorded 22,184 / 2,690 op/s and 177,027 / 2,644,695 minor faults. Those trials are excluded from every current statistic. [Archived partial measurements](https://github.com/lhmax2010/glibc_optimization/blob/6df71906445a1bb3c64d141464d861a4efb99f7a/docs/pm/task7/eager_release_variants.md)
