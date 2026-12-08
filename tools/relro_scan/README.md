# ARM RELRO and writable-page scanner

Run locally on a mirror of the authorized armv7l TV library roots. Preserve board-relative paths, include the canonical targets of installed symlinks and record missing paths. Save the transfer inventory and SHA-256 separately. Keep JSON and raw board data local.

```sh
python3 tools/relro_scan/scan.py "$MIRROR" --smaps "$SNAPSHOT" \
    --output "$PRIVATE_OUTPUT_JSON"
python3 -m unittest tools.relro_scan.test_scan
```

Use `--aliases` with a JSON mapping of recorded board paths to scanned mirror paths when an absolute board symlink or alternate path could not be mirrored directly. The scanner accepts a directory of one `PID.smaps` per process from the same image and sampling pass. Omitting `--smaps` requests layout only. By default it selects `llvm-readelf` when installed, with GNU `readelf` as fallback. The current verification used GNU 2.42. It filters ELF32 ARM ET_DYN objects with shared-library filenames, excludes resolved paths outside the mirror and reports errors by file. Image provenance determines whether an ELF belongs to the requested armv7l system.

`relro` and `rw` report file and memory sizes from ELF program headers. The raw page span covers every intersecting page. `bytes_over_boundary` is the end address modulo 4,096 bytes. `bytes_to_drop_page` is the tail payload reduction under a fixed start. RELRO section sizes are clipped to the ELF interval. A straddling allocated section makes the boundary estimate unavailable. The runtime range follows the loader's page rounding. Each RW PT_LOAD is shown independently and includes memory zero-fill. The RW layout size can include RELRO bytes, while the measured buckets assign each VMA once.

Relocation targets from allocated ARM relocation sections, including expanded RELR offsets when exposed by the tool, are counted by target VA page. `.data.rel.ro*` bytes are attributed using defined `_ZTV*` and `_ZTI*` symbols and other sized OBJECT symbols with at least one pointer-aligned runtime relocation; these latter attributions are candidates. Overlaps and symbol aliases count once. Stripping and missing symbols can increase the unattributed category. Undefined `malloc_trim`, `mallopt` and `malloc_info` imports, GNU unique definitions and DF_1_NODELETE are also recorded.

The join uses pathname, device/inode identity within each PID, file offsets and plausible load biases. RELRO and RW are attributed when a whole private VMA fits the ELF interval. Anonymous BSS is attributed through adjacent, in-bounds RW continuations of an attributed file mapping at the writable segment edge. Such a mapping can be RELRO-protected. Merged and missing BSS continuations are counted separately and mark the join partial. The scanner never prorates a merged VMA's metrics. `unattributed_file_KiB` covers private file VMAs with a plausible intersection with RELRO or writable PT_LOAD that could not be assigned. The top-level resident total uses Pss. Per-library Rss remains available for per-process mapping counts. Swap is separate from resident Private_Dirty. Use the coverage fields with every aggregate.

The inventory records prelink dynamic/section markers, the first load address implied by PT_LOAD, observed load-bias candidates, dependency names and compiler comments. It also separates the clipped `.data.rel.ro*` and other RELRO section composition, and counts allocated relocation targets by type within the raw RELRO interval.

The RELRO and RW rankings divide the boundary estimate by possible resident dirty tail pages across all matched mappings. A completely dirty containing VMA guarantees a resident dirty tail page. A partly dirty VMA gives an upper bound of one candidate. A VMA without resident Private_Dirty gives no current saving. Both bounds are included. Reflow and replacement by other writable pages require a rebuild and a matched on-target measurement before savings can be claimed. [WS2 report](../../docs/pm/task1/relro_scan_report.md)
