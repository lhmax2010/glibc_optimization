# TV NODELETE and GNU unique census

The archived Task 2 inventory has 270 DF_1_NODELETE objects and eight objects with STB_GNU_UNIQUE definitions. Two carry both. The fixed scanner joined the retained smaps to local ARM shared libraries. **Processes mapping it** counts any matched file mapping in a readable process. Resident RELRO and RW totals include attributed VMAs only. RSS counts pages per process, so shared pages can appear in multiple mappings. Pss gives proportional residency. A dash identifies a mapped library without segment attribution. All product residency intents are **unknown**.

## NODELETE directory and incoming dependency groups

The plug-in or module class covers recognized plug-in, module, engine, converter and HAL directories. The ordinary class includes paths outside these recognized directories. Incoming NEEDED is based on 1,250 retained, parsed ARM DSOs. It uses SONAME, filename and archived path aliases. A colliding name leaves the provider uncertain. A missing incoming edge is a dlopen candidate for follow-up, with incomplete library and executable coverage. An observed incoming edge can also originate in a dynamically loaded parent. Confirm a startup consumer before assigning startup residency.

| Directory class | Observed incoming | Name collision | Unseen incoming |
| --- | --- | --- | --- |
| Plugin or module | 9 | 0 | 179 |
| Ordinary library | 42 | 0 | 40 |

## Compiler and linker comments

Retained copies support .comment inspection for 76 of the 270 archived NODELETE objects and 2 of the eight GNU unique objects. Rows with unavailable copies preserve the Task 2 flags and symbol counts. The comparison below uses the parsed subset and includes supplemental DSOs. The most common GCC and Clang tag pair appears on 77 inspected NODELETE objects and 1,119 other objects. The inspected NODELETE denominator is 78, including two supplemental objects outside the 270 Task 2 rows. The tags do not identify the linker invocation or establish why it emitted NODELETE.

| Comment tags | NODELETE | Other |
| --- | --- | --- |
| GCC 14.1.0, GCC 14.2.0 | 0 | 1 |
| GCC 14.2.0 | 1 | 38 |
| GCC 14.2.0, GCC 4.8 | 0 | 1 |
| GCC 14.2.0, GCC 9.2.0, clang 22.1.8 | 0 | 1 |
| GCC 14.2.0, LLD 20.0.0 | 0 | 5 |
| GCC 14.2.0, LLD 22.1.8, clang 22.1.8 | 0 | 3 |
| GCC 14.2.0, clang 22.1.8 | 77 | 1119 |
| GCC 9.2.0 | 0 | 2 |
| No comment tag | 0 | 1 |
| clang 22.1.8 | 0 | 1 |

## Largest NODELETE files

| Rank | Library | File bytes |
| --- | --- | --- |
| 1 | L173 | 64,222,692 |
| 2 | L170 | 64,075,172 |
| 3 | L174 | 34,639,408 |
| 4 | L1253 | 2,288,744 |
| 5 | L1252 | 1,579,336 |
| 6 | L1530 | 1,161,276 |
| 7 | L1533 | 977,988 |
| 8 | L1578 | 907,648 |
| 9 | L1587 | 536,176 |
| 10 | L2640 | 525,136 |

## Most resident NODELETE mappings

RSS pages are summed across the readable processes. The ranking includes every flagged alias with attributable pages.

| Rank | Library | RSS pages | Private dirty pages | Pss (KiB) |
| --- | --- | --- | --- | --- |
| 1 | L1253 | 2745 | 2520 | 10255 |
| 2 | L1252 | 1173 | 1154 | 4692 |
| 3 | L1530 | 605 | 520 | 2347 |
| 4 | L2113 | 343 | 298 | 1222 |
| 5 | L2112 | 279 | 266 | 1116 |
| 6 | L1539 | 268 | 256 | 1033 |
| 7 | L1533 | 183 | 170 | 712 |
| 8 | L1332 | 173 | 160 | 668 |
| 9 | L2023 | 126 | 105 | 480 |
| 10 | L1538 | 117 | 107 | 428 |

## GNU unique objects

A GNU unique definition creates a potential pin when the runtime lookup binds it. The census records definitions and incoming dependencies. Owners need to confirm actual lookup and intended residency.

