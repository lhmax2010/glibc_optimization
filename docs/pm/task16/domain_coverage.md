# Domain coverage of shared RELRO

The three historical stock captures establish the ceiling for a single read-only image shared across all consumers. They also bound what the two per-domain designs can achieve. Task 13 retained real, effective and saved UIDs for each process, but did not record its access-control label. The new stock capture stopped at the hardware identity check. The per-domain figures below therefore pool labels. The exact same-label ceilings and their top-ten rankings remain unknown. [Task 13 capture fields](../task13/evidence/snapshot.sh) · [Repeat session](../task15/system_trial.md#repeat-with-revised-stop-rule)

## Method

For each library and each group, let *S* be its number of qualifying self-relative pages, *M* the number of mappers and *dᵢ* the RELRO Private_Dirty in KiB for mapper *i*. A nonempty group gets the smaller of **4 × S × (M − 1)** and **Σ min(4 × S, dᵢ)**. Each group pays for its own backing copy. The ledger reproduces Task 14's per-library mapper counts, dirty histograms and global ceilings in each capture before applying the UID grouping. [Accounting script](evidence/domain_bounds.py) · [Original ceiling and identity checks](../task14/board_ceiling.md)

1. **Current design.** The historical bound groups equal real, effective and saved UIDs and excludes root. The loader further separates GIDs and labels and excludes capable and secure processes. Pooling otherwise separate groups can raise the ceiling. Only the selected-30 column restricts the estimate to the actual allowlist. [Loader eligibility](../../../patches/shared_relro/0006-arm-system-config.patch)
2. **Current design with root-owned caches.** The bound adds root-to-root sharing. Each root label would have its own cache, while the historical bound pools all root labels. It gives no credit for a root process sharing with a non-root process.
3. **Read-only boot-service images.** All consumers of a library use one group. The calculation assumes identical bytes at the same addresses and charges one copy for each eligible page. It excludes extra service overhead and unused cache allocations. No cross-domain image was deployed or timed in this trial.

## Historical ceilings

The percentages use median captures. The rounded reference of 7.0 MiB is 7,168 KiB. The last column instead uses the exact Task 14 denominator from the corresponding capture. The three designs are alternatives. The table below ranks median ceilings across *all* libraries and breaks ties by alias. For designs 1 and 2 these are rankings of UID-only upper bounds. [Three per-library ledgers](evidence/historical_bounds.json) · [Table generation](evidence/report.py)

| Design | All libraries, KiB (captures 1 / 2 / 3) | Selected 30, KiB | All / 7.0 MiB | All / Task 14 exact ceiling |
| --- | ---: | ---: | ---: | ---: |
| Same non-root UID, labels pooled | 3288 / 3288 / 3292 | 3024 / 3024 / 3028 | 45.9% | 47.0% |
| Same UID including root, labels pooled | 3956 / 3956 / 3960 | 3640 / 3640 / 3644 | 55.2% | 56.6% |
| One read-only image across all consumers | 6992 / 6992 / 6996 | 6528 / 6528 / 6532 | 97.5% | 100.0% |

| Rank | Design 1, alias | KiB | Design 2, alias | KiB | Design 3, alias | KiB |
| ---: | --- | ---: | --- | ---: | --- | ---: |
| 1 | B0135 | 660 | B0135 | 660 | B0135 | 1980 |
| 2 | B0004 | 456 | B0004 | 456 | B0004 | 684 |
| 3 | B0083 | 216 | B0083 | 324 | B0083 | 468 |
| 4 | B0216 | 204 | B0216 | 276 | B0216 | 420 |
| 5 | B0204 | 136 | B0204 | 184 | B0204 | 280 |
| 6 | B0203 | 132 | B0432 | 176 | B0432 | 264 |
| 7 | B0101 | 128 | B0101 | 168 | B0101 | 248 |
| 8 | B0432 | 128 | B0203 | 132 | B0054 | 180 |
| 9 | B0300 | 80 | B0054 | 124 | B0253 | 160 |
| 10 | B0054 | 76 | B0253 | 108 | B0275 | 156 |
