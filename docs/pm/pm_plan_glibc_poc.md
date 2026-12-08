# glibc memory PoC: PM plan (v1, 2026-12-07)

## Roles
- PM: plans tasks, reviews results, owns decisions.
- Developer/tester: Codex (native workspace).
- Independent reviewers: Kimi Code, a separate Codex session, Claude Code. Reviewers read files from the workspace.

## Agreement with HQ (2026-12-07)
- PoC approved: investigate the actual problem library on a matching product image.
- Two separate tracks:
  - Track M: memory growth (where the memory goes).
  - Track R: residency (why a library stays loaded).
- malloc_trim(), compiler option changes and glibc modifications are proposed only where the evidence shows they are needed.
- HQ checks the dlconf implementation and its execution conditions on the target product. We provide supporting material only.
- Exit criteria distinguish libraries expected to unload from libraries intended to remain resident.

## Workstreams
| Stream | Goal |
|---|---|
| WS0 | Workspace baseline; demo-branch compliance (English only, no AI references) |
| WS1 | HQ issue: Track M + Track R on the real library; verify HQ's 12-type residency table against glibc source; fill the gaps; toolchain-level remedies where justified |
| WS2 | New glibc/loader memory reductions across all processes, starting with RELRO / writable-page boundary waste (libthorvg case) |
| WS3 | Stronger reclaim than hand-placed malloc_trim(): existing Tizen call sites, pressure-aware release (MADV_FREE), decay-style automatic release, per-thread cache coverage |

## Exit criteria (per library, agreed shape; thresholds set with HQ)
| Residency intent | Track R pass condition | Track M pass condition |
|---|---|---|
| Expected to unload | Not present in /proc/self/maps and not in dl_iterate_phdr() after all references are released | Per-cycle growth after warm-up within the agreed limit over N load/unload cycles |
| Intended to remain resident | Stays loaded for a documented reason (e.g. NODELETE by design, startup link, NSS module) | No growth across repeated use after the first load (memory plateaus) |

A library is never assumed to be in either class: its intent is recorded from its owner or documentation, and unknown intent is reported as unknown.

## Remedy gate
Each remedy must cite the measurement that requires it:
- library finalize/destructor cleanup: live allocations attributable to the library;
- malloc_trim() at the unload point: freed-but-retained memory that a measured trim returns;
- compiler/linker option: a residency or dirty-page cause that the option removes, verified by rebuild;
- glibc change: a glibc-internal retention confirmed by source and measurement.

## Repository rules
- main: research and development; plain git pull / git push only (no force push, rebase, reset, amend after push, branch/tag create/delete).
- demo: HQ-facing; English only; no AI names or references in names, content, commit messages or trailers; changed only with user approval.
- Workspace: /home/linhao/Toolchain/development/glibc_optimization only; delete unneeded files promptly, only inside the workspace.
- Shared PC: low CPU/memory, one task at a time, armv7l measurements only, builds via GBS, boards only when the user says they are free.
