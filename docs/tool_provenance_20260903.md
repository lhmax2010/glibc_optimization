> Public archive note: host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# Demo Three Tool Source Scanning and Statement (2026-09-03)

## 1. Conclusion

This round is host-only metadata audit, which does not connect to the test panel and does no new measurement. Scripts are from
[`config/gbs_llvm.conf`](../config/gbs_llvm.conf) with
[`config/gbs.conf`](../config/gbs.conf) parses all four RPM repo URLs, downloads and validates each warehouse
`repomd.xml` points to `primary` and `filelists`, search by 3D independent: RPM package name, RPM
`Provides`, full file path. `alloc_bench`/ `alloc-bench`, `gst_loop_decode`/
`gst-loop-decode`, `reclaim_probe` / `reclaim-probe` are all names in 4 warehouses ** Zero hits**.
We'll see [`repos.tsv`](../data/raw/tool_provenance_20260903/repos.tsv) for the file. Zero hits.
[`tool_hits.tsv`](../data/raw/tool_provenance_20260903/tool_hits.tsv) only contains the header; machine ruling is
From [`summary.json`](../data/raw/tool_provenance_20260903/summary.json)
`OUTCOME=ZERO_HITS`.

Therefore, the official Tizen Base/United RPM warehouse did not provide the three project tools; they were self-studyed by the project.
Measurement/recovering tool. Here's the Zero Hits only for the four warehouses listed in this round, which correspond to repodata, which is not pushed to the other
Historical warehouse, private warehouse or non-RPM production system.

## 2 . Warehouse, revision And 3D hit.

Fixed mirror co-source baseline is Unified Toolchain `20260814.092727` and Base Toolchain
`20260813.050338`; this is [`GBS host Build Record`](../data/raw/gbs_package_20260903/README.md)
The combination used. Two `config/gbs.conf`s of `reference` URLs are mobile points, which are used only to indicate the audit date
The current status of official sources is not a substitute for fixed snapshots.

|Configure / repo| repodata revision(UTC) |Number of packages|The name of the bag is hit.|Provides hit|File List Hit|
|---|---:|---:|---:|---:|---:|
| `gbs_llvm.conf` / Base Toolchain `20260813.050338` | `1786696327`(2026-08-14 08:32:07) | 1693 | 0 | 0 | 0 |
| `gbs_llvm.conf` / Unified Toolchain `20260814.092727` | `1786721500`(2026-08-14 15:31:40) | 9607 | 0 | 0 | 0 |
| `gbs.conf` / Base `reference` | `1787894886`(2026-08-28 05:28:06) | 1710 | 0 | 0 | 0 |
| `gbs.conf` / Unified `reference` | `1788399318`(2026-09-03 01:35:18) | 9624 | 0 | 0 | 0 |

Every one. revision Corresponding  `repomd.xml`  SHA- 256 ,  `primary` / `filelists`  Relative Paths to SHA- 256
Save fields by field in [`repos.tsv`](../data/raw/tool_provenance_20260903/repos.tsv), not based on
Web directory name or local BBS cache extrapolation. Name is lowercase and the non-letter numeric character is removed, so
Underlined/hyphenal variants belong to the same search key; flylists use the full path and overwrite the use of the toolname
Debug/source directory instead of casename.

## 3. Tool-by-tool source statement

|Tools|Source and Open Path|Introduction of rotations|Purpose|Current Source Size / Freeze ELF Size|
|---|---|---|---|---:|
| `alloc_bench` |Self-study of projects; [`tools/alloc_bench/alloc_bench.c`](../tools/alloc_bench/alloc_bench.c)|2026-07-08 Precise Microbase v 1, 2026-08-14 Update cyclic mode; first public migration commmit `8224138`|Repeatable ptmalloc distribution image, release/trim, S 2/ S 4 proxy load with JSON/XML|2883 Line / 102450 B; 176656 B|
| `gst_loop_decode` |Self-study of projects; [`tools/gst_loop_decode/gst_loop_decode.c`](../tools/gst_loop_decode/gst_loop_decode.c)|2026-08-11 GStreamer True Release Phase, 2026-09-01 Add loop-release trim control; first public migrationcommit `8224138`|Lasting GStreamer soft cycle, NULL release phase with real business cost sampling|350 Line / 11116 B; 51616 B|
| `reclaim_probe` |Self-study of projects; [`tools/reclaim_probe/reclaim_probe.c`](../tools/reclaim_probe/reclaim_probe.c)|2026-08-06 reclaim-ceiling wheel; first public migrationcommit `8224138`|Split target map into glibc heap / other-anon / file-backed and record PD/ RSS or pageout evidence|456 Line / 12833 B; 30260 B|

