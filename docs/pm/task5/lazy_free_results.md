# Lazy release of free arena pages on RPi4

The prototype is based on public Tizen glibc (tizen_base `d560c22199256bfa7e581e28534aaafa9ec5cddf`). The [design note](lazy_free_design.md) describes the default-off tunable, the free-chunk boundary rules and the intended scope.

## Build result

GBS compiled and linked the armv7l runtime under the reference GCC profile with four make jobs and the spec's optional fast-build macro. RPM packaging returned status 1 because profiling archives were installed without a matching package file list. The runtime for this experiment came directly from that GBS build root. ELF headers confirmed ARM32, and the staged loader reported the tunable default and the requested value and resolved libc from the scratch directory. The ABI-check result was unverified. A full packaging retry was stopped to respect the night-only build window after the initial build had already started outside that window. [Allocator patch](../../../patches/lazy_free/0001-advise-newly-freed-arena-pages.patch)

## Measurement method

The comparison uses the same patched armv7l loader and libc for both settings, with `glibc.malloc.lazy_free_pages` set to zero or four. The loader runs directly from scratch with `--library-path` pointing to the patched libc. Each fresh process has one worker, two cycles and 384 live 65,536-byte allocations. The benchmark write-touches the full payload. The first release frees 192 objects in alternating slot order (12 MiB), then holds the valley for 0.3 s. Explicit `malloc_trim` is disabled. Both arms use per-process `glibc.malloc.mmap_threshold=1048576` and `glibc.malloc.trim_threshold=268435456` to exercise arena-backed free without automatic top trimming.

To reproduce the workload, write `65536 1` to `histogram.txt` and set `N` to `0` or `4`. Run each setting three times in alternating order, with an empty output directory per run.

```sh
GLIBC_TUNABLES="glibc.malloc.mmap_threshold=1048576:glibc.malloc.trim_threshold=268435456:glibc.malloc.lazy_free_pages=$N" \
  ./lib/ld-linux.so.3 --library-path ./lib ./alloc_bench \
  --profile external:histogram.txt --threads 1 --seed 71 --live-set 384 \
  --warmup 0 --cycles 2 --cycle-rise 0 --cycle-peak 0 --cycle-valley 0.3 \
  --release-duration 0 --idle-release 50 --release-order interleave \
  --trim-at none --touch-full --outdir "$run_dir"
```

The memory columns refer to the first `cycle_data[].valley_rollup` sample, taken just after the release and before the idle hold. Release time includes both free batches and the intermediate heap sample. The second rise gives refill time and the first cycle's `faults.next_cycle_minflt` gives process minor faults in that refill interval. These values cover the benchmark process, including its worker and measurement code. [Benchmark implementation](../../../tools/alloc_bench/alloc_bench.c)

## Results without induced pressure

Preflight reported 4 KiB pages and memory PSI `some` and `full` averages of 0.00 over ten seconds. The available memory controller was cgroup v1. The run kept its hierarchy and limits intact and used no induced pressure. The first staging attempt found no `timeout` command on the board and ended in 3 seconds. The successful run used a process-local watchdog and took 8 seconds from connection check through verified cleanup. Both removed their scratch directories. Board settings and installed packages were unchanged.

| Run | RSS (KiB) | Private_Dirty (KiB) | LazyFree (KiB) | Release (ms) | Refill (ms) | Refill minor faults |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Off 1 | 25,540 | 25,528 | 0 | 3.257 | 5.157 | 0 |
| On 1 | 25,540 | 14,008 | 11,460 | 5.915 | 16.499 | 2,880 |
| Off 2 | 25,540 | 25,528 | 0 | 3.613 | 4.842 | 0 |
| On 2 | 25,540 | 14,008 | 11,460 | 5.847 | 16.368 | 2,880 |
| Off 3 | 25,540 | 25,528 | 0 | 3.320 | 5.926 | 0 |
| On 3 | 25,540 | 14,008 | 11,460 | 7.386 | 16.701 | 2,880 |
| **Off median** | **25,540** | **25,528** | **0** | **3.320** | **5.157** | **0** |
| **On median** | **25,540** | **14,008** | **11,460** | **5.915** | **16.499** | **2,880** |

The tunable marked about 11.2 MiB lazily reclaimable at the first valley. RSS stayed at 25,540 KiB and Private_Dirty fell by 11,520 KiB. Median release took 2.595 ms longer and refill took 11.342 ms longer (3.2× the off median). The 2,880 additional refill minor faults equal the number of 4 KiB pages represented by the Private_Dirty drop. The counts and stable valley RSS are consistent with first writes faulting on resident pages after `MADV_FREE` clears their dirty state. That mechanism appears in upstream Linux v6.6 and its ARMv7 page-table code. This run measured process counters and did not trace the reference kernel's fault path or per-page reclaim. [Linux MADV_FREE](https://github.com/torvalds/linux/blob/v6.6/mm/madvise.c#L687-L702), [ARMv7 short page tables](https://github.com/torvalds/linux/blob/v6.6/arch/arm/mm/proc-v7-2level.S#L78-L94), [ARMv7 long page tables](https://github.com/torvalds/linux/blob/v6.6/arch/arm/mm/proc-v7-3level.S#L66-L79)

## Decision

Keep the prototype default off. A controlled pressure run is worth pursuing for services with long idle intervals if it can measure actual resident reclaim alongside refill cost. The observed cost on immediate reuse weighs against enabling it for all processes. Reclaim under pressure, threshold sensitivity, long-running allocator behavior and compatibility with the product allocator and kernel remain unmeasured.
