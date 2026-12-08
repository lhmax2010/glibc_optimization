# F 2 / F 3 Independent validation: report on cessation of door differences

- Date: 2026-09-01
- Range: host-only; no plate-end connections have been established in this round
- Status: **STOPED IN STEP 1 / F 3 **
- Input: Open desensitization `product_cyclic_target_probe_20260814` Original time sequence and keyline
- Independent realization: [`analyze_attribution.py`](../tools/runners/cyclic_fall_attribution_20260901/analyze_attribution.py)

## 1 . Cessation of door ruling

F 2 is the same as the PM 's initial calculation; F 3 's machine direction, R 2 example and median number are also the same, but the `fall_edge` limit given by PM is not consistent with the original sequence and published analyser:

- PM to be validated: `4.166–22.639 s`;
- Independent recalculation: `4.166497–24.460553 s`;
- Source of variance:R 4  is  `24.460553 s` , Greater than R 8  `22.639416 s` .
- The median number is still `19.683240 s`.

This is an inconsistent recalculation of values. The current round does not go into a pseudo-impact audit, a 10-target survey and a revision of the conclusions; it does not modify either the attribution report, the product probe report, the status report or `INDEX.md`, or to replace S2 Harness.

## 2. F 2: barrel migration excluded

The caliber uses only a serviceA adjacent sample to screen `|Δglibc_heap_pd| >= 100 kB`. The opposite step is reported in parallel with the  ⁇  20 % and the broader  ⁇  50 % check the "near-equivalence" to avoid any movement of the random reverse small fluctuations as mirrors.

|Item|Independent recovery|
|---|---:|
|Total threshold steps| 32 |
|Up / Release Step| 18 / 14 |
|`Δother_anon` is the opposite direction.| 2 |
|Two reverse steps `|Δother|/|Δglibc|` | 0.023729 / 0.047414 |
|⁇  20 % Near-complementarity| 0 |
|⁇  50 % Near-complementarity| 0 |
|`Δtotal_pd < 0` in release step| 14 / 14 |

F 2 is therefore set up: 32 has no mirror complementarities; all glibc release steps are accompanied by a total PD drop instead of moving only from glibc-heap to another-anon. Full step-by-step evidence is available at [`serviceA_large_steps.tsv`](../data/raw/cyclic_fall_attribution_20260901/serviceA_large_steps.tsv).

## 3. F 3: definition of audit and recalculation

The original definition of published analyser is:

1. The first sample after `fall_start`:peak below the 90 % threshold (`analyze_cyclic.py:115–118`);
2. `valley`: the smallest PD sample from `fall_start` to the end of the window (`:119`);
3. `fall_edge`:`valley.elapsed - fall_start.elapsed`(`:128`).
4. `peak_band`:`fall_start.elapsed - high_entry.elapsed`(`:127`).

This confirms that `fall_edge` will include the "minimum bottom wait time after release has taken place" in the decline line.

|Round| peak / fall_start / valley (kB) |fall_start was released|Original definition fall_edge (s)|First observations delay upper bounds (s)|
|---|---:|---:|---:|---:|
| R1 | 13272 / 3512 / 3476 | 99.632503% | 18.615723 | 5.429566 |
| R2 | 10068 / 3844 / 3824 | 99.679693% | 19.662990 | 6.077082 |
| R3 | 12612 / 4564 / 3992 | 93.364269% | 5.744246 | 8.590703 |
| R4 | 10708 / 6772 / 4032 | 58.957460% | **24.460553** | 8.698081 |
| R5 | 8176 / 6248 / 4144 | 47.817460% | 4.166497 | 8.497841 |
| R6 | 10392 / 8372 / 4212 | 32.686084% | 19.703490 | 7.861624 |
| R7 | 8396 / 4128 / 4064 | 98.522622% | 20.949599 | 5.223693 |
| R8 | 10044 / 6820 / 4252 | 55.662983% | 22.639416 | 8.910626 |

The last column is defined as the observation of the delay between the time of the first sample entering `PD <= valley + 5% × (peak - valley)`. The eight-wheel range is `5.223693–8.910626 s`, with the median `8.179733 s`. It is the upper end of the completion time under the discrete sample, not the exact real fall duration; for example, `6.077082 s` of R 2 is just across the sampling slot between the peak and the next sample, and can only be located in the slot at the actual time of crossing.

F 3  The main institutional conclusions were supported:R 2  The example is true.  `3844 -> 3824 kB` , Yes.  `fall_start`  Previous Completed  `99.679693%`  release; former  `fall_edge`  Not the time of actual collapse. First observation into the bottom of the valley.  5 % The belts are at the post-peaks.  `5.22–8.91 s` , However, the sampling slot does not allow for the value to be upgraded to an exact mechanism. PM The full eight-round cap was given, but the stop-the-door requirement must be suspended for subsequent revisions.

The full cyclical evidence can be found in [`serviceA_fall_recheck.tsv`](../data/raw/cyclic_fall_attribution_20260901/serviceA_fall_recheck.tsv) and the entry of Hash, the analyser Hash, and the summary can be found in [`summary.json`](../data/raw/cyclic_fall_attribution_20260901/summary.json).

## 4. Not implemented

Due to the inconsistent range of F 3, this round was not implemented:

- Hypocrisy-effect revision of cyclic / plainau / release-ratio;
- (a) A/b/c typographical classification;
- C 1 – C 4, C 2 b and the revised status report v 2.7;
- `product_cyclic_target_probe.md` Untrace and `INDEX.md` Timeline Update;
- `tools/runners/cyclic_s2_20260831/` supplementary.

This work will be resumed after PM has confirmed whether R 4 `24.460553 s` should be included in the compartment.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/cyclic_fall_f2_f3_validation_disagreement_20260901.md)
