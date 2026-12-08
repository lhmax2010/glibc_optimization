# Periodic decline mechanisms attributed to independent review: cessation of disagreement reports

- Date: 2026-08-31
- Range: host-only; no plate-end connections have been established in this round
- Status: **STOPED AT STEP 2 **
- Input: Open dissensitization source `product_cyclic_target_probe_20260814/raw/timeseries.tsv` and `key_timeline.tsv`
- Independent realization: [`recompute_cyclic.py`](../data/raw/cyclic_fall_mechanism_attribution_20260831/recompute_cyclic.py)

## 1 . Stop the door conclusion

The following three duplicates of the PM 's main value chain are consistent:

1. `ServiceA`  Eight rounds. glibc-heap  Private_Dirty  Peakfall Valley to  `4032–9796 kB` , Medium  `6212 KiB` .
2. Full Window zram  `orig`  Only once.  `-262144 B`  Change,  `used`  Sync  `-256 kB` , No positive growth..
3. The `majflt` window is strictly `167 -> 167` for `ServiceA`, with eight-wheel peaks to the valley and an overall round increment of 0.

Therefore, the exclusion chain “which is not caused by the exchange of observed zrams” is established.

But... PM ”As per round rises  1.1 – 2.1  Thousand minflt”Compared to actual wall-clock Inconsistent heavy subparagraphs:

- ** full round of **minflt increment for each actual 60 s rotation is only `11197–12660`;
- Press PD excursion 10 %→ 90 % Definitions, **Upward** minflt Increase  `698–10613` .
- The more extensive upper limit of the peak of the wheeled sub-border is only `857–10652`.

`20967`  From Original nominal  `stage=R1`  The end of the head is decreasing. smaps overrun, nominal R 1  Extensioned to Actual R 2  Raise segment and include R 2  Peak Point. nominal R 8  ♪ And only get ♪  `1`  individual minflt.The calibre cannot be interpreted as “eight rounds of each upswing”. This is a clear disagreement, and therefore is suspended in accordance with mission discipline.:**No 10-target tabular survey implemented, no status update reported to v 2.7 , Not written C 1 –C 4 , The index of project conclusions was not updated.**

## 2. Independent duplicate caliber

The solver does not read old derivative tables or old analytical scripts. The steps are:

1. Start of the `actual_epoch_ns - target_offset_s - lateness_ms` plan for independent reconstruction of collator;
2. (a) The division of R 1 – R 8 by the frozen `60,120,...,480 s` offset, starting with the last sample of each round brought into the boundary;
3. The first maximum value within the glibc PD and the first minimum value after the valley bottom;
4. zram, Minflt, majflt all use cumulative counters in the same line to make endpoints that do not exceed PID;
5. Upward faults + ”Access to” excursion  10 % One last point before you.→First time achieved  90 %”Calculate.

Open input corresponds to the number of rows of the original local complete and to all fields except the `target/comm` aliases. Open input SHA-256:

```text
fc0d39e4e8a4ddc7fdc068291fdb82310b53939cc43fb94123f262a4e38776ae  timeseries.tsv
ec676e9abac5fb8951f2805df62ae14c394d00902fd8cf14b7a98718749f6344  key_timeline.tsv
```

## 3. ServiceA is recalculated on a rotational basis

Both zram and faulters are the increments of the sub-peak of the cycle to the bottom of the valley; the “wholly round minflt” is the increase at the end of the actual wall-clock 60 s cycle.

|Round| peak / valley / P-V (kB) | zram orig Δ (B) | zram used Δ (kB) | majflt Δ | minflt 10%→90% |roundminflt|
|---|---:|---:|---:|---:|---:|---:|
| R1 | 13272 / 3476 / 9796 | 0 | 0 | 0 | 10613 | 11531 |
| R2 | 10068 / 3824 / 6244 | 0 | 0 | 0 | 9339 | 12660 |
| R3 | 12612 / 3992 / 8620 | 0 | 0 | 0 | 698 | 11538 |
| R4 | 10708 / 4032 / 6676 | 0 | 0 | 0 | 959 | 11197 |
| R5 | 8176 / 4144 / 4032 | 0 | 0 | 0 | 1082 | 11434 |
| R6 | 10392 / 4212 / 6180 | -262144 | -256 | 0 | 768 | 11783 |
| R7 | 8396 / 4064 / 4332 | 0 | 0 | 0 | 9615 | 11816 |
| R8 | 10044 / 4252 / 5792 | 0 | 0 | 0 | 5477 | 11496 |

