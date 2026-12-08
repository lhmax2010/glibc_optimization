# dlcycle

ARMv7l-only load/use/close harness for Tizen glibc. It requires a 32-bit userspace and 4,096-byte pages. The default mode canonicalizes a DSO path. With `-N`, the harness passes a bare soname to `dlopen`, obtains the canonical path from the handle's link map and checks it in maps before recording it in `R_mapped_path`. A changed resolution invalidates the run. Both modes check `dl_iterate_phdr` and `/proc/self/maps` without acquiring a probe reference. Program headers cover the caller’s namespace and maps covers the process. Files mapped through separate hardlink names can require a separate identity investigation.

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
| `libiconv_nss.so` | `-s dlcycle_step` | Invocation target is **expected to unload**. Its gconv, NSS and locale components have separate lifetimes. The fixture reports which API failed. The RPi4 fixture defaults are ISO-8859-1 to UTF-8, the `root` user and group, and a usable installed non-C locale. The fixture probes environment choices, common locale names and the locale directory, and reports when it finds none. Use `DLCYCLE_ENCODING`, `DLCYCLE_USER`, `DLCYCLE_GROUP` or `DLCYCLE_LOCALE` to select other installed values. |

`-g` selects GLOBAL scope, and `-L` selects lazy binding. `-s` must name an exported `int f(void)` operation with zero on success. `-t` calls that function on one long-lived harness worker. Supply a real DSO’s required lifecycle through a dedicated test adapter when its API differs.

## Outputs and verdicts

The baseline is cycle zero. `R_dlopen` is the returned handle or null, and `R_dlclose` is the final close return code. `R_first_dlclose` and `R_held_*` apply in duplicate mode. `-2` means a field was skipped and `R_maps=-1` means a maps read error. Each cycle has stderr markers so an available partner-instrumented loader trace can be correlated to the cycle.

Track M gates allocator footprint (`mallinfo2.arena + hblkhd`) and smaps Private_Dirty. The disjoint smaps buckets are the main `[heap]` VMA, other anonymous, other file-backed and exact-path target DSO. Anonymous secondary arenas, stacks and unlabelled DSO zero-fill can share a bucket. The tool prints `uordblks`, `fordblks` and `hblkhd` for attribution and saves per-cycle `malloc_info` XML. Stdio and XML sampling can influence later samples.

`-n` defaults to 100 cycles and `-w` defaults to five warm-up cycles. For **expected to unload**, both detectors must clear after all references are released. The memory gate checks the maximum positive adjacent step, the baseline-to-final increase and the least-squares slope across post-warm-up samples, including the baseline. Set both step and net budgets with `-l` for smaps bytes in multiples of 4,096 and `-b` for allocator footprint bytes. The optional `-S` and `-B` set the corresponding slope budgets in bytes per cycle. A separate `uordblks` gate checks net growth and slope even when footprint is flat. Supply `-U` bytes and `-V` bytes per cycle to override its zero defaults. When omitted, each slope budget defaults to the step/net limit.

For **intended resident**, both detectors must see the map and the caller must supply a documented `-r` reason. The gate uses cycle 1 as its baseline. The default memory budget is zero. To derive tolerances from measurement overhead, run `dlcycle -A -J RUN_ID -x FRESH_XML_DIR -n CYCLES -w 1 unknown` on a comparable image with the same sampling settings. Choose a control without the target's load/use/close work. Save its six stderr records beginning with `control-v1` and supply that file with `-c`. The verdict records the control ID and evaluates each gated metric against its control's observed positive step, net and slope. The in-use gate uses only the control’s net and slope. Older five-record controls use zero in-use tolerances. The sampler control runs without opening a test library.

A valid **unknown** run is report-only. Sample, operation and output failures return 2 with an INVALID verdict. Usage or insufficient observations for a complete verdict also return 2. Measured failures return 1 and satisfied criteria return 0. `-T` adds a separate final `malloc_trim(0)` sample outside acceptance.

## Allocation trace

Add `--define 'dlcycle_mtrace 1'` to the ARM GBS build to package `dlcycle-mtrace` and `libplain_no_needed.so`. The tracer links `libc_malloc_debug.so.0` and enables mtrace only for the measured cycles. Set `MALLOC_TRACE` to a fresh file in the run's private scratch directory. Marker requests of 249, 250 and 251 bytes delimit the start of a cycle, the residency probes and the sampler. The tracer is intended for single-threaded runs. Build and run the normal harness as a control for tracing overhead. The dependency-free fixture uses the same source as `libplain.so` and omits the standard library dependencies.

## Later signed test run

Use the product team’s approved product release process for the executable and all locally built DSOs. The product owner identifies the approved executable filesystem and test account. Stage signed artifacts together, provide a private writable scratch parent and a fresh results directory, and use the wrapper from an approved shell. The script keeps the result TSV/XML/logs and removes only its scratch directory. After retrieval, remove the authorized staging/output directory you created for the later test. This task performed no deployment or execution.

```sh
sh run-on-target.sh "$WORK_PARENT" "$NEW_RESULTS_DIR" "$SIGNED_HARNESS" \
  expected-to-unload "$SIGNED_PLAIN_DSO" -d -l "$AGREED_SMAPS_BYTES" -b "$AGREED_FOOTPRINT_BYTES"
```

The script uses 10 cycles and warm-up 3 by default. Results paths are operator-supplied, and the final TSV refers to XML basenames within the results directory.
