> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# Periodic decline factor v 2: Hypothetical correction and product table survey

- Final date: 2026-09-01
- Range: host-only; no plate-end connections have been established in this round
- Input: three sets of publicly dissensitized original time series and their published analysers; lack of S1 baseline, extracting 10 line from local complete originals according to mandate, lias/PID/glibc baseline to compact evidence and not disclosing other fields
- Independent realization: [`analyze_attribution.py`](../tools/runners/cyclic_fall_attribution_20260901/analyze_attribution.py), [`audit_phenotypes.py`](../tools/runners/cyclic_fall_attribution_20260901/audit_phenotypes.py)
- Historical connection: the minflt stopdoor record of v 1 is kept at [`cyclic_fall_mechanism_attribution_20260831.md`](cyclic_fall_mechanism_attribution_20260831.md); F 2 / F 3 is kept at [`cyclic_fall_f2_f3_validation_disagreement_20260901.md`](cyclic_fall_f2_f3_validation_disagreement_20260901.md)

> ** 2026-09-01 C 3 Review Follow-up:** `enlightenment` Crossing a and b: Freeze
> 10 %1 is `79.2 kB` and automatically withdraws `120 kB` while the PID section retained floor
> `+1736 kB`; retreating is only the `6.912442%` of retaied. Amending a priority classification to
> **a+b Double Label**: `120 kB` Autorepeated by countersign, `+1736 kB` floor enter
> L 6 candidate registration. `` is fixed in the classification to withdraw 10% to floor (dissatisfactory)
> A decimal level; `6.912442%` not achieved. Synchronize the `proven automatic return' alarm, which must still be used for M 7 before entering trim
> Proves that allocator is idle in floor. The original label expression is kept in Git history.

## 1. Summary of the award

1. `ServiceA`  Eight rounds. glibc-heap  Private_Dirty  Fall to  `4032–9796 kB` , median  `6212 KiB` . No, not in the same window. zram  `orig`  Positive growth, process  `majflt`  Always.  `167` .The rerouting is excluded..
2. 32 `|Δglibc_heap_pd| >= 100 kB` does not have mirrors that are similar to, and close to, the other-anon; 14/14 release steps total PD drops simultaneously. The barrel migration explanation is excluded.
3. `fall_edge` has published the waiting time for the “first fall from 90%” to the “lower end of the window.” `4.166497–24.460553 s`, medium `19.683240 s`, is the result of this definition, not the release time.
4. The first observation of delays in entering the `valley + 5% × (peak-valley)` belt after the official replacement caliber is peak: `5.223693–8.910626 s`, medium `8.179733 s`. It is the first observation of the upper world ** in the nominal 1 s time series**; collecting overrun allows the actual adjacent slot to be maximum of `6.077082 s` and cannot be upgraded to an accurate mechanism.
5. `ServiceA`  The periodic amount is L 6  Counter-signation: Pages are up to or above peak  9  s The first observation is basically gone. The only thing that can be used is to make a difference. L 6  The candidate is the valley bottom. P 0   `3464 kB`  Present. R 8   `4252 kB`  `+788 kB`  Residues. smaps Can’t tell between them. live/bin Properties.

## 2.

### 2.1 Eight-wheel Peak Valley and Exchange Exclusion

Both zram and faults take the cumulative counter margin of the same round of peak up to valley thereafter.

|Round| peak / valley / P-V (kB) | zram orig Δ (B) | zram used Δ (kB) | majflt Δ |
|---|---:|---:|---:|---:|
| R1 | 13272 / 3476 / 9796 | 0 | 0 | 0 |
| R2 | 10068 / 3824 / 6244 | 0 | 0 | 0 |
| R3 | 12612 / 3992 / 8620 | 0 | 0 | 0 |
| R4 | 10708 / 4032 / 6676 | 0 | 0 | 0 |
| R5 | 8176 / 4144 / 4032 | 0 | 0 | 0 |
| R6 | 10392 / 4212 / 6180 | -262144 | -256 | 0 |
| R7 | 8396 / 4064 / 4332 | 0 | 0 | 0 |
| R8 | 10044 / 4252 / 5792 | 0 | 0 | 0 |

R 6  The only zram The change is...  `orig`  and  `used`  Same-segregated, not supported swap-out. None zram Stepping forward. `ServiceA`  PID Constant,  660  Nothing.  `NA` , sample  0 – 659  Continuous, excluding the reduction in leave resulting from the resumption of the process and absence.PM ”Announced per round  1.1 – 2.1  Thousand minflt”Statements; Formal reservations  10 %→ 90 % Increase Value As  `698–10613` , No more whole-wheel windows minflt As an additional sign of the rise..

### 2.2 F 2: Detachment drum migration excluded

|Checkpoint|Repetitive value|
|---|---:|
| `|Δglibc|> = 100 kB ' adjoining| 32 |
|Up / Release Step| 18 / 14 |
|`Δother-anon` is the opposite direction.| 2 |
|Two reverse steps `|Δother|/|Δglibc|` | 0.023729 / 0.047414 |
|⁇  20 /  ⁇  50 % Near-complementarity| 0 / 0 |
|`Δtotal_pd < 0` in release step| 14 / 14 |