| Library | DF_1_NODELETE | GNU unique definitions | Directory class | Incoming NEEDED | Compiler/linker comment | Processes mapping it | RSS pages | Private dirty pages | Pss (KiB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L170 | Yes | 235 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L173 | Yes | 261 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L749 | No | 2 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1197 | No | 2 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1814 | No | 124 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2016 | No | 1 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2032 | No | 13 | Ordinary library | Unseen | GCC 14.2.0 | 1 | 4 | 4 | 16 |
| L2118 | No | 106 | Ordinary library | Observed | GCC 14.2.0 | 105 | 835 | 599 | 3235 |

## Candidate classifications to check with HQ

These mapped aliases carry NODELETE or GNU unique and have no incoming NEEDED observed in the retained set. They are candidates for a runtime load and residency check. The retained DSOs do not establish that a library is dlopen-only, and a GNU unique definition alone does not establish an executed pin.

| Library | Directory class | Static indicator | Mapped processes |
| --- | --- | --- | --- |
| L2545 | Plugin or module | NODELETE | 7 |
| L227 | Plugin or module | NODELETE | 1 |
| L2565 | Plugin or module | NODELETE | 1 |
| L2566 | Plugin or module | NODELETE | 1 |
| L2575 | Plugin or module | NODELETE | 1 |
| L2579 | Plugin or module | NODELETE | 1 |
| L2588 | Plugin or module | NODELETE | 1 |
| L2594 | Plugin or module | NODELETE | 1 |
| L2595 | Plugin or module | NODELETE | 1 |
| L2596 | Plugin or module | NODELETE | 1 |
| L2605 | Plugin or module | NODELETE | 1 |
| L2613 | Plugin or module | NODELETE | 1 |
| L2615 | Plugin or module | NODELETE | 1 |
| L2618 | Plugin or module | NODELETE | 1 |
| L2621 | Plugin or module | NODELETE | 1 |
| L2625 | Plugin or module | NODELETE | 1 |
| L2627 | Plugin or module | NODELETE | 1 |
| L2628 | Plugin or module | NODELETE | 1 |
| L2629 | Plugin or module | NODELETE | 1 |
| L2634 | Plugin or module | NODELETE | 1 |
| L2155 | Ordinary library | NODELETE | 28 |
| L923 | Ordinary library | NODELETE | 2 |
| L1490 | Ordinary library | NODELETE | 1 |
| L1596 | Ordinary library | NODELETE | 1 |
| L2032 | Ordinary library | GNU unique | 1 |
| L2222 | Ordinary library | NODELETE | 1 |

## Full census

| Library | DF_1_NODELETE | GNU unique definitions | Directory class | Incoming NEEDED | Compiler/linker comment | Processes mapping it | RSS pages | Private dirty pages | Pss (KiB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L170 | Yes | 235 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L173 | Yes | 261 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L174 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L210 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L211 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L212 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L213 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L214 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L227 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 2 | 8 |
| L523 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L524 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L526 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L527 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L528 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L529 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L530 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L538 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L540 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L542 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L543 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L544 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L545 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L546 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L547 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L548 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L550 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L552 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L553 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L554 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L555 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L556 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L558 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L559 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L560 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L561 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L562 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L564 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L568 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L571 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L572 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L573 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L574 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L576 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L578 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L579 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L580 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L582 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L583 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L584 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L586 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L587 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L588 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L589 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L590 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L592 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L593 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L594 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L595 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L596 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L598 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L610 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L612 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L614 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L615 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L616 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L617 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L618 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L619 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L620 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L621 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L622 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L631 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L632 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L633 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L634 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L637 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L638 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L639 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L640 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L658 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L665 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L666 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L667 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L668 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L669 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L670 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L671 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L672 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L673 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L674 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L675 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L676 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L677 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L678 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L679 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L680 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L682 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L696 | Yes | 0 | Plugin or module | Observed | GCC 14.2.0, clang 22.1.8 | 41 | 69 | 60 | 248 |
| L699 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L700 | Yes | 0 | Plugin or module | Observed | GCC 14.2.0, clang 22.1.8 | 31 | 41 | 32 | 140 |
| L701 | Yes | 0 | Plugin or module | Observed | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L745 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 4 | 5 | 5 | 20 |
| L749 | No | 2 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L908 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 72 | 92 | 85 | 344 |
| L910 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 10 | 12 | 12 | 48 |
| L911 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 18 | 35 | 22 | 140 |
| L912 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 6 | 12 | 2 | 8 |
| L913 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 6 | 12 | 2 | 8 |
| L915 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 15 | 23 | 14 | 63 |
| L922 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 11 | 17 | 7 | 28 |
| L923 | Yes | 0 | Ordinary library | Unseen | GCC 14.2.0, clang 22.1.8 | 2 | 2 | 2 | 8 |
| L924 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 5 | 10 | 0 | 0 |
| L925 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 6 | 9 | 9 | 36 |
| L926 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L952 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L957 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 29 | 40 | 40 | 160 |
| L958 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 14 | 21 | 20 | 84 |
| L1042 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 4 | 5 | 5 | 20 |
| L1188 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1195 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1197 | No | 2 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1252 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 50 | 1173 | 1154 | 4692 |
| L1253 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 63 | 2745 | 2520 | 10255 |
| L1332 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 96 | 173 | 160 | 668 |
| L1490 | Yes | 0 | Ordinary library | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L1520 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1521 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1530 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 96 | 605 | 520 | 2347 |
| L1532 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1533 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 97 | 183 | 170 | 712 |
| L1538 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 96 | 117 | 107 | 428 |
| L1539 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 96 | 268 | 256 | 1033 |
| L1564 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 2 | 8 |
| L1565 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 3 | 5 | 5 | 20 |
| L1566 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1567 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 5 | 8 | 8 | 32 |
| L1568 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1569 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1570 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1571 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1574 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1575 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1576 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1577 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1578 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 5 | 22 | 22 | 88 |
| L1579 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1580 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1581 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1582 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1583 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1584 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1585 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1586 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1587 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 5 | 83 | 83 | 332 |
| L1588 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1589 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1590 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1596 | Yes | 0 | Ordinary library | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L1814 | No | 124 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L1874 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 2 | 7 | 7 | 28 |
| L1956 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 85 | 110 | 99 | 408 |
| L1988 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 18 | 22 | 22 | 88 |
| L1989 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 19 | 24 | 23 | 96 |
| L1992 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2016 | No | 1 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2023 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 67 | 126 | 105 | 480 |
| L2030 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0 | 89 | 110 | 100 | 400 |
| L2032 | No | 13 | Ordinary library | Unseen | GCC 14.2.0 | 1 | 4 | 4 | 16 |
| L2112 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 43 | 279 | 266 | 1116 |
| L2113 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 55 | 343 | 298 | 1222 |
| L2118 | No | 106 | Ordinary library | Observed | GCC 14.2.0 | 105 | 835 | 599 | 3235 |
| L2131 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2151 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 28 | 41 | 39 | 164 |
| L2152 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2153 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 28 | 41 | 39 | 164 |
| L2154 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2155 | Yes | 0 | Ordinary library | Unseen | GCC 14.2.0, clang 22.1.8 | 28 | 41 | 39 | 164 |
| L2156 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2157 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 28 | 41 | 39 | 164 |
| L2222 | Yes | 0 | Ordinary library | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2233 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 28 | 48 | 42 | 192 |
| L2401 | Yes | 0 | Ordinary library | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2405 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 2 | 8 |
| L2406 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 2 | 4 | 4 | 16 |
| L2545 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 7 | 14 | 14 | 56 |
| L2550 | Yes | 0 | Plugin or module | Observed | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L2551 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2552 | Yes | 0 | Plugin or module | Observed | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2553 | Yes | 0 | Plugin or module | Observed | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L2554 | Yes | 0 | Plugin or module | Observed | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2555 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2556 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2557 | Yes | 0 | Plugin or module | Observed | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2558 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2559 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2560 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2561 | Yes | 0 | Plugin or module | Observed | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2562 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2563 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2564 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2565 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2566 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2567 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2568 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2569 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2570 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2571 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2572 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2573 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2574 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2575 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2576 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2577 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2578 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2579 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L2580 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2581 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2582 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2583 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2584 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2585 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2586 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2587 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2588 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L2589 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2590 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2591 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2592 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2593 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2594 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2595 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2596 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2597 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2598 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2599 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2600 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2601 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2602 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2603 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2604 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2605 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L2606 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2607 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2608 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2609 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2610 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2611 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2612 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2613 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L2614 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2615 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L2616 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2617 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2618 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 2 | 8 |
| L2619 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2620 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2621 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L2622 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2623 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2624 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2625 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L2626 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2627 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2628 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L2629 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 1 | 1 | 4 |
| L2630 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2631 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2632 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2633 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2634 | Yes | 0 | Plugin or module | Unseen | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |
| L2635 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2636 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2637 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2638 | Yes | 0 | Plugin or module | Unseen | Unavailable | 0 | 0 | 0 | 0 |
| L2639 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 19 | 24 | 23 | 96 |
| L2640 | Yes | 0 | Ordinary library | Observed | GCC 14.2.0, clang 22.1.8 | 1 | 2 | 1 | 8 |

[Snapshot and attribution coverage](relro_scan_tv_full.md) · [Track R](../task1/track_r_table_review.md)