R 6 's only zram change occurs at the same sampling interval, `orig` and `used` are decreasing in the same direction; the entire window does not have zram moving in the same direction. The negative change may come from swap-in or swap slot but does not support PD being replaced; the direction is the opposite of the evidence required for swap-out.

## 4. Three recalculated against target.

The following is a list of `P-V /  minflt /  majflt` per round. ChannelLoader and ServiceB's Peak Valley zram increments are the same as R 6 for `-262144 B / -256 kB`; WebRuntime's Peaks Point overlaps with the Peak Valley zram's increase being 0. The global negative step is still the same sample 339  ⁇  340 event.

|Objective| R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 |
|---|---|---|---|---|---|---|---|---|
| `ChannelLoader` | 420/4823/0 | 588/4521/0 | 380/4535/0 | 424/4715/0 | 448/5217/0 | 380/4510/0 | 564/4471/0 | 388/4404/0 |
| `ServiceB` | 100/224/0 | 4/359/0 | 36/218/0 | 16/375/0 | 0/89/0 | 40/103/0 | 0/154/1 | 12/151/0 |
| `WebRuntime` | 0/0/0 | 0/0/0 | 0/11/0 | 0/1/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 |

`ServiceB`'s only majflt increment is in R 7 as a whole, but the glibc PD COD `P-V=0` is still 0 for Peak Valley; it does not explain `ServiceA`'s cycle decline. The glibc PD of `WebRuntime` is unchanged by word on 660 points.

The full 32 line endpoint, the difference between risk/ peak/ valley papers and zram is found in [`cyclic_rounds.tsv`](../data/raw/cyclic_fall_mechanism_attribution_20260831/cyclic_rounds.tsv).

## 5.

|Mixing factors|Independent inspection|Result|
|---|---|---|
|Zram, the sting.|Scan 659 adjacent sample differentials|0 positive steps; negative steps for only one `orig=-262144 B / used=-256 kB`|
|NA / Sample missing|Check 2640 rows, four targets 660 rows, sample 0 – 659 continuum|`NA=0`, sample number unfilled|
|PID Change|NA PID|All four targets are single PID, change 0|
|Process restarting false down|PID Constant and Counters Unreset|Exclude|
|Nominal status drift|Heavy with actual epoch and schedule|Exists;collarator reports 555 overrun, maximum adjacent interval `6.077082 s`|
|zram does not synchronize with target lines|Check the system counter for the same sample 4 target by line|consistency;system counters only take any target rows|

The collection did not lose nominal sample, but the high overrun deprived the "sample number by number" of the wall-clock rotation; this is the source of the minflt disagreement. See [`cyclic_quality.json`](../data/raw/cyclic_fall_mechanism_attribution_20260831/cyclic_quality.json) for a full summary of quality.

## 6. Level of evidence for the procedural award

This round can be concluded that the drop in the glibc-heap agent PD of `ServiceA` did not accompany the zram growth or the process majflt, so the observed decline was not formed by swap-out.

The current round cannot be based solely on the aggregation smaps sequence to `systrim`, `heap_trim` or a specific glibc call. The current classification combines `[heap]` and the anonymous mapping of the arena form with glibc-heap proxy; the stabilization PID excludes restart, but read-only polymer data cannot be distinguished from brk contraction, secondary-heap discard, application of direct `madvise` / `munmap` or classification internal projection life cycle. Further write "non-replacement" as "directly proven by a glibc automatic return path" and evidence is too strong.

The current ruling is therefore:

- ** Replacing the exclusionary chain: established;**
- **minflt rises per round along 1.1 – 2.1,000: not valid**
- **glibc automatic return: the explanation most consistent with the available proxy evidence, but not yet a direct proof of the specific function path;**
- ** Following revision of conclusions: no implementation at the door.**

## 7 . - The evidence.

- [`recompute_cyclic.py`](../data/raw/cyclic_fall_mechanism_attribution_20260831/recompute_cyclic.py): Independent solver;
- [`cyclic_rounds.tsv`](../data/raw/cyclic_fall_mechanism_attribution_20260831/cyclic_rounds.tsv): Four objectives, eight rounds of complete recalculation;
- [`serviceA_fault_boundary_comparison.tsv`](../data/raw/cyclic_fall_mechanism_attribution_20260831/serviceA_fault_boundary_comparison.tsv): Real rotation, upwards against non-minal stages;
- [`cyclic_quality.json`](../data/raw/cyclic_fall_mechanism_attribution_20260831/cyclic_quality.json): NA, PID, sampling interval, zram step and full window options.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/cyclic_fall_mechanism_attribution_20260831.md)