So glibc declines are not the only path to the same page mirrors moving into other-anon. Aggregation smaps can support "the pages in the classification really disappear, and are not replaced or drums moved" but cannot be used in `systrim`, `heap_trim`, arena discard, and apply direct `madvise` / `munmap`. This paper uses "glibc return" for the mechanism category without claiming that a specific call has been directly observed.

## 3. F 3: Decline along false and official replacement calibres

Published scripts are defined as: `fall_start` is a sample that for the first time was less than 90 %excursion; `valley` is the minimum value from that point to the end of the wheel window; `fall_edge = valley_time - fall_start_time`. The following is calculated roundly.

|Round| peak / fall_start / valley (kB) |% released by fall_start|Original definition fall_edge (s)|First observation of 5 % band delay upper bounds (s)|
|---|---:|---:|---:|---:|
| R1 | 13272 / 3512 / 3476 | 99.632503% | 18.615723 | 5.429566 |
| R2 | 10068 / 3844 / 3824 | 99.679693% | 19.662990 | 6.077082 |
| R3 | 12612 / 4564 / 3992 | 93.364269% | 5.744246 | 8.590703 |
| R4 | 10708 / 6772 / 4032 | 58.957460% | 24.460553 | 8.698081 |
| R5 | 8176 / 6248 / 4144 | 47.817460% | 4.166497 | 8.497841 |
| R6 | 10392 / 8372 / 4212 | 32.686084% | 19.703490 | 7.861624 |
| R7 | 8396 / 4128 / 4064 | 98.522622% | 20.949599 | 5.223693 |
| R8 | 10044 / 6820 / 4252 | 55.662983% | 22.639416 | 8.910626 |

Falling forms are rounded up: old  `fall_start`  Points, R 1 /R 2 /R 3 /R 7  Released  93.4 %– 99.7 %, R 4 /R 5 /R 6 /R 8  Only about.  32.7 %– 59.0 %.So the expression ”sliding back” is no longer used; the common fact is that eight rounds are in place. peak after**First observation ≤About  9  s**Achieved  `PD <= valley + 5% × (peak−valley)` .The last column is bound by discrete samples, only up the time frame..

## 4. Hypothetical impact audit

### 4.1 cyclic analyser

|Published|Decision|Basis and treatment|
|---|---|---|
|glibc Peak, valley and P-V|Steady.|peak It’s the biggest one in the cycle., valley It’s the smallest.. F 3  The change is the time-scale explanation for the lowest drop point, and does not change the range of observations.. `6212 KiB`  Medium and  `4032–9796 kB`  Reservations to scope.|
|Valley Horizontal and P0  ⁇ R 8 `+788 kB`|Steady.|Reliance on valley values instead of using valley time as a completion point; R 7 also remains on the back, and the trend is still less rigidly monotonous.|
|Middle edge `3.406 s`|Not contaminated with the false shadow.|Low/high entry only, no `fall_start` tail window; still restricted above discrete sampling.|
|Peak Time and Preface Key Association|Not contaminated with the false shadow.|Peak selection occurred before fall/valley.|
|`fall_edge` in rotation with `19.683240 s`|** Revocation of the long-term explanation**|The minimum value of the tail window is positioned to include the valley floor in the drop line. The value is only maintained as the back-up record of the old algorithm.|
|`peak_band` in rotation with `4.682 s`|** Contaminated**|The right boundary is the first discrete sample of 90 per cent; the sample may have collapsed over a large section and cannot be interpreted as the real peak presence of a long time.|
| valley elapsed/timestamp |Values can be reviewed, semantics limited|It is the lowest point of the window, not the moment of release.|
|`other_at_glibc_valley`, at the same time other drops and shares|Values are subject to review, procedural interpretation is limited|The later glibc minimum drop point is aligned; it cannot be used to describe the moment when the real collapse is completed. The other-anon itself is very poor and does not depend on that drop point.|

The “Decreasing along 19.683” interpretation was thus formally withdrawn as a long time-long interpretation of release, as was the proposal for the “delay of approximately 20 s trigger trim” hook in v 2.5. The alternative is:** release at the post-peak level of approximately 9 s was substantially completed (the initial observation of the 1 s series)**.

### 4.2 planau and release-rateo analyser

