# Product TV RELRO sharing by security domain

These are upper bounds on duplicated private relocation pages. No sharing mechanism or security policy was enabled on TV-C. The two independent sweeps use the existing idle boot and the same boot during 1080p playback. The receipt records a discarded parser attempt and a late playback sweep. Only the repeat at the requested decoder offset enters the tables. The controller verified the dedicated TV’s two private hardware identifiers, confirmed MFC STREAMON in the active media process and waited for video-sink EOS. [Capture receipt](evidence/capture_receipt.json) · [Per-library accounting](evidence/domains.json)

The accepted playback sweep started 300.14 seconds after media-PID-matched MFC STREAMON. The video sink reported EOS after 630.26 seconds. Each sweep visits processes sequentially.

| State | Processes attempted / stable | Nonempty smaps | Credential records | Distinct labels / singleton-label processes | CapEff nonzero / zero | Library paths matched / observed | Sweep (s) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| idle | 326 / 325 | 107 | 325 | 22 / 18 | 267 / 58 | 1267 / 1271 | 20.07 |
| playback | 325 / 322 | 108 | 322 | 22 / 18 | 264 / 58 | 1314 / 1318 | 18.9 |

The credential denominator includes stable kernel threads with readable status and label, even when smaps is empty. A singleton label occurs in exactly one stable credential record. CapEff counts processes with at least one effective capability. Coverage in the next table instead counts processes with an identified image mapping, then those with positive RELRO Private_Dirty in a group with a nonzero bound. A missing credential excludes a mapper from domain-specific bounds. [Join and eligibility](evidence/domain_analysis.py)

| State | Labels used by 1 / 2–5 / 6–20 / 21+ processes | Distinct effective capability masks | Effective capability count × processes |
| --- | --- | --- | --- |
| idle | 18 / 1 / 1 / 2 | 12 | 0 × 58, 1 × 2, 2 × 2, 3 × 1, 4 × 1, 5 × 2, 6 × 2, 9 × 1, 10 × 2, 41 × 254 |
| playback | 18 / 1 / 0 / 3 | 12 | 0 × 58, 1 × 3, 2 × 2, 3 × 1, 4 × 1, 5 × 2, 6 × 2, 9 × 1, 10 × 2, 41 × 250 |

| State | Policy | RELRO ceiling (KiB) | Eligible mappers | Mappers with dirty pages in contributing groups |
| --- | --- | --- | --- | --- |
| idle | D1, non-root and CapEff zero | 15260 | 58 | 35 |
| idle | D2, same effective UID and label including root | 30640 | 107 | 80 |
| idle | D3, unrestricted grouping | 51936 | 107 | 106 |
| idle | D2 sensitivity, CapEff zero including root | 15260 | 58 | 35 |
| playback | D1, non-root and CapEff zero | 15260 | 58 | 35 |
| playback | D2, same effective UID and label including root | 30788 | 108 | 82 |
| playback | D3, unrestricted grouping | 54528 | 108 | 107 |
| playback | D2 sensitivity, CapEff zero including root | 15260 | 58 | 35 |

D1 and D2 partition on the exact pair of effective UID and Smack label. The primary D2 column includes all such groups. The sensitivity column reapplies the capability exclusion from the earlier root-domain design. A full loader admission test also depends on credentials and execution flags beyond CapEff. D3 is a cross-domain mathematical bound. The existing platform decision limits sharing to the same security domain.

For each SHA-matched ARM ELF, the analysis projects relocation destinations into the image’s loader-protected interval at TV addresses. A candidate page must contain writes, all R_ARM_RELATIVE with symbol index zero. For S KiB of eligible pages, N mappers in a group and dirty values dᵢ, the limit is min(S × (N − 1), Σ min(S, dᵢ)). One backing copy remains per group. The cap uses measured RELRO Private_Dirty only. RW Private_Dirty is attributed and reported separately in the ledger. [Task 10 page classification](../task10/evidence/inventory.py) · [Task 18 domain cap](../task18/evidence/domain_ceiling.py) · [Whole-VMA accounting](../../../tools/relro_scan/scan.py)

### Coverage of the four unresolved mapped paths

