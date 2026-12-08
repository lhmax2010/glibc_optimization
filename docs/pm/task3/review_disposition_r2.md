# Task 3 round-2 review disposition

Each reviewer has an independent ID sequence. Accepted translation findings remain open where the Part B audit could not validate the full file. Archived allocation traces and the scanner join were replayed locally. [Demo audit](../task5/demo_repair_report.md)

| Reviewer | ID | Disposition | Verification and action |
| --- | --- | --- | --- |
| Kimi | T3-K01 | Accepted | The general warm-up previously selected the resident baseline in the harness. Intended-resident comparisons now start at cycle 1 and its control uses that same baseline. |
| Kimi | T3-K02 | Accepted | Section headers match the old bracket-row pattern. The scanner now limits tags to the comment dump. A regression covers the two adjacent formats. |
| Kimi | T3-K03 | Accepted | The earlier debug RPM link contained the dated snapshot ID. The report now uses the public reference directory and retains exact provenance locally. |
| Codex | T3-01 | Accepted | The prior default skipped cycles 2–5. The resident gate and control window now start at cycle 1. |
| Codex | T3-02 | Accepted | The earlier BSS join rejected a read-only file-backed edge. The join now accepts a confirmed RELRO VMA at the writable load's file edge. Synthetic regression covers this case. The 1,250-ELF rejoin reproduced the published totals. |
| Codex | T3-03 | Accepted | The section-header pattern previously polluted tags even on an ELF without a comment dump. The parser and tagged fixture now enforce the dump boundary. |
| Codex | T3-04 | Accepted | The original review ledger still listed completed items as deferred. Updated ten dispositions against commit `e13c181`. |
| Codex | T3-05 | Accepted | The wrapper's absolute-path restriction prevented `-N`. The wrapper now accepts a bare name with that flag and checks the path form before invoking the harness. |
| Codex | T3-06 | Accepted | Frozen `docs/system_level_before_after_20260908.md:1012–1013` requires the median of paired reductions. The demo wording at 4b0dea4:991–992 reverses the rule. The full translation failed the Part B validation and this remains open. |
| Codex | T3-07 | Accepted | Frozen `docs/demo_narrative_20260901.md` reports a negative net effect and zero RSS reduction for the control. The current translation dropped the sign and changes the meaning in its explanation. This remains open with Part B. |
| Codex | T3-08 | Accepted | Frozen acceptance intervals, the visibility formula and the four gates disagree with the replacement-glyph text in the translated files cited on review line 16. The affected translations remain open with Part B. |
| Codex | T3-09 | Accepted | Frozen `docs/demo_reproduction_guide_20260901.md:18–21` denies hardware-identity proof. The translated statement remains open with Part B. |
| Codex | T3-10 | Accepted | The operational commands and version range differ in the cited versions. These translations remain open with Part B. |
| Codex | T3-11 | Partly accepted | The earlier P0 evidence contains literal receipts. The new work protects identities in the edited report and leaves the historical P0 scope intact. |
| Claude | T3-01 | Accepted | The audit confirmed 85 numeric/unit failures and 13 verdict-count failures among the surviving demo paths. Three English originals were restored. The mixed-language retranslation remains open. |
| Claude | T3-02 | Accepted | Arena footprint can remain constant while in-use bytes grow. A separate `uordblks` net/slope gate now catches that case. |
| Claude | T3-03 | Accepted | The public sources have no enabled prelink branch and the top 20 link at zero. Their linked-address comparison now reads N/A. The report separates symbol and relative relocations and leaves product behavior pending. |
| Claude | T3-04 | Accepted | Real comment strings are parsed only after the comment dump header. The scanner regression supplies both section headers and comments. |
| Claude | T3-05 | Accepted | Filtering the full census found 26 matches, including L2155. The table now includes all 26. |
| Claude | T3-06 | Accepted | The relative-vtable hypothesis now states the C++ ABI compatibility requirement. |
| Claude | T3-07 | Accepted | The committed analyzer reproduced the 95 historical survivors and 760 requested bytes. The report now gives the replay command and states the cross-section condition and open-phase timing. |
| Claude | T3-08 | Accepted | Public Tizen glibc (tizen_base `d560c22199256bfa7e581e28534aaafa9ec5cddf`) walks the list linearly at `elf/dl-lookup.c:364–379`. Updated the attribution and Track M. |
| Claude | T3-09 | Accepted | The C locale bypassed the desired locale path. The fixture now selects a usable non-C locale or reports no candidate. Selection was compiled and remains unmeasured on the reference image in this round. |
| Claude | T3-10 | Partly accepted | The in-use gate has its own net and slope limits. The existing common smaps step/net limits remain because separate resident thresholds were outside the agreed fixes. |
| Claude | T3-11 | Partly accepted | Added scanner cases for comment scope, prelink markers and RELRO-backed BSS. The trace parser was checked against the archive. Host scalar checks verified the slope and control-window parser. ARM gate exit-code testing remains open in this round. |
| Claude | T3-12 | Accepted | Updated the ten historical findings closed by `e13c181`. |
| Claude | T3-13 | Accepted | The demo TV report now removes binary-path pairings and substitutes aliases for the cited processes. Other mixed-language files remain in the Part B queue. |
| Claude | T3-14 | Accepted | Scanner replay has 78 inspected NODELETE objects, including two supplemental objects. The census names the denominator explicitly. |
| Claude | T3-15 | Accepted | A regression covers the prelink section and dynamic markers. The replay still finds zero marked libraries within the retained inventory. |
| Claude | T3-16 | Accepted | Named the measured finding D4 and added the public-Tizen-only product deferral in both Track M and the dlconf scope note. |
| Claude | T3-17 | Accepted | The caller fallback is in `elf/dl-sym-post.h:20–30` on public Tizen glibc (tizen_base `8f08a7e30396822a8d969d357822a6ffd56b43fb`). Added the missing anchor to both Track R files. |
