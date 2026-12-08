# dlcycle

ARMv7l-only load/use/close harness for Tizen glibc. It accepts a canonicalized absolute or relative DSO path, requires a 32-bit userspace and 4,096-byte pages, and writes TSV to stdout plus diagnostics to stderr. It checks the canonical path in `dl_iterate_phdr` and `/proc/self/maps` without acquiring a probe reference. The program-header observation covers the caller’s namespace. The maps observation is process-wide. Deleted suffixes are accounted for, and files mapped through separate hardlink names can require a separate identity investigation.

## Build and verification

Run from the repository root. Use a workspace-local copy of `config/gbs_llvm.conf` with only `buildroot` and `tmpdir` directed inside the workspace. Use distinct build roots for Clang and GCC. Run the compiler variants sequentially.

```sh
gbs -c "$WORKSPACE_CLANG_CONFIG" build -A armv7l --spec dlcycle.spec \
  --packaging-dir tools/dlcycle --include-all --overwrite
gbs -c "$WORKSPACE_GCC_CONFIG" build -A armv7l --spec dlcycle.spec \
  --packaging-dir tools/dlcycle --include-all --overwrite --define 'dlcycle_gcc 1'
```

On a successful build, verify each ELF header and `.comment` with `readelf -h -p .comment`, then use `readelf -Ws -d` on `libunique.so` in both packages and on the GCC package’s `libunique_no_gnu.so`. Inspect both the inline static and the template static. Verify `libnodelete.so` has `FLAGS_1 NODELETE`, and `libtls.so` imports the TLS destructor registration API. Record package/compiler provenance before interpreting results.

In Task 1, GBS 2.1.1 rejected the original pinned profile for both variants (RC 1, no available armv7l repositories and no local armv7l package repository). Both pinned RPM metadata requests returned HTTP 404. No fixture or harness was compiled for ARM, and no compiler symbol emission result is available. Host compiler syntax checks emitted no binaries. The requested partner `module_policy_arm.tar.gz` was absent. Task 2 subsequently built both variants with updated public reference profiles and recorded their ELF and RPi4 results. [Pinned profile](../../config/gbs_llvm.conf) · [Task 2 results](../../docs/pm/task2/toolchain_unique_nodelete.md)

## Test contracts

| Fixture | Modes | Intent source and expected observation |
| --- | --- | --- |
| `libplain.so` | None or `-d` | **Expected to unload**, by fixture design. Duplicate mode verifies both detectors with the second reference held, then releases it before the criterion. |
| `libplain.so` | `-p -r "test uses RTLD_NODELETE"` | **Intended resident** by the test contract. |
| `libnodelete.so` | `-r "fixture links with -z nodelete"` | **Intended resident** by its linker recipe. |
| `libunique.so`, `libunique_no_gnu.so` | `-s dlcycle_step` | **Unknown** for the compiler comparison. The inline and template static paths are exercised. Set a policy label for later acceptance testing once the fixture contract and compiler result are recorded. |
| `libtls.so` | `-s dlcycle_step -t -e -r "TLS destructor on fixture worker"` | **Intended resident** during the worker’s lifetime, per this fixture. The `-e` diagnostic reports a separate balanced open/close in the same process after worker join, without invoking the TLS entry again. |
| `libthreads.so` | `-s dlcycle_step` | **Expected to unload** by fixture design. The call joins its worker before returning. |
| `libiconv_nss.so` | `-s dlcycle_step` | Invocation target is **expected to unload**. Its gconv, NSS and locale components have separate lifetimes. Missing fixture data or a failed API call invalidates that run. |

`-g` selects GLOBAL scope, and `-L` selects lazy binding. `-s` must name an exported `int f(void)` operation with zero on success. `-t` calls that function on one long-lived harness worker. Supply a real DSO’s required lifecycle through a dedicated test adapter when its API differs.

## Outputs and verdicts

The baseline is cycle zero. `R_dlopen` is the returned handle or null, and `R_dlclose` is the final close return code. `R_first_dlclose` and `R_held_*` apply in duplicate mode. `-2` means a field was skipped and `R_maps=-1` means a maps read error. Each cycle has stderr markers so an available partner-instrumented loader trace can be correlated to the cycle.

Track M records allocator bytes (`mallinfo2` uordblks, fordblks, hblkhd), thread count and smaps Private_Dirty. The disjoint smaps buckets are the main `[heap]` VMA, other anonymous, other file-backed and exact-path target DSO. Anonymous secondary arenas, stacks and unlabelled DSO zero-fill can share a bucket. `mallinfo2` is allocator accounting, while smaps reports VMA residency. Inspect each cycle’s `malloc_info` XML for the arena breakdown. Sampling uses small stdio allocations, and XML serialization can affect later observations. Run the plain control with the same settings to establish measurement overhead.

`-n` defaults to 100 cycles and `-w` defaults to 5 warm-up cycles. For **expected to unload**, both detectors must clear after all references are released. Track M compares the maximum positive adjacent-cycle change in each measured byte bucket after warm-up against `-l BYTES`. It also reports the maximum baseline-to-cycle increase for review. The PM/HQ byte limit is required for a memory verdict. For **intended resident**, both detectors must see the map with a documented `-r` reason and byte buckets must show zero positive steps after cycle 1. For **unknown**, output is report-only. A sample, operation or output failure invalidates the run, regardless of intent. Exit codes are 0 for satisfied criteria or valid report-only, 1 for a measured criterion failure, and 2 for usage, collection failure, or insufficient data for a complete verdict. The optional `-T` adds one post-final-cycle `malloc_trim(0)` comparison against the last normal sample. Acceptance uses the normal samples.

## Later signed test run

Use the product team’s approved KUEP signing and deployment path for the executable and all locally built DSOs. The product owner identifies the approved executable filesystem and test account. Stage signed artifacts together, provide a private writable scratch parent and a fresh results directory, and use the wrapper from an approved shell. The script keeps the result TSV/XML/logs and removes only its scratch directory. After retrieval, remove the authorized staging/output directory you created for the later test. This task performed no deployment or execution.

```sh
sh run-on-target.sh "$WORK_PARENT" "$NEW_RESULTS_DIR" "$SIGNED_HARNESS" \
  expected-to-unload "$SIGNED_PLAIN_DSO" -d -l "$AGREED_MAX_STEP_BYTES"
```

The script uses 10 cycles and warm-up 3 by default. Results paths are operator-supplied, and the final TSV refers to XML basenames within the results directory.