The follow-up recovered 136 mapped ELF inputs. Four additional library paths could not be tied to readable file bytes and a matching inode. They receive no self-relative page classification. A conservative allowance treats all their read-only private dirty pages as eligible whenever at least two members share a group. This gives a system-level bound for the observed library paths even without the four ELF layouts. [Input recovery](evidence/capture_receipt.json)

| State | Policy | Verified-layout component KiB | Maximum extra KiB | Including unresolved paths KiB |
| --- | --- | --- | --- | --- |
| idle | D1, non-root and CapEff zero | 15260 | 0 | 15260 |
| idle | D2, same effective UID and label including root | 30640 | 0 | 30640 |
| idle | D3, unrestricted grouping | 51936 | 0 | 51936 |
| idle | D2 sensitivity, CapEff zero including root | 15260 | 0 | 15260 |
| playback | D1, non-root and CapEff zero | 15260 | 0 | 15260 |
| playback | D2, same effective UID and label including root | 30788 | 0 | 30788 |
| playback | D3, unrestricted grouping | 54528 | 0 | 54528 |
| playback | D2 sensitivity, CapEff zero including root | 15260 | 0 | 15260 |

## Idle top libraries

| Rank | D1 library | D1 KiB | D2 library | D2 KiB | D3 library | D3 KiB |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | L1253 | 3268 | L1253 | 5848 | L1253 | 9804 |
| 2 | L1252 | 1144 | L1252 | 2376 | L1252 | 3872 |
| 3 | L973 | 448 | L973 | 832 | L185 | 1536 |
| 4 | L983 | 360 | L983 | 780 | L973 | 1408 |
| 5 | L1530 | 348 | L1530 | 744 | L983 | 1128 |
| 6 | L1633 | 340 | L1633 | 540 | L1530 | 1092 |
| 7 | L2420 | 240 | L2420 | 528 | L2420 | 1056 |
| 8 | L1054 | 232 | L1054 | 496 | L1633 | 860 |
| 9 | L1487 | 232 | L1487 | 496 | L1054 | 736 |
| 10 | L1539 | 232 | L1539 | 496 | L1487 | 728 |
| 11 | L1928 | 216 | L1928 | 480 | L1539 | 728 |
| 12 | L2504 | 208 | L2504 | 432 | L1928 | 696 |
| 13 | L2113 | 192 | L2113 | 360 | L2504 | 664 |
| 14 | L2112 | 132 | L01 | 288 | L2113 | 576 |
| 15 | L01 | 124 | L1056 | 264 | L2112 | 432 |

Attributed RELRO / RW Private_Dirty across all recovered images: 98,080 / 21,016 KiB.

## Playback top libraries

| Rank | D1 library | D1 KiB | D2 library | D2 KiB | D3 library | D3 KiB |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | L1253 | 3268 | L1253 | 5848 | L1253 | 10148 |
| 2 | L1252 | 1144 | L1252 | 2376 | L1252 | 4048 |
| 3 | L973 | 448 | L973 | 832 | L185 | 1536 |
| 4 | L983 | 360 | L983 | 792 | L973 | 1536 |
| 5 | L1530 | 348 | L1530 | 756 | L2420 | 1152 |
| 6 | L1633 | 340 | L1633 | 540 | L983 | 1152 |
| 7 | L2420 | 240 | L2420 | 528 | L1530 | 1116 |
| 8 | L1054 | 232 | L1054 | 504 | L1633 | 900 |
| 9 | L1487 | 232 | L1487 | 504 | L1054 | 752 |
| 10 | L1539 | 232 | L1539 | 504 | L1487 | 744 |
| 11 | L1928 | 216 | L1928 | 480 | L1539 | 744 |
| 12 | L2504 | 208 | L2504 | 440 | L1928 | 744 |
| 13 | L2113 | 192 | L2113 | 360 | L2504 | 680 |
| 14 | L2112 | 132 | L01 | 292 | L2113 | 600 |
| 15 | L01 | 124 | L1056 | 268 | L2112 | 456 |

Attributed RELRO / RW Private_Dirty across all recovered images: 102,792 / 24,936 KiB.

These estimates apply to the matched population in each sweep. File changes, ambiguous VMAs, missing records and whole-VMA dirty counters limit attribution. Kernel page dirtiness does not identify which bytes differ. A positive ceiling does not establish equal page contents, a usable common base or incremental Pss savings. [Scanner coverage counters](evidence/domains.json)