|Analyzer|Whether there is a min-over-tail / polar drop point edge|Published numeric processing|
|---|---|---|
| `product_plateau_probe_20260814/analyze_plateau.py` |No. Use glibc Peak, adjacent wheel peaks and 5 % of the sentencing platform for each stage|(b) `2360 kB` of `ServiceH[ServiceK]` remains only as the height of the platform** above**. 2 s rough sample, 154 overrun, maximum interval `7.576596 s` continues to limit short peaks and intra-wheel drops.|
| `product_release_ratio_timeseries_20260814/analyze_timeseries.py` |No. Maintaining running peak/trough with stable PID section, creating a drawdown event with 10 % baseline door; not extrapolating the length of the edge from the trough time|Do not cancel the same number; the min/max, step/scan tags in the paragraph are retained. The PID switch for `ServiceH` is still mandatory and cannot cross the PID puzzle.|

Not to be affected by this F 3 pseudonym does not mean that there are no data quality restrictions: plateau is a 2 s multiple-target rough sample; release-ratio representative actions are limited. These two sets of evidence are used for table-screening and are not used for precise release times.

## 5. Tenth Target Table Census

Strictly classifier retains three original syntaxes:

- `a` self-recycling: the PD that reaches the probe has a response door dropped, and the window zram `orig` has no positive growth, `majflt=0`; this is L 6 counter-sign.
- `b` Stays: the response door reaches the response door 's retain/ platform; if a mass exists, the two are marked by a fraction, instead of a priority level that wipes out the remaining floor. `` is fixed as 10 % (less than a decimal level) of automatically falling to retain the door; the whole cannot be considered as stable b when the door is reached.
- `c` No response: PD constant byte; maintain exclusion.

In order to avoid forced classification, `N` (non-zero fluctuations, but below the freeze response door) and `U` (PID, Zram/majflt or cross-probate pattern). Release-ratio follows the S1 baseline 10 % door (no new PD for S1 only after restart), retained height takes only the first drop of the last paragraph of the PID; plateau follows the end value of P0 5 %. There are no result-based thresholds.

### 5.1 release-ratio Primary screening target 10

|Objective|Classification|maximum decrease (kB)|zram orig  ⁇  / majflt  ⁇  (maximized down window)|Conclusions|
|---|---|---:|---:|---|
| `AppProcD` | N | +56 / 36 | -2523136 B / +7 |Less than 10 % Door, not creating L 6 side|
| `ServiceE` | c | 0 / 0 | 0 / 0 |300 does not change by byte, excluding|
| `AppProcB` | N | +280 / 8 | 0 / 0 |Below the gate|
| `ServiceH` | b | +580 / 8 | 0 / 0 |PID created only in the new PID section after restart; no PID comparison|
| `cynara` | N | -4 / 4 | -10903552 B / 0 |Below the gate|
| `AppProcA` | N | 0 / 4 | 0 / 0 |Below the gate|
| `systemd` | N | +24 / 0 | 0 / 0 |Single but below the door.|
| `enlightenment` | **a + b** | **+1736 / 120** | -1761280 B / 0 |`120 kB` Autoreversion is only the `6.912442%` of retaied: withdrawal weight excluded, `+1736 kB` rollor candidate; alarm: automatic return capability confirmed|
| `buxton2d_worker` | b | +376 / 0 | 0 / 0 |Stand-in candidate for the ladder|
| `ServiceD` | b | +408 / 0 | 0 / 0 |Stand-in candidate for the ladder|

### 5.2 plateau cross-checking of all targets (2 s rough sample)

|Objective|Consolidated classification|P 0 / 5 % Gate (kB)|Maximum Increase / End Value - P 0 / Maximum Decline (kB)|Main evidence explanation|
|---|---|---:|---:|---|
| `AppProcD` | N | 30036 / 1501.8 | 244 / -252 / 1120 |Non-Byte constant, but all below 5 % door|
| `AppProcC` | N | 15348 / 767.4 | 0 / -340 / 352 |Below the gate|
| `AppProcB` | N | 10540 / 527.0 | 4 / -340 / 376 |Lower than the door and drops the window containing zram/ majflt growth|
| `ServiceA` |a + b residue| 2932 / 146.6 | 8828 / +340 / 8736 |1  s cyclic Main evidence confirmation cycle self-recovery; only P 0 →R 8  valley  `+788 kB`  As candidate|
| `ServiceD` | N | 9512 / 475.6 | 136 / +136 / 0 |Single but below the door.|
| `ServiceE` | c | 8772 / 438.6 | 0 / 0 / 0 |Plateau and cyclic remain the same bytes|
| `ServiceL` | N | 6436 / 321.8 | 32 / -44 / 76 |Below the gate|
| `ServiceH[ServiceK]` | b | 11240 / 562.0 | **2360 / +1864 / 792** |Platform height `2360 kB` is the top candidate; 1 s cyclic floor still net `+868 kB`|
| `ServiceB` | U | 3508 / 175.4 | 1420 / +380 / 1040 |plateau drops windows containing zram `+1085440 B`, majflt `+31`; cyclic is not stable|
| `ServiceC` | N | 3932 / 196.6 | 80 / +44 / 44 |Below the gate|

