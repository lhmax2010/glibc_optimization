# Aged eager page release and lifecycle trim on armv7l

The experiment uses a reimplementation on public Tizen glibc (tizen_base d560c22). The stock image denied execution of the benchmark, so product consistency remains unverified. All trials use glibc's default mmap and trim thresholds. Task 8 imposed threshold overrides, so its absolute measurements belong to a different configuration. [Stock-runtime comparison](../task9/product_checks.md)

Mode 0 leaves eager advice off. Mode 1 advises immediately. Modes 6s and 6l age a candidate across walks at 250 and 1,000 ms respectively. Mode 7l uses lazy advice on the first encounter and discarding advice on the next at 1,000 ms. All walk groups use a 1 MiB trigger budget, 256-page visit limit and a 64 KiB top reserve. The page limit includes candidate marking and already-advised pages visited. The cursor resumes by bin, ordinal and page, with extents revalidated under the arena lock. A changed bin can move a chunk to a different ordinal. The limit constrains page processing, while seeking the ordinal can revisit earlier list nodes. The walker always skips the first 64 KiB of the current top. It does not prefault a new top or pin those pages against kernel reclaim. A free-driven timer cannot wake a fully idle allocator. The lifecycle trim group explicitly trims at the start of each valley. A zero trim return is a valid observation. [Allocator patch](../../../patches/eager_release/0001-eager-release-variants.patch) · [Runner with parameter assignments](../task9/evidence/run_windows.sh)

## Measurement

**Coverage.** Of 111 planned reference trials, 80 returned an exit status and 80 produced valid measurements (80 at 15 s). 6 of 37 cells have all three replicates; 31 have fewer. The device booking elapsed for 44 min 56 s including transport interruptions. A lost connection carried no unobserved trial into the ledger. The separate nine-second experiment retained 18 completed windows. [Build identities and session receipt](../task9/evidence/build-and-sessions.json) · [Per-trial primary data](../task9/evidence/reference-trials.json)

W1 (idle/tick) alternates 384 touched 64 KiB allocations and a 50% interleaved release, with a three-second valley. Tick adds a 48-byte allocation/free every 100 ms. W2 uses 64 replacement slots and 8–256 KiB draws. Sparse W2 writes the first 4 KiB and one byte every 16 KiB thereafter. W3 runs four W2 workers, with an additional single-arena experiment. W4 uses 2,124 slots and a 90% small / 10% larger allocation mix. Churn workloads warm for three seconds before each timed window. The planned primary duration was 15 seconds. After a transport interruption the first 35 completed records were recovered and the same rotation resumed at cell 36. Window lengths for every primary repeat are recorded in the summary. Where the remaining device booking required a shorter window, all arms in the same workload and repetition used the same target duration. A separate nine-second owner run supplies supplemental evidence and is excluded from all primary estimates. [Supplemental trials](../task9/evidence/supplemental-nine-second.json) A no-allocation observer runs the same RSS sampler. Free latency percentiles use the existing histogram. [Benchmark](../../../tools/alloc_bench/alloc_bench.c) · [Ordered trials](../task9/evidence/reference-trials.json)

