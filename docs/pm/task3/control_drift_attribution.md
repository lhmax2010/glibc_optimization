# D4 (public Tizen dlconf) — RPi4 load/unload allocation drift

The recurring allocation comes from the **loader's DLCONF cross-section dependency bookkeeping**. In each of the 95 measured unload cycles, `_dl_map_object_deps` requested one **8 B** node at `elf/dl-deps.c:259`. Every node was still allocated at trace stop. ARM allocator accounting increases by **16 B per node**. The 95 nodes account for 760 B of requested payload and 1,520 B of allocator in-use space.

## Measurements and controls

The RPi4 preflight identified an armv7l userspace running public Tizen glibc **2.40**, with `/run/dlconf.dat` present. Each run used `-n 100 -w 5`. Cycle 5 supplied the baseline and cycles 6–100 supplied 95 steps. The normal harness and the mtrace variant came from the same reference GBS Clang build. The traced variant links the malloc debugging DSO and brackets the measured window in `tools/dlcycle/dlcycle.c:464–470,561–563`. [Build and trace setup](../../../tools/dlcycle/README.md#allocation-trace) · [GNU libc mtrace documentation](https://sourceware.org/glibc/manual/latest/html_node/Tracing-malloc.html)

| RPi4 case | Fixture mapping after close | Cycle 5→100 `uordblks` | Adjacent steps (B × occurrences) | Measured-window requests live at trace stop |
| --- | --- | ---: | --- | --- |
| Plain, no tracing | Cleared in both detectors | +1,632 B | +16 × 93, +72 × 2 | — |
| Sampling only, no tracing | No fixture opened | 0 B | 0 × 95 | — |
| Plain, traced | Cleared in both detectors | +2,096 B | +16 × 94, +592 × 1 | 95 × 8 B |
| Plain with RTLD_NODELETE, traced | Remained in both detectors | +576 B | 0 × 94, +576 × 1 | 0 |
| Sampling only, traced | No fixture opened | +576 B | 0 × 93, +256 × 1, +320 × 1 | 0 |
| Plain by bare soname, traced | Cleared in both detectors | +2,144 B | +16 × 94, +640 × 1 | 95 × 8 B |
| Dependency-free plain fixture, traced | Cleared in both detectors | +600 B | 0 × 93, +24 × 1, +576 × 1 | 0 |

The bare-soname run used a process-local `LD_LIBRARY_PATH` to the scratch directory. The link-map path and maps check confirmed the staged plain fixture. The dependency-free fixture used the same four-line source and had no DT_NEEDED entries. The ordinary fixture needed libc, and the board libc needed the loader. These edges were read with `readelf -dW`. All seven runs had a 0 B net change in `mallinfo2.arena + hblkhd`. The in-use drift occurred within the existing allocator footprint.

All traced runs had complete Start/End records and 95 sets of phase markers. The host paired allocations and frees by pointer and treated reallocations as replacement events. It grouped survivors by module-relative caller address and creation cycle. Neither sampler nor NODELETE produced a surviving request allocated during the measured window. Their +576 B in-use movement was a finite offset. Any allocation predating the first trace event is outside the pairing window. The exact origin of the two larger untraced steps remains undetermined.

Local receipts are under `temp/control-drift/`. The image and runtime checks are in `rpi-raw/preflight.raw:1–5`. The run status is in `rpi-raw/result/exit-codes.tsv:1–8`, with measurements in each case's `cycles.tsv:7–102`. The trace summary records the survivor count at the end of each measured cycle. The board session lasted **12 seconds**. The scratch directory was verified absent before disconnecting. The session used no persistent setting changes.

## Resolved caller and lifetime

| Caller and phase | Resolved location | Requests per measured cycle | Requested bytes per cycle | Allocator in-use bytes per cycle |
| --- | --- | ---: | ---: | ---: |
| Loader return offset `0x27c0`, during open/close | `_dl_map_object_deps` at `elf/dl-deps.c:259`, inline `malloc` at `include/rtld-malloc.h:56` | 1 | 8 | 16 |

The loader and libc GNU build IDs matched the armv7l debuginfo RPM. The matching debugsource RPM supplied the source lines. `addr2line` resolved the call instruction at `0x27bc` to the inline chain above. The debugsource files `elf/dl-deps.c`, `elf/dl-close.c` and `include/link.h` were byte-identical to public Tizen glibc (tizen_base `d560c22199256bfa7e581e28534aaafa9ec5cddf`). [Public reference RPM archive](https://download.tizen.org/snapshots/TIZEN/Tizen/Tizen-Base-Toolchain/reference/repos/standard/debug/)

In public Tizen glibc (tizen_base `d560c22199256bfa7e581e28534aaafa9ec5cddf`), the DLCONF branch compares the dependency's section ID with its owner's, allocates a two-pointer `struct dep_list` and prepends it to the owner's `l_crossdep` list. The prepend precedes the reserved-map check and has no duplicate check for that list. See `elf/dl-deps.c:233–275` and `include/link.h:75–78,124–128`. Closing the owner frees its list at `elf/dl-close.c:664–672`. The fixture's NEEDED chain and teardown are consistent with the libc-to-loader edge being revisited while its owning map remains resident. The trace identifies the allocation site and its lifetime. The particular owner map is inferred from that chain and the teardown logic.

D4 occurs when DLCONF is active and the dependency and owner have different section IDs. The allocation happens in the open phase during the dependency walk, before residency probes and sampling. A later cross-section lookup can traverse the growing list linearly at `elf/dl-lookup.c:364–379`.

The survivor count increased from one after cycle 6 to 95 after cycle 100. The source has no per-edge bound for repeated prepends while the owner remains resident, so the growth is unbounded under that condition. The 8 B request becomes a 16 B ARM chunk after allocator metadata, alignment and minimum-size rounding in `malloc/malloc.c:1296–1317`. The in-use counter is computed at `malloc/malloc.c:5313–5315`. The traced plain run gained exactly 1,520 B more than the traced sampling-only control.

Upstream glibc 2.40 contains `_dl_map_object_deps`. Its dependency walk proceeds to the reserved-map check without the DLCONF allocation branch. The product TV scope is documented separately. [Upstream glibc 2.40 dependency walk](https://github.com/bminor/glibc/blob/glibc-2.40/elf/dl-deps.c#L233-L258) · [Product dlconf scope](../task1/dlconf_support.md)

## Minimal reproducer

Build the armv7l reference GBS package with `--define 'dlcycle_mtrace 1'`. Use the staged artifacts and a private scratch directory on the public reference board.

```sh
mkdir "$SCRATCH/plain-xml" "$SCRATCH/control-xml"
MALLOC_TRACE="$SCRATCH/plain.trace" "$STAGE/dlcycle-mtrace" \
  -x "$SCRATCH/plain-xml" -n 100 -w 5 -- unknown "$STAGE/libplain.so" \
  >"$SCRATCH/plain.tsv" 2>"$SCRATCH/plain.log"
MALLOC_TRACE="$SCRATCH/control.trace" "$STAGE/dlcycle-mtrace" \
  -A -x "$SCRATCH/control-xml" -n 100 -w 5 -- unknown \
  >"$SCRATCH/control.tsv" 2>"$SCRATCH/control.log"
```

Verify that both residency fields clear after each plain-fixture close. Replay the trace with [analyze_mtrace.py](../../../tools/dlcycle/analyze_mtrace.py). It pairs events and groups surviving requests by caller and creation cycle. This optional symbolization uses a recorded loader and build-ID-matched debuginfo.

```sh
python3 tools/dlcycle/analyze_mtrace.py -n 100 -w 5 "$SCRATCH/plain.trace" \
  --symbols ld-linux.so.3 "$LOADER_ELF" "$LOADER_DEBUG" >"$SCRATCH/survivors.json"
```

Use the 249, 250 and 251 B markers to separate the cycle start, residency probes and sampler. Confirm the loader build ID before resolving the caller. With the measured build, `addr2line -f -i -e "$LOADER_DEBUG" 0x27bc` yields the cross-dependency allocation. [Harness options](../../../tools/dlcycle/README.md)
