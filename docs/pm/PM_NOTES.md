# PM notes: glibc memory optimization research (public-safe)

Last updated: 2026-12-09. Product names, addresses and internal paths are kept in a separate private note (temp/private/pm_notes_private.md, never committed). Library and process names in this file are aliases.

## Goal and scope
- Reduce resident memory on a 1 GB, 32-bit ARM (armv7l) UHD TV running Tizen. glibc is 2.40 with vendor patches.
- Started from a headquarters (HQ) question: `dlclose()` returns 0 but the library stays mapped, and the heap grows with repeated load/unload. HQ agreed to split the work into Track R (residency) and Track M (memory growth).
- Workstreams: WS1 HQ issue and similar loader issues; WS2 other glibc memory levers; WS3 a better replacement for the low-yield `malloc_trim` idea.

## Roles and rules
- **Roles:** PM: Claude. Development and testing: Codex (main session). Reviewers: Kimi Code, a second Codex session (read-only), Claude Code. Product source: ClineSR on the Native Server only.
- **Branches:** `main` is for research; plain `git pull` / `git push` only. `demo` is for HQ: English only, no AI references.
- **Workspace:** files only in the Codex workspace; delete what is no longer needed. Product source code never leaves the Native Server.
- **Boards:** a board is used only when the PM's task prompt explicitly authorizes it, and only after heavy host jobs finish. RPi4 sessions are capped at 45 minutes and TV sessions at 40. Change no settings, install nothing, clean up afterwards.
- **Public repo:** real product names only in temp/private/. Every experiment commits an evidence pack (per-run JSON, scripts, run order, build identity).
- **Prompts:** give one complete prompt at a time, written in Chinese. Avoid security vocabulary (exploit, corruption, use-after-free, environment snooping, tracing other processes, security bypass terms). If a prompt is blocked, split it into small prompts.

## Task history (main branch)
| Task | Commit | Main result |
| --- | --- | --- |
| 4 | fab472a | Full RELRO sharing analysis of the TV snapshot (about 94 MiB of private RELRO) |
| 5 | b117ab9 | MADV_FREE lazy-free prototype |
| 6 | a428cfc | Product applicability; detector and compiler runtime cost; service consolidation model |
| 7 | 6df7190 | Hydra estimate; first eager-release variants; top-library RELRO; relative vtable synthetic test |
| 8 | c48c2b5 | Budgeted release; public attribution of the two crypto-library RELRO tables |
| 9 | 31c1cb4 | Aged and two-stage release; crypto-library levers at TV addresses; TV checks |
| 10 | ca39a60 | LLVM levers; shared pre-relocated RELRO quantification |
| 11 | (pending) | Shared RELRO prototype on RPi4; product allocator on RPi4 |

## Current findings (rows overlap and are not additive)
1. **Shared pre-relocated RELRO (glibc loader).**
   - Pages whose writes depend only on the library's own load address: ceiling 51 MiB on the TV snapshot (85 MiB with dependency groups).
   - The two crypto libraries (L1253, L1252) are 100% such pages: about 10 MiB and 4.3 MiB.
   - The design keeps RELRO and per-boot address randomization. It needs platform review.
2. **Allocator policy.**
   - The product's eager page release (MADV_DONTNEED on every consolidated free) costs about 10–24 µs per refaulted page.
   - Release phases: free p50 rises from 0.4 to 17 µs. Shared-arena free p99.9 reaches 8.3 ms, against 3.1 ms with release off.
   - A lifecycle trim at a quiescent point recovers 100% of the memory benefit in idle valleys.
   - Aged release keeps 30–70% of the benefit under churn and avoids 74–88% of the extra faults.
   - With eager release on, `malloc_trim` recovers 0. This explains why `malloc_trim` looked useless on Tizen.
3. **Crypto library: two versions.** 46 processes map both. Moving to one version saves about 3.9–4.3 MiB. Smaller levers: loading on first use (about 0.5 MiB), build options (2 pages), table rewrites (8 and 6 pages at TV addresses).
4. **LTO merging of library groups.** 1.2–2.6 MiB per group, about 2–4x the pairwise estimate.
5. **Negative results.**
   - Relative C++ vtables: 0 fully cleaned pages on the TV, because vtables share pages with other writes.
   - LLVM relative lookup tables: gated to 64-bit targets.
   - thorvg: Clang + LLD had 3 written RELRO pages against 2 with GCC + GNU ld. This is a possible LLVM-image regression to check against the GCC image.
6. **Dropped or open.**
   - The sampling detector seems inactive (0 of 15 processes show its reserve).
   - The native hydra estimate does not apply as is: all 19 launcher children use an "other" loader type, still to be identified.

## Corrections already made
- The earlier "3–8x slower" figure was a benchmark artefact (full-touch memset). Report µs per refaulted page instead.
- RELRO table-rewrite ceilings from public builds were overstated. Use TV-address page credits.
- Public-to-TV object attribution needs relocation-sequence alignment (Task 9 B0).

## HQ context
- **HQ's 2027 plan (target '27.3):** ① lazy dlopen; ② dependency split and merge; ③ RELRO structure changes; ④ preload in a common parent, then fork; ⑤ lazy service initialization.
- **HQ's evidence:** mostly RPi4 (Tizen 11) plus a GCC build-flag sweep on thorvg. HQ security review rejected disabling address randomization, `-z norelro`, and prelink + KSM.
- **Policy:** no HQ comment until the PoC is done. The comment will follow HQ's items ①–④ with TV data, then add the allocator findings as item ⑥.

## Next steps
- Task 11: shared RELRO prototype and Pss measurement on RPi4; product loader and libc on RPi4, release switch on and off.
- LLVM vs GCC image comparison of RELRO written pages, with idle and OTT process snapshots. Needs the GCC image once.
- Final product proofs: ClineSR builds product RPMs, they travel by USB, and they are installed on the TV. The procedure is to be written down from the LLVM session.
- ClineSR: identify the "other" launcher loader type.
- Update the demo branch with verified, English-only results when the PoC is done.