The cumulative patch records ARM-only mode limits at lines 10–12 and 50, heap shrink/delete invalidation at 92 and 100, both history maps at 147–180, first-error latching and statistics at 189–204, the bounded cursor and top reserve at 249–294, and the coarse timer and merged extent at 298–342. The allocation, split, trim, realloc and alignment hooks are at lines 398–451 and 507–541. Benchmark lines 2916–2963 implement the stack-only RSS reader, sparse writes and free timer. Lines 2976–2994 and 3042–3088 fence the measured worker operations and resource snapshots. [Cumulative patch](../../../patches/eager_release/0001-eager-release-variants.patch#L147) · [Window implementation](../../../tools/alloc_bench/alloc_bench.c#L2916)

¹ Valley RSS is the within-run mean at 0.5 / 1.5 / 3 seconds over all complete valleys. Churn RSS is the mean of evenly spaced samples. Each table cell then takes the median of the indicated number of completed rotated repeats. Cells below 3/3 are provisional. CPU and faults use the same measurement window as the operation counts. Full-process counts include warmup and teardown and are retained separately in the trial JSON. Missing values denote unavailable metrics or an inadequate denominator.

The raw cost is the requested difference in window CPU microseconds divided by the difference in minor faults versus the paired baseline. Fixed-duration workers can perform different amounts of work. The equal-work estimate subtracts duration-scaled observer CPU and faults from both runs, scales baseline CPU and faults to the trial operation count, and divides the remaining CPU difference by the remaining fault difference. The raw ratio uses pairs with positive additional faults. The equal-work ratio uses pairs with both observer records and at least 32 additional faults. The summary records the valid pair count for each metric. Signed additional faults/s are relative to the equal-work baseline. Minor faults include other process activity. These ratios estimate workload cost per additional minor fault, including advice and bookkeeping. They do not isolate the kernel cost of a fault. [Equations and aggregation](../task9/evidence/summarize_windows.py)

| Load / group | CPU user / sys (s) | Raw / equal-work µs per extra minor | Extra minor/s, raw / equal work | Free p50 / p99 / p99.9 (µs) | RSS KiB¹ | Walks / advised KiB | Mode 1 memory benefit retained / extra faults avoided (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| idle/0 (3/3) | 0.030 / 0.086 | — / — | 0.0 / 0.0 | 0.41 / 1.49 / 4.13 | 25,244 / 25,244 / 25,244 | 0 / 0 | 0.0 / 100.0 |
| idle/1 (3/3) | 0.010 / 0.241 | 11.51 / 14.38 | 752.7 / 754.6 | 17.29 / 29.02 / 191.09 | 13,728 / 13,728 / 13,728 | 0 / 57,600 | 100.0 / 0.0 |
| idle/6s (3/3) | 0.042 / 0.106 | 11.04 / 16.29 | 94.7 / 95.5 | 0.83 / 25.93 / 300.83 | 23,808 / 23,808 / 23,808 | 54 / 7,284 | 12.5 / 87.4 |
| idle/6l (3/3) | 0.013 / 0.123 | 20.15 / 20.50 | 95.0 / 95.6 | 0.86 / 28.37 / 306.22 | 23,808 / 23,808 / 23,808 | 54 / 7,284 | 12.5 / 87.4 |
| idle/7l (3/3) | 0.035 / 0.116 | 16.66 / 19.83 | 102.5 / 103.6 | 0.89 / 102.23 / 360.12 | 23,808 / 23,808 / 23,808 | 54 / 15,168 | 12.5 / 86.4 |
| idle/trim (3/3) | 0.031 / 0.217 | 13.13 / 16.52 | 753.4 / 754.5 | 0.66 / 1.69 / 7.09 | 13,732 / 13,732 / 13,732 | 0 / 0 | 100.0 / -0.0 |
| tick/1 (2/3) | 0.033 / 0.195 | 11.33 / 11.33 | 752.8 / 756.3 | 15.99 / 21.81 / 71.34 | 13,728 / 13,728 / 13,728 | 0 / 57,872 | 100.0 / 0.0 |
| tick/6s (2/3) | 0.050 / 0.099 | 35.50 / 35.49 | 95.4 / 96.6 | 0.94 / 68.13 / 424.43 | 23,870 / 23,810 / 23,798 | 100 / 7,340 | 12.9 / 87.3 |
| tick/6l (2/3) | 0.051 / 0.076 | 19.67 / 19.66 | 97.4 / 98.2 | 0.71 / 64.57 / 258.81 | 23,846 / 23,846 / 23,768 | 65 / 7,490 | 13.2 / 87.1 |
| tick/7l (2/3) | 0.038 / 0.089 | 10.10 / 10.10 | 197.7 / 198.4 | 0.76 / 163.12 / 271.34 | 23,846 / 23,846 / 23,774 | 64 / 21,892 | 13.1 / 73.9 |
| tick/trim (2/3) | 0.029 / 0.194 | 10.89 / 10.88 | 753.6 / 756.8 | 0.60 / 2.09 / 31.62 | 13,732 / 13,732 / 13,732 | 0 / 0 | 100.0 / -0.0 |
| tick/0 (2/3) | 0.021 / 0.077 | — / — | 0.0 / 0.0 | 0.50 / 1.53 / 2.02 | 25,295 / 25,295 / 25,295 | 0 / 0 | 0.0 / 100.0 |
| w2/6s (2/3) | 6.458 / 8.526 | -0.00 / 10.16 | 42,219.5 / 46,312.7 | 1.41 / 119.69 / 174.78 | 11,230 | 20,002 / 3,445,952 | 30.5 / 82.9 |
| w2/6l (2/3) | 6.259 / 8.727 | 0.00 / 9.34 | 44,040.0 / 47,972.8 | 1.32 / 116.67 / 170.98 | 11,181 | 20,704 / 3,569,980 | 32.3 / 82.9 |
| w2/7l (2/3) | 5.363 / 9.635 | 0.02 / 10.84 | 60,898.8 / 67,209.8 | 1.87 / 370.27 / 458.48 | 11,218 | 10,178 / 7,145,604 | 30.9 / 51.3 |
| w2/uncounted (2/3) | 6.228 / 8.766 | 0.02 / 12.05 | 37,950.2 / 42,420.9 | 1.50 / 137.83 / 216.74 | 11,147 | — / — | 33.5 / 82.9 |
| w2/0 (2/3) | 13.150 / 1.835 | — / — | 0.0 / 0.0 | 0.71 / 3.40 / 153.06 | 12,085 | 0 / 0 | 0.0 / 100.0 |
| w2/1 (2/3) | 1.720 / 13.284 | 0.02 / 12.44 | 62,841.4 / 70,282.3 | 37.00 / 104.34 / 117.32 | 9,282 | 0 / 6,007,500 | 100.0 / 0.0 |
| sparse/6l (2/3) | 2.544 / 12.435 | 0.10 / 15.01 | 34,039.3 / 56,959.0 | 1.18 / 111.01 / 165.33 | 5,604 | 56,752 / 9,768,640 | 71.3 / 73.7 |
| sparse/7l (2/3) | 2.035 / 12.958 | 0.06 / 12.81 | 44,223.7 / 69,487.6 | 1.54 / 260.76 / 325.24 | 5,580 | 31,952 / 22,362,582 | 71.6 / 43.0 |
| sparse/0 (2/3) | 8.467 / 6.487 | — / — | 0.0 / 0.0 | 0.54 / 1.71 / 97.42 | 11,154 | 0 / 0 | 0.0 / 100.0 |
| sparse/1 (2/3) | 0.791 / 14.215 | 0.07 / 11.80 | 52,416.4 / 78,751.5 | 16.77 / 39.20 / 73.47 | 3,372 | 0 / 24,017,976 | 100.0 / -0.0 |
| sparse/6s (2/3) | 2.239 / 12.754 | 0.15 / 17.94 | 23,307.4 / 47,146.8 | 1.35 / 133.23 / 200.51 | 5,602 | 47,035 / 8,092,768 | 71.3 / 73.7 |
| w3/7l (2/3) | 20.169 / 38.178 | 0.15 / 12.94 | 128,628.4 / 132,349.8 | 3.64 / 578.73 / 689.12 | 41,897 | 19,929 / 14,076,222 | 32.8 / 51.1 |
| w3/0 (2/3) | 54.052 / 4.034 | — / — | 0.0 / 0.0 | 1.09 / 6.93 / 250.88 | 45,155 | 0 / 0 | 0.0 / 100.0 |
| w3/1 (2/3) | 6.879 / 51.874 | 0.38 / 23.68 | 116,897.9 / 123,254.8 | 81.49 / 155.63 / 229.32 | 35,212 | 0 / 10,586,328 | 100.0 / 0.0 |
| w3/6s (2/3) | 28.583 / 29.964 | 0.55 / 20.57 | 54,860.8 / 57,387.0 | 2.80 / 306.61 / 440.76 | 41,609 | 24,846 / 4,306,952 | 35.7 / 83.0 |
| w3/6l (2/3) | 28.892 / 29.824 | 0.80 / 23.64 | 52,065.7 / 54,838.4 | 2.87 / 313.27 / 465.85 | 41,821 | 23,818 / 4,108,638 | 33.5 / 83.1 |
| w4/0 (2/3) | 14.896 / 0.115 | — / — | 0.0 / 0.0 | 0.48 / 1.62 / 2.47 | 11,629 | 0 / 0 | 0.0 / 100.0 |
| w4/1 (2/3) | 3.674 / 11.315 | -0.02 / 10.66 | 65,873.7 / 66,103.2 | 0.57 / 21.52 / 33.66 | 9,456 | 0 / 5,079,882 | 100.0 / -0.0 |
| w4/6s (2/3) | 10.891 / 4.119 | -0.00 / 10.93 | 20,289.3 / 20,360.5 | 0.60 / 2.23 / 135.47 | 10,541 | 12,713 / 1,830,200 | 50.0 / 88.2 |
| w4/6l (2/3) | 10.500 / 4.478 | -0.13 / 21.69 | 16,644.7 / 16,764.0 | 0.73 / 2.16 / 136.64 | 10,468 | 10,365 / 1,481,726 | 53.4 / 88.1 |
| w4/7l (2/3) | 8.817 / 6.185 | -0.02 / 8.94 | 49,707.6 / 49,841.1 | 0.63 / 1.98 / 292.02 | 10,476 | 9,782 / 5,535,730 | 53.0 / 62.5 |
| shared/0 (2/3) | 49.302 / 0.966 | — / — | 0.0 / 0.0 | 1.20 / 13.34 / 3,065.12 | 41,036 | 0 / 0 | 0.0 / 100.0 |
| shared/1 (2/3) | 4.799 / 37.611 | -3.16 / 9.61 | 166,784.8 / 168,172.4 | 48.25 / 4,442.08 / 8,330.20 | 35,298 | 0 / 13,303,668 | 100.0 / 0.0 |
| shared/6l (2/3) | 27.827 / 22.295 | -1.23 / -2.70 | 75,893.6 / 75,896.3 | 2.02 / 957.79 / 3,720.78 | 38,254 | 32,661 / 6,205,152 | 48.5 / 84.5 |
| observer/0 (2/3) | 0.005 / 0.004 | — / — | — / — | — | 632 | 0 / 0 | — / — |

## Bitmap coherence and instrumentation

| Case | Marked DONTNEED pages | Resident marked pages | Unmapped marked pages | Arenas observed |
| --- | --- | --- | --- | --- |
| 4/align | 9 | 0 | 0 | — |
| 4/arenas | 18 | 0 | 0 | 2 |
| 4/backward | 15 | 0 | 0 | — |
| 4/forward | 14 | 0 | 0 | — |
| 4/top | 23 | 0 | 0 | — |
| 6/align | 10 | 0 | 0 | — |
| 6/arenas | 4 | 0 | 0 | 2 |
| 6/backward | 0 | 0 | 0 | — |
| 6/forward | 7 | 0 | 0 | — |
| 6/top | 0 | 0 | 0 | — |
| 7/align | 2 | 0 | 0 | — |
| 7/arenas | 18 | 0 | 0 | 2 |
| 7/backward | 15 | 0 | 0 | — |
| 7/forward | 7 | 0 | 0 | — |
| 7/top | 0 | 0 | 0 | — |
| 6/backward (pressure control) | 39 | 0 | 0 | — |
| 6/top (pressure control) | 39 | 0 | 0 | — |
| 7/backward (pressure control) | 39 | 0 | 0 | — |
| 7/top (pressure control) | 39 | 0 | 0 | — |

The mincore probe runs after the fixture with other workers parked. The standard run and the four pressure controls are recorded separately. The pressure controls use a larger initial top and zero walk-trigger budget. The 15 standard checks preceded the primary matrix. Four supplementary pressure controls ran during order entry 4, a W1 idle trial, for under one second in total. The owner session independently repeated both sets before its supplemental trials. The measurement matrix retained its default thresholds. The emulated checks had resident marks, so only the native mincore results validate physical residency. [Pressure control runner](../task9/evidence/run_bitmap_controls.sh) Candidate pages may legitimately remain resident. A failed advice call latches a per-process stop flag. Normal statistics default off. The walk counters below count successful advice operations and may count one page twice in the two-stage policy. [Fixture](../task9/evidence/bitmap_test.c) · [Coherence receipt](../task9/evidence/bitmap.json)

With counters enabled versus disabled for W2 mode 6l, median window CPU per operation was 114.434 versus 129.278 µs. Across 2 matched repetitions, median paired change was -11.36% (range -16.45% to -6.26%). This difference includes run variation. No counter atomic or walk-timing clock runs solely to maintain disabled statistics. [Paired outputs](../task9/evidence/reference-summary.json)

## Product policy hypothesis

For idle/trim, the RSS reduction against mode 0 was 11,512 KiB. Free p99.9 was 7.09 µs versus 4.13 µs. For tick/6s, the RSS reduction against mode 0 was 1,497 KiB. Free p99.9 was 424.43 µs versus 2.02 µs. For w2/6l, the RSS reduction against mode 0 was 904 KiB. Free p99.9 was 170.98 µs versus 153.06 µs. For sparse/6l, the RSS reduction against mode 0 was 5,551 KiB. Free p99.9 was 165.33 µs versus 97.42 µs. For shared/6l, the RSS reduction against mode 0 was 2,782 KiB. Free p99.9 was 3720.78 µs versus 3065.12 µs.

Use a lifecycle trim as the first hypothesis for predictable, quiescent valleys. Test aged release on active churn against the unmodified group with a workload-specific RSS target and free latency budget. For TV budgeting, estimated extra CPU µs/s = release-triggering frees/s × eligible pages/free × rewritten fraction × measured µs/additional fault. The shorter expression in frees/s applies when each triggering free releases one page. The workload and CPU must match the calibration. [Trial summaries](../task9/evidence/reference-summary.json)

The original reference scratch directory was verified removed. The second transport went offline before the final cleanup could be verified. The local receipt retains the scratch location. The device booking ended at its original time limit.

For full-touch W2, the immediate group cost 12.44 µs per additional minor fault after equal-work correction. The 1,000 ms aged group retained 32.3% of its RSS benefit and avoided 82.9% of its additional minor faults per operation. Each W2 cell has two repeats. With one shared arena, elapsed free p99.9 rose from 3.07 ms (off) to 3.72 ms (aged) and 8.33 ms (immediate). These tails constrain any proposal to enable either policy broadly. [Window summaries](../task9/evidence/reference-summary.json)
