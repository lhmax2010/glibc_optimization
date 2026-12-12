# ARMv7l public-source group links

Three non-runtime groups from Task 10 D2 were rebuilt as separate shared libraries and as a single LTO shared library. The measurements concern ELF layout at 4 KiB granularity. The device did not run these libraries. [Separate and merged ELFs](evidence/merged.json) · [Visibility and relink procedure](evidence/merge_groups.py) · [TV model](../task10/evidence/mergers.json)

| Group | Link | Protected RELRO pages | Other RW load pages | GOT pages | RO / other write pages | Dynamic relocations | Exported names |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| L983, L1783 | Separate, summed | 6 | 2 | 4 | 6 / 2 | 1543 | 913 |
| L983, L1783 | Merged LTO | 5 | 1 | 2 | 5 / 1 | 945 | 910 |
| L2504, L1655 | Separate, summed | 7 | 3 | 3 | 7 / 2 | 3100 | 1609 |
| L2504, L1655 | Merged LTO | 5 | 3 | 2 | 5 / 2 | 2484 | 1609 |
| L1019, L2068, L2385 | Separate, summed | 3 | 4 | 7 | 3 / 4 | 272 | 111 |
| L1019, L2068, L2385 | Merged LTO | 1 | 1 | 2 | 1 / 1 | 169 | 95 |

PT_GNU_RELRO uses the range actually protected by the loader. Other RW pages cover writable load intervals outside it, including zero-fill storage. GOT includes both GOT sections and overlaps those two columns. Write pages are pages receiving at least one dynamic relocation. Export counts use unique defined dynamic names per DSO and are summed for separate DSOs. [Counting code](evidence/elf_metrics.py)

## Comparison with the TV estimate

| Group | Co-mappers | D2 predicted packing pages | Measured reduction in RELRO + RW layout pages | D2 capped TV packing ceiling (KiB) | Public inter-member imports / names localized | External TV NEEDED consumers |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| L983, L1783 | 99 | 1 | 2 | 68 | 12 / 3 | 5 |
| L2504, L1655 | 88 | 2 | 2 | 400 | 0 / 0 | 58 |
| L1019, L2068, L2385 | 95 | 4 | 5 | 1216 | 25 / 16 | 352 |

L2504 + L1655 has no inter-member import in the public build. Its two-page layout reduction agrees with the packing estimate, but the public L2504 has a newer ABI major. L983 + L1783 and the three-member group also gained from a single runtime metadata set and changed code generation. The observed reductions belong to public layouts. Multiplying these page deltas by TV processes would mix two populations and ignore each process’s dirty-page cap.

## Build inputs and deployment constraints

All builds used the Clang 22 and LLD armv7l reference root, softfp and PIC. Both variants of each group use the same sources and feature choices. L983/L1783 build the two Meson library targets, including their common archive. L2504 uses its CMake library target, and L1655 uses its Meson target with generated enumeration sources and the Tizen LLD version fallback patch. L1019, L2068 and L2385 use the source files listed by their library CMake targets; daemon, utility and test code is excluded. Supporting dependencies come from the public ARMv7l RPM catalogs. [Source and tool receipts](evidence/build_receipts.json)

Separate DSOs use ordinary compilation. The merged link uses LTO and binds group-defined functions locally. Its export list preserves the union of unversioned public names except for names used across the group with no other observed importer in the archived TV ELFs. Each link requires all undefined symbols to resolve. This selection cannot establish safety for third-party binaries, symbol interposition, versioned lookup or runtime dlsym.

L983 and L1783 have external consumers of both SONAMEs and separate symbol-version maps. L2504 and L1655 come from independent source packages and version schedules; replacing the L2504 major would also require an ABI migration. L1019/L2068/L2385 have the largest known set of external consumers of the three groups, and L2385 exports versioned names. Any deployment needs forwarding DSOs or a coordinated relink, preserved symbol versions and behavioral tests. The experiment measures linkability and layout only.
