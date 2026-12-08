# ARM RELRO and writable-page scanner

Run locally on a mirror of the authorized armv7l TV library roots. Preserve board-relative paths, include the canonical targets of installed symlinks and record missing paths. Save the transfer inventory and SHA-256 separately. Keep JSON and raw board data local.

```sh
python3 tools/relro_scan/scan.py "$MIRROR" --smaps "$SNAPSHOT" \
    --output "$PRIVATE_OUTPUT_JSON"
python3 -m unittest tools.relro_scan.test_scan
```

Use `--aliases` with a JSON mapping of recorded board paths to scanned mirror paths when an absolute board symlink or alternate path could not be mirrored directly. The scanner accepts a directory of one `PID.smaps` per process from the same image and sampling pass. Omitting `--smaps` requests layout only. By default it selects `llvm-readelf` when installed, with GNU `readelf` as fallback. The current verification used GNU 2.42. It filters ELF32 ARM ET_DYN objects with shared-library filenames, excludes resolved paths outside the mirror and reports errors by file. Image provenance determines whether an ELF belongs to the requested armv7l system.

`relro` and `rw` report file and memory sizes from ELF program headers. The raw page span covers every intersecting page. `bytes_over_boundary` is the end address modulo 4,096 bytes. `bytes_to_drop_page` is the tail payload reduction under a fixed start. RELRO also reports the loader’s page-rounded protection, section sizes and section extent relative to the last protected page. The extent is a layout estimate when the section table is populated and placement alignment is preserved. GNU_RELRO may include linker padding, so its extent and sum of section payloads can differ. Each RW PT_LOAD is shown independently and includes memory zero-fill. The RW layout size can include RELRO bytes, while the measured buckets assign each VMA once.

Relocation targets from allocated ARM relocation sections, including expanded RELR offsets when exposed by the tool, are counted by target VA page. `.data.rel.ro*` bytes are attributed using defined `_ZTV*` and `_ZTI*` symbols and other sized OBJECT symbols with at least one pointer-aligned runtime relocation; these latter attributions are candidates. Overlaps and symbol aliases count once. Stripping and missing symbols can increase the unattributed category. Undefined `malloc_trim`, `mallopt` and `malloc_info` imports, GNU unique definitions and DF_1_NODELETE are also recorded.

The join uses pathname, device/inode identity within each PID, file offsets and plausible load biases. RELRO and RW are attributed only when a whole private VMA fits the ELF interval. Anonymous BSS is counted only for an adjacent, in-bounds RW continuation of a matched file mapping. Deleted files, enclosing merged VMAs, missing fields and ambiguous mapping offsets can leave unassigned memory. The JSON records nonempty smaps coverage, attribution and omissions. Totals are the sum of successfully attributed VMAs, with a null total when there are no attributed VMAs. Report coverage with every aggregate, and call it system-wide only with a complete image/process census. Swap is separate from resident Private_Dirty.

The RELRO and RW rankings divide the boundary estimate by possible resident dirty tail pages across all matched mappings. A completely dirty containing VMA guarantees a resident dirty tail page. A partly dirty VMA gives an upper bound of one candidate. A VMA without resident Private_Dirty gives no current saving. Both bounds are included. Reflow and replacement by other writable pages require a rebuild and a matched on-target measurement before savings can be claimed. [WS2 report](../../docs/pm/task1/relro_scan_report.md)
