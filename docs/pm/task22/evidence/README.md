# Task 22 evidence

Run the Python entry points from the repository root. ELF processing uses pyelftools 0.33 and binutils readelf. Compiler and source RPM identities are in [build_receipts.json](build_receipts.json). Device captures, the package-name key and fetched RPMs remain in the local private workspace.

| Output | Inputs and producing script |
| --- | --- |
| domains.json and loader_types.json | Two process sweeps, executable and argument records for the launcher children, SHA-256 observations of executable mappings, and the Task 4/7/10 private image archive. Run `domain_analysis.py PRIVATE_CAPTURE_DIRECTORY`. |
| rpm_comparison.json | The Task 4 rank, the Task 10 package indexes, an updated public ARMv7l index and the archived images. Run `rpm_compare.py`, then `compiler_provenance.py` to resolve stripped runtime producers using build-ID-matched debug packages. Each accepted row carries the binary RPM digest. |
| current_comparison.json | Run `current_comparison.py` after the TV-C and historical joins. It reuses comparisons of digest-identical inputs and evaluates additional current images from either top 30. |
| layout.json | Run `layout_trials.py MESON_C0_BUILD PRIVATE_OUTPUT_DIRECTORY GCC_CONTROL_ELF` with Ninja on PATH. The program recovers the original link command and changes only the output and listed linker flags. |
| merged.json | Run `merge_groups.py PRIVATE_LINK_MANIFEST`. The manifest supplies the armv7l compiler wrapper, separate library paths keyed by alias, the LTO object files and archives, dependent library flags and one output path per group. The group build receipt identifies the actual inputs and outputs by SHA-256. |
| crypto.json | Run `crypto_inventory.py` against the archived image tree. Its companion private Markdown lists each image, SONAME, symbol and migration check. The input owner map contains only successful TV RPM file-owner queries. Each public row carries separate importer and package verification flags. The ownership receipt gives requested and resolved counts. |

The capture receipt identifies accepted and rejected timing observations, request-size checks and cleanup verification. Supplementary ELF inputs were read from mapped paths and digest-checked on the host. Raw credentials, argument vectors and the device command transcript stay private.

Each per-library domain record contains the two Private_Dirty totals in RELRO, RW order. The four ceiling columns are D1, D2, D3 and the capability-free D2 sensitivity. The counting unit is KiB. The two loader estimates per cohort are RELRO alone and RELRO + RW, respectively. Each snapshot is independent.

Run `python3 docs/pm/task22/evidence/validate.py` to check the public accounting identities, compiler provenance, group aggregates, decoder offset and consistency between the public ledgers.
