> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# alloc_bench v1.1a implementation report

## 1. Delivery list

- `bench/alloc_bench/alloc_bench.c`: Add `--idle-trim`; call `malloc_trim(0)` before release; JSON schema remains `alloc_bench_v1_1` and add top-level fields `idle_trim`, `idle_trim_ret`, `idle_free_bytes_measure`, `idle_free_bytes_idle`.
- `bench/alloc_bench/selftest.sh`: Former A 7 was replaced by A 7 a + A 7 b; A 7 a field within the process free-byte is used and the XML request is not resolved; A 7 b validates opt-in trim after OS grade RSS recovery.
- `bench/alloc_bench/README.md`: Sync `--idle-trim`, add new JSON field, A 7 a/ A 7 b

## 2. Summary of acceptance and rerun

### selftest A1-A6/A7a/A7b/A8/A9

Command:

```text
bench/alloc_bench/selftest.sh > /tmp/alloc_bench_v11a_impl_logs/selftest.out 2>&1
```

Output extract:

```text
SELFTEST_RC=0
PASS build host
PASS A1 determinism
PASS A2 ASan+UBSan six built-in profiles
PASS A3 RSS lower-bound sanity
PASS A4 JSON parse
PASS A5 armv7l ELF 32-bit ARM dynamic
A6_FAST_BYTES=51424 EXPECTED_BYTES=40960 THRESHOLD_BYTES=20480
PASS A6 burst-free-small fastbin residual
A7A_FREE_DELTA_BYTES=26523104 RELEASE_BYTES=25726812 FREE_THRESHOLD_BYTES=18008769 RSS_DELTA_KB=4.0 RSS_THRESHOLD_KB=2512.4
PASS A7a mixed idle-release retained free bytes
A7B_RECLAIMED_KB=29988.0 RELEASE_KB=25123.8 THRESHOLD_KB=7537.2 IDLE_TRIM_RET=1
PASS A7b mixed idle-release idle-trim OS reclaim
PASS A8 new-profile determinism
A9_OLD_FIELD_STRUCTURES_OK=4
PASS A9 v1 profile old-field compatibility
SUMMARY PASS=11 FAIL=0
```

### A 7 a stand-alone sample

Command:

```text
bench/alloc_bench/alloc_bench.host --profile mixed --threads 2 --seed 20260709 --warmup 1 --duration 3 --idle 1 --idle-release 50 --outdir /tmp/alloc_bench_v11a_impl_logs/a7a
```

Actual:

```text
a7a: idle_trim=False idle_trim_ret=-1
a7a: release_bytes=25726812 release_kb=25123.8
a7a: idle_free_bytes_measure=6169265 idle_free_bytes_idle=31413146 free_delta_bytes=25243881
a7a: measure_rss_kb_median=57272 idle_rss_kb=57040 rss_reclaimed_kb=232 rss_abs_delta_kb=232
```

A 7 a Decision: free-byte incremental `25243881` bytes > = 70 % threshold `18008768` bytes; RSS absolute deviation `232 KiB` < 10 % threshold `2512.4 KiB`.

### A 7b stand-alone sample

Command:

```text
bench/alloc_bench/alloc_bench.host --profile mixed --threads 2 --seed 20260709 --warmup 1 --duration 3 --idle 1 --idle-release 50 --idle-trim --outdir /tmp/alloc_bench_v11a_impl_logs/a7b
```

Actual:

```text
a7b: idle_trim=True idle_trim_ret=1
a7b: release_bytes=25726812 release_kb=25123.8
a7b: idle_free_bytes_measure=6528641 idle_free_bytes_idle=32065011 free_delta_bytes=25536370
a7b: measure_rss_kb_median=56936 idle_rss_kb=26944 rss_reclaimed_kb=29992 rss_abs_delta_kb=29992
```

A 7b determines: OS tier recovery `29992 KiB` > = 30 % threshold `7537.2 KiB`. This is a host side preview of `--idle-trim`/L 6 instruments.

### host-asan idle-trim

Command:

```text
env -u GLIBC_TUNABLES ASAN_OPTIONS=abort_on_error=1:detect_leaks=1 UBSAN_OPTIONS=halt_on_error=1 \
  bench/alloc_bench/alloc_bench.host-asan --profile mixed --threads 4 --seed 20260709 \
  --warmup 1 --duration 5 --idle 2 --idle-release 50 --idle-trim \
  --outdir /tmp/alloc_bench_v11a_impl_logs/asan_idle_trim
```

Results:

```text
ASAN_RC=0
stderr_bytes=0
schema=alloc_bench_v1_1
idle_trim=True
```

Note: RSS recovery in the Asan allocator environment is not used for the A 7 b award; only zero Sanitizer report is required for this door.

### A5 armv7l

Command:

```text
make -C bench/alloc_bench armv7l
file bench/alloc_bench/alloc_bench.armv7l
```

Output:

```text
bench/alloc_bench/alloc_bench.armv7l: ELF 32-bit LSB executable, ARM, EABI5 version 1 (SYSV), dynamically linked, interpreter /lib/ld-linux.so.3, BuildID[sha1]=84b64a818b140ba3b07acc931b83bc8a754fecb7, for GNU/Linux 3.2.0, with debug_info, not stripped
```

## 3. JSON field check

Add field at top of JSON:

```text
idle_trim
idle_trim_ret
idle_free_bytes_measure
idle_free_bytes_idle
```

`idle_free_bytes_*` calculates in the process from the process level of `malloc_info()` XML top-level `<total type="fast">` and `<total type="rest">` in the last group; XML files are still on the same schedule.

## 4. List of deviations

None.

## 5. Known limits

- `--idle-trim` is only effective when `--idle-release PCT>0` is set up at the same time; the individual entry will not call `malloc_trim(0)`, `idle_trim=false` in JSON, `idle_trim_ret=-1`.
- A 7 b host Numbers are pre-board previews, not substitutes Batch  2.5 /On the plate. L 6  data.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/alloc_bench_v11a_impl_report.md)
