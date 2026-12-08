> Public archive description: application/process name is used with an alias; host side path is dissensitized and plate-run path is maintained.

# `malloc_info` Full Page Capacity Estimator Validation (2026-09-04)

> 2026-09-07 Revision by Final Award: Harmonized with B 2 as 2026-09-04
> The `20260905` of the path is maintained as a historical task mark, which does not represent the date of execution. The estimate is the round host is recalculated.
> Not a new measurement the following day; input XML, verify numbers and conclude unchanged.

- Scope: Only existing XML values and existing recovery values are recalculated; this section does not connect to the test panel and does not produce new measurements.
- Achieved: [`trimmable_estimator.py`](../tools/analysis/trimmable_estimator.py)
- Public input list: [`cases.tsv`](../data/raw/trimmable_estimator_20260905/cases.tsv)
- Full derivative table: [`validation.tsv`](../data/raw/trimmable_estimator_20260905/validation.tsv)

## 1. Methodology and calibration

Yes, each of the arenas of `malloc_info`, read only under `<sizes>`
`<size from="…" to="…" total="…" count="…">`. The page size is fixed to `P=4096 B`.
Set a single free block length of `s`:

- The worst starting address is aligned, and the full number of pages below the block is
  `max(0, floor((s-(P-1))/P))`.
- It is desirable to align the full page line with `floor(s/P)`;
- The lower boundary of each sector takes `from`, the upper boundary takes `to`, multiplied by `count × P`; isna-by-doesna and the global balance.

The parser also validates `count × from ≤ total ≤ count × to` and separates `<unsorted>`
`total` as a diagnostic. Main estimate does not quietly incorporate `<unsorted>` into `<size>` calibres. Output includes isna
with total; this is only "geometric whole page capacity under unknown address" and is not `malloc_trim(0)` recovery projection.

## 2. Validation set and results

The following table is defined as “estimated decrease”; KiB is all `1024 B`. S 4 B repeats the same three times, verbatim, in the table.
Keep each XML/actual pair without medium masking the duplicate. All original XMLs are followed as compact input
[`xml/`](../data/raw/trimmable_estimator_20260905/xml/) enters the library.

|Source/Class|`<size>` Estimated Lower – Upper (KiB)|Measure recovery (KiB)|Below/upstream error (KiB)|It's in the compartment.|
|---|---:|---:|---:|---|
| enlightenment E1 | 2272–8044 | 272 | +2000 / +7772 |Yes|
| S4 A mixed | 6692–8732 | 53448 | -46756 / -44716 |Yes|
| S4 A medium-only | 1984–2508 | 54040 | -52056 / -51532 |Yes|
| S4 B mixed rep1–3 cycle 1 | 0–0 | 4496 | -4496 / -4496 |No (3/3)|
| S4 B mixed rep1–3 cycle 2 | 0–0 | 5332 | -5332 / -5332 |No (3/3)|
| S4 B medium-only rep1–3 cycle 1 | 0–0 | 5124 | -5124 / -5124 |No (3/3)|
| S4 B medium-only rep1–3 cycle 2 | 0–0 | 5252 | -5252 / -5252 |No (3/3)|

A total of `15/15` strict pairing observations fall outside the zone. The deviation is not a one-way deviation that can be corrected by a factor: E 1
Even the lower bounds are higher than the actual `2000 KiB`, while the `14/14` observations of S 4 are lower than the actual boundary.

### 2.1 two unfealable authentication gaps

- S 2 freeze parameter is `--trim-at none`; two of its cycle 1 valley XML can be deciphered but has no trim call.
  There is therefore no "known measured recovery" pair. The list labels them as `no_trim_invoked` and does not impersonate zero calls
  `0 KiB` recovery certification.
- gst trim-cost wheel collected only `reclaim_probe` smaps JSON, not `malloc_info` XML; first round
  Trim is measured for recycling, but no input is required for this algorithm. The list is marked `xml_not_collected`. This is the verification overlay
  Gap, not from other loads to repair XML.

## 3. Failed mode and award

The failure of the estimate is due to insufficient information and not to errors in page extraction:

1. XML does not have an empty block address to know the real page boundary; `from/to` can only form a loose geometric boundary for a wide barrel.
2. `<size>` does not cover top chunk, and the MB level release of S 4 B is still mainly `<unsorted>`; hence the main calibration will
   Systematically underestimates these cells. Simple integration of `<unsorted>` does not solve address, adjacent block consolidation and top/arena
   Qualifications are lacking.
3. `malloc_trim` can discard the physical page while retaining allocator chunk/arena metadata; conversely, geometrically
   The entire page does not represent that the page already exists, can be returned from the current arena or can be reflected in the main stack Private_Dirty.
4. E 1 wide barrel `975353–3919425 B` provides only two blocks of polymeric space, which makes the upper boundary fundamentally loose; it's about
   `5.84 MiB rest` and `272 KiB` are not capable of elimination by block-size histograms.

** Decision: The estimater cannot be used as a quantitative condition for the use of the door for the product, nor is it recommended to freeze the threshold.** It can be used offline.
Note that there is a potential whole page capacity in the histogram and a difference in the caliber of `<size>` / `<unsorted>`; the opening door is still required
“M 7 characterization + actual trim calibration with the same target/same + cost door”, no substitute for the actual A/B estimation range.

## 4 .

Repository and Python 3 only:

```sh
python3 tools/analysis/test_trimmable_estimator.py
python3 tools/analysis/validate_trimmable_estimator.py \
  data/raw/trimmable_estimator_20260905/cases.tsv \
  --output /tmp/trimmable-validation.tsv
cmp /tmp/trimmable-validation.tsv \
  data/raw/trimmable_estimator_20260905/validation.tsv
```

Expected: host test `OK`, `cmp` silently and exit code 0. Algorithms certainty is at the same XML/page size
Bottom and upper bytes; recovery is measured in the target running-time state, without a running differential. This report is host-only.
Do not define the receipt and acceptance entry for the board-end governor, zram or dmesg.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/trimmable_estimator_20260905.md)