The public code is used for each of the different probes only for the contract interpretation; the same string is not automatically considered to be the same life cycle as a cross probe except for the four objectives for which cyclic orientation evidence exists. For the complete target-by-target field, see [`release_ratio_phenotypes.tsv`](../data/raw/cyclic_fall_attribution_20260901/release_ratio_phenotypes.tsv) and [`plateau_cyclic_crosscheck.tsv`](../data/raw/cyclic_fall_attribution_20260901/plateau_cyclic_crosscheck.tsv).

## 6. C 1 –C 4 Final

### C 1: Cyclops of the cycle

The `ServiceA` peak is an automatic return category for glibc-heap classification pages: real fall, zram no positive growth, majft zero per diem, total PD synchronized decline, other-anon no mirror migration. Releases are first observed in `≤ 9 s` after Peak are essentially complete; wheel collapses are different and no longer referred to as “sliding back”. The polymer calibre cannot further determine the exact percentage of `systrim`, `heap_trim`, arena discard or `munmap`. v 2.5 § 5.3's “Posssible rate remaining in bin”.

### C 2 / C 2 b: Counter signal and time correction

PD can be followed by L 6 counter-signs: the cyclical weight has been removed from the private dirty page collection and can no longer be considered to be the presence of the active trim. S 3 has been abolished and both options were previously not accepted. `19.683240 s` retains only the end-window count of the old algorithm, and withdraws its "release time" interpretation and "delayed about 20 s trigger trim" proposal; replaces with "release completed within `≤ 9 s` after release (the upper limit of sampling)".

### C 3: L 6 Product Side Candidate Migration

The candidate should read:

1. Retain table type: release-ratio/retained floor, and `ServiceH[ServiceK]` platform height; of which `enlightenment +1736 kB` is a+b double tag floor (also confirmed with `120 kB` automatic evacuation capability) and `ServiceH[ServiceK] 2.36 MB` is the visible top of the platform, neither of which is equivalent to allocator idle bytes.
2. `ServiceA` Valley Bottom Residues: P 0 `3464`  ⁇  R 8 `4252 kB`, `+788 kB`; smaps cannot distinguish between live/bin only as candidates for M7 certification.
3. Existing batch treatment release phase:  `malloc_info`  Confirmed free Enter unsorted/rest, and PD The main evidence for the phase that did not automatically decline.

(b) Revoke the phrase “one `ServiceA` cyclical mass is greater than all previous Top-5 conservative estimates”; the cycle valley is not a comparable L6 presence.

### C 4: S 2 New location

S 2 has been frozen as **bin ' s graph-based baseline**: about 6.4 MiB enters the rest/unsorted, 16/16 cycle without automatic PD decline. It no longer assumes the contract for the reproducing product `ServiceA` PD Peak Valley, nor does it pass the old `19.683 s` indicator. S3 if reinstated must be re-established around the confirmed presence and the new M7/cost contract, and cannot run directly using the original language.

## 7 . - The evidence.

- [`serviceA_large_steps.tsv`](../data/raw/cyclic_fall_attribution_20260901/serviceA_large_steps.tsv): F 2 32 major steps;
- [`serviceA_fall_recheck.tsv`](../data/raw/cyclic_fall_attribution_20260901/serviceA_fall_recheck.tsv): Rounded fall_start released ratio, old fall_edge and the New Upper World;
- [`summary.json`](../data/raw/cyclic_fall_attribution_20260901/summary.json): F 2 / F 3 Summarized and entered Hashi;
- [`definition_audit.json`](../data/raw/cyclic_fall_attribution_20260901/definition_audit.json): Three sets of analysers defined and Hash;
- [`release_ratio_baselines.tsv`](../data/raw/cyclic_fall_attribution_20260901/release_ratio_baselines.tsv) :From local complete  10  Sensitization S 1  baseline.
- [`release_ratio_phenotypes.tsv`](../data/raw/cyclic_fall_attribution_20260901/release_ratio_phenotypes.tsv), [`plateau_cyclic_crosscheck.tsv`](../data/raw/cyclic_fall_attribution_20260901/plateau_cyclic_crosscheck.tsv): 10 target main screens cross-checked with plateau/cyclic.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/cyclic_fall_mechanism_attribution_v2_20260901.md)
