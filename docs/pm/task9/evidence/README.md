# Task 9 evidence

| Question | Execution | Result and interpretation |
| --- | --- | --- |
| ARM allocator behavior | [Build the cumulative patch](build_reference.sh) on public Tizen glibc (tizen_base d560c22) in the reference GBS armv7l GCC environment. Build the dynamic fixture with the repository's armv7l make target. Stage the reference loader as `lib/ld-linux.so.3` and its C library as `lib/libc.so.6`. The initial session used `sh run_windows.sh reference`. After 35 recovered trials, [the resume runner](resume_reference.py) continued the 15-second rotation. A separate [nine-second runner](reference_host.py) produced [supplemental trials](supplemental-nine-second.json) while access to the first session was being restored. | [Build identities](build-and-sessions.json), [ordered trials](reference-trials.json), [paired estimates](reference-summary.json) and [allocator report](../../task7/eager_release_variants.md). |
| Bitmap residency | Build [the fixture](bitmap_test.c) with the same armv7l compiler. The reference runner executes one case per fresh process. The exit-time mincore check counts marked, resident and unmapped pages. | [Native bitmap counts](bitmap.json). |
| Product runtime | [Capture script](capture_product.sh) reads image checksums, executable identities and selected maps using a private path manifest. The [host collector](stock_host.py) used system utilities and attempted an ordinary launch of the fixture. The image denied execution. | [Device observations](product-checks.json), [ordered trials](product-trials.json), [paired estimates](product-summary.json) and [product report](../product_checks.md). |
| Recover TV table locations | [Alignment](align_tables.py) takes a private manifest with both images and sized objects from matched public debug information. [Guard calculation](guard_pages.py) intersects verified feature guards with the recovered TV page contents. | [Every protected page with writes](pages.json), [configuration estimates](guard-pages.json) and [dependency report](../crypto_dependency_levers.md). |
| Recover importers and bounds | [Dependency extraction](dependencies.py) joins archived smaps, ELF dynamic metadata and the two providers' versioned symbol definitions. [Snapshot model](model.py) caps the proposed changes by process and image. | [Individual processes](dependencies.json) and [combined bounds](bounds.json). |

The two measurement summaries can be regenerated independently with
`python3 summarize_windows.py reference-trials.json reference-summary.json`
and the corresponding product filenames. The private capture conversion
uses [the window collector](collect_windows.py) and [the maps and identity
summary](summarize_product.py). A trial with a failed process, missing window
metrics or a latched advice failure stays in the ordered ledger and invalidates
its three-run cell. A zero from `malloc_trim(0)` can mean that the call found
nothing to release.