Introduction rounds by [`INDEX`](INDEX.md), [`alloc_bench Achieving reporting`](alloc_bench_impl_report.md),
[`GStreamer Release Phase Report`](l6_gst_release_phase_probe.md) with
[`reclaim-ceiling Report`](reclaim_ceiling_probe.md) cross-checks. The internal source size of the table is currently in the library
`.c` Documentation Statistics;Freezing ELF volume from
[`deliverables_manifest.json`](../tools/reproduce/deliverables_manifest.json), not both.
Official warehouse sizes are not used for performance conclusions.

## 4 . BuildRequires Independent Review

Five of [`glibc-memopt-tools.spec`](../packaging/glibc-memopt-tools.spec)
`BuildRequires` name exists in the same official repodata; armv 7 l NVR and upper wheel under fixed configuration
The GBS builtroot records are consistent, with no differences in package name or version. Column `reference` shows the mobile sources from the current round of audits
Version, release changes are the reason why HQ recurrences have to select a fixed `gbs_llvm.conf`.

| BuildRequires |Fixed warehouse|Fixed Snapshot Armv 7 l NVR|This round `reference` armv 7 l NVR|Review|
|---|---|---|---|---|
| `clang` | Base | `clang-22.1.8-1.6` | `clang-22.1.8-2.3` |name is valid;fixed version corresponds to bildroot|
| `pkg-config` | Base | `pkg-config-0.29.2-1.7` | `pkg-config-0.29.2-3.11` |name valid;fixed version is consistent with buildroot/build-dependent resolution|
| `glibc-devel` | Base | `glibc-devel-2.40-1.6` | `glibc-devel-2.40-13.4` |name is valid; fixed version is consistent with glibc baseline|
| `glib2-devel` | Unified | `glib2-devel-2.80.5-0` | `glib2-devel-2.80.5-0` |The name corresponds to the version.|
| `gstreamer-devel` | Unified | `gstreamer-devel-1.24.11-38` | `gstreamer-devel-1.24.11-41` |name is valid;fixed version corresponds to bildroot|

The distribution of FOUND / NOT-IN-REPO by repo can be found at the original value of epoch/version/release
[`buildrequires.tsv`](../data/raw/tool_provenance_20260903/buildrequires.tsv). For example, Base does not carry
`glib2-devel` / `gstreamer-devel`, Unified does not repeat the three of Base, which is normal for two-porter combinations
Division of labour, not reliance on shortcomings.

## 5. Third-party review method

Auditer and host test entered with current wheel:
[`tools/runners/tool_provenance_20260903/`](../tools/runners/tool_provenance_20260903/).
In the real crone root directory. 2026-09-07 Follow (V 6-8): Separated from the moving pointer, the photo is fixed.
No longer requires the same historical byte for the moving `reference` line; the historical four-story record remains unchanged.

### 5.1 Fixed Snapshot: Bytes check

```sh
audit_tmp=$(mktemp -d /tmp/glibc-memopt-tool-provenance.XXXXXX)
python3 tools/runners/tool_provenance_20260903/audit_tool_provenance.py \
  --config config/gbs_llvm.conf \
  --spec packaging/glibc-memopt-tools.spec \
  --cache-dir "$audit_tmp/cache" \
  --output "$audit_tmp/fixed"
for name in repos tool_hits buildrequires; do
  awk -F '\t' 'NR == 1 || $1 == "config/gbs_llvm.conf"' \
    "data/raw/tool_provenance_20260903/$name.tsv" > "$audit_tmp/expected-$name.tsv"
  cmp "$audit_tmp/fixed/$name.tsv" "$audit_tmp/expected-$name.tsv"
done
python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); assert d["configs"]==["config/gbs_llvm.conf"] and d["repositories"]==2 and d["tool_hits"]==0 and d["outcome"]=="ZERO_HITS"; print("PASS fixed-summary")' "$audit_tmp/fixed/summary.json"
```

Three fixed snapshots.  `cmp`  Quiet..summary `configs` / `repositories`  It’s the range.),
Not with the original 4 summary doing byte-cmp.

### 5.2 Mobile Pointer: Record the status, not history byte-cmp

```sh
python3 tools/runners/tool_provenance_20260903/audit_tool_provenance.py \
  --config config/gbs.conf \
  --spec packaging/glibc-memopt-tools.spec \
  --cache-dir "$audit_tmp/reference-cache" \
  --output "$audit_tmp/reference-now"
```

This group must maintain new output and review, as required, against old records; mobile line updates are not fixed quick copy
Failed to include `cmp` in the previous group. The original original of the four-story audit (not the two-story output of each of the above-mentioned groups):

```text
REPOS	4
TOOL_HITS	0
OUTCOME	ZERO_HITS
```

Script will write `tool_hits.tsv` first when any dimension hits; then end with exit code 3; this state cannot be written
“Self-study zero hit”, which must be decided by PM.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/tool_provenance_20260903.md)
