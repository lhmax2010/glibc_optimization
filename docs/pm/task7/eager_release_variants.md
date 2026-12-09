# Cost of eager page release on armv7l

This experiment re-implements the supplied description of the product’s eager page release on public Tizen glibc (tizen_base d560c22). It measures the reference RPi4. Product binaries and product performance were outside this experiment.

**Measurement status.** The PM halted board work during the first repetition. Eight of 51 planned launches finished: five release-phase runs and three one-worker runs. The host GBS build overlapped these launches, so elapsed time, CPU and throughput are diagnostic records only. There is no valid timing comparison or three-run median. The four-worker and valley trim arms have no completed runs.

## Implementation and protocol

GBS produced the reference GCC armv7l loader and libc with four make jobs. Every launch used the same patched armv7l loader and libc through an explicit library path. The loader listed the default mode as zero and accepted mode four. Its dependency listing resolved libc in scratch. The Task 5 lazy-free extension is absent from this baseline. The mmap threshold was 1 MiB and the automatic trim threshold 256 MiB in every arm.

| Tunable | Free-path policy |
| --- | --- |
| 0 | Skip eager advice. |
| 1 | Advise whole interior pages with MADV_DONTNEED after immediate coalescing or fastbin consolidation, including merges into the top chunk. |
| 2 | Use MADV_FREE over the same ranges. |
| 3 | Use MADV_DONTNEED only for at least 16 interior pages (64 KiB on this board). |
| 4 | Use MADV_DONTNEED over contiguous runs of unmarked interior pages. |

Mode 4 reserves a 128 KiB address-indexed bitmap in the arm32 build. A successful advice marks its pages. Before the next release, the allocator clears marks over the newly freed extent and following chunk header to account for reuse. Atomic updates permit arenas to share a bitmap word. The complete free-chunk header and list pointers stay outside the advised interval. The arena serialization is inherited from glibc. Debug counters record calls issued and requested bytes, including repeated ranges. They are totals for the full process and include setup and teardown. The integer counters have sufficient range for these individual runs. [Allocator patch](../../../patches/eager_release/0001-eager-release-variants.patch)

W1 repeats the Task 5 release phase for two cycles, 384 live 64 KiB slots, full touch, 50% interleaved release and a 0.3 s valley. Its reported rate counts 576 fills and 384 frees divided by whole-process elapsed time, including the deliberate delays. W2 and W3 use 64 live slots per worker, random replacement and uniform 8 KiB multiples from 8 to 256 KiB with full touch. Their planned duration is 30 s with one and four workers respectively. Churn rates count measured replacement allocations. Warmup was zero, seed 71. The planned three orders for each workload were 0–1–2–3–4, 4–3–2–1–0 and 2–3–4–0–1. W1 trim runs use the same order restricted to 0 and 1.

Whole-process elapsed time starts at benchmark main and ends in the exit callback. Process CPU and minor faults come from getrusage. RSS, Private_Dirty (PD) and LazyFree are from smaps_rollup. Exit memory is sampled after worker teardown, valley memory before trim. A missing kernel counter is shown as n/a. Trials include observer overhead. Each row below is one completed trial. [Benchmark source](../../../tools/alloc_bench/alloc_bench.c)

## Completed trials

Wall time, CPU time and throughput below are invalid for performance comparisons under the shared-host timing rule. Memory columns describe the individual observed runs.

| Run / mode | Wall s | CPU s | Op/s | Advice calls | Requested MiB | Minor faults | Exit RSS / PD / LazyFree KiB | Valley 1 RSS / PD / LazyFree KiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W1 / 0 | 0.720 | 0.125 | 1,334 | 0 | 0.00 | 6,708 | 1900 / 1132 / 0 | 25576 / 24848 / 0 |
| W1 / 1 | 0.755 | 0.163 | 1,271 | 617 | 133.50 | 9,628 | 896 / 128 / 0 | 14048 / 13320 / 0 |
| W1 / 2 | 0.745 | 0.153 | 1,288 | 617 | 133.50 | 9,627 | 1900 / 128 / 980 | 25576 / 13320 / 11468 |
| W1 / 3 | 0.727 | 0.135 | 1,321 | 232 | 111.06 | 6,764 | 924 / 156 / 0 | 25508 / 24780 / 0 |
| W1 / 4 | 0.751 | 0.160 | 1,278 | 615 | 35.46 | 9,632 | 904 / 136 / 0 | 14056 / 13328 / 0 |
| W2 / 0 | 30.209 | 30.377 | 22,184 | 0 | 0.00 | 177,027 | 4792 / 4028 / 0 | — |
| W2 / 1 | 30.213 | 30.392 | 2,690 | 80,993 | 14,750.36 | 2,644,695 | 912 / 148 / 0 | — |
| W2 / 2 | 30.215 | 30.538 | 5,356 | 161,333 | 29,504.46 | 5,262,949 | 4792 / 148 / 3880 | — |

## Advice, residency and trim

The single W1 mode-1 run had 11,528 KiB less first-valley RSS than mode 0. Mode 4 was within 8 KiB of mode 1 and requested 35.46 MiB of advice over the process lifetime, versus 133.50 MiB for mode 1. Mode 2 retained the mode-0 valley RSS and reported 11,468 KiB LazyFree. The 16-page threshold released only 68 KiB of the first-valley RSS in this workload. Each worker allocation is 64 KiB and metadata and alignment reduce the number of whole interior pages. These observations do not control for repetition or order effects.

The observed W1 minor-fault counts were 6,708 with release off and 9,628 with mode 1. On W2 the work completed varied with mode. Raw fault counts and aggregate CPU time cannot establish the per-operation cost from this run. The incremental RSS drop and latency of malloc_trim(0) with eager release off and on remain unmeasured.

**Product hypothesis.** Test mode 4 first for release-phase workloads: it preserved almost all of mode 1’s observed valley RSS reduction with a smaller total advised range. It still issued 615 calls versus 617, and no valid CPU measurement establishes a lower free-path cost. These data do not select a production default.

## Validation and board cleanup

The reference board listed the expected tunable, resolved the scratch libc and returned success for all eight recorded runs. An independent emulated armv7l check filled and verified 1,200 differently sized live payloads in each mode. Its checked runs returned success in all five modes. A preliminary five-second board preflight ended on a decimal-versus-hexadecimal tunable-list check. The measurement session lasted 123 seconds. Both scratch directories passed the removal check. The existing connection was preserved. No system settings or packages were changed. The private archive retains tunable listings, dependency resolution, the per-run counter logs, JSON, exit codes and cleanup receipts.
