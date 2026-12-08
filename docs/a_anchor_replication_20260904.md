# S 4 A Two ELF Repeat Experiment (2026-09-04)

> This section is written before any plate-end connection, but there was no external certificate of "contract submission + independent pre-label" at the time.
> So, press it.  2026-09-04  PM Final decision is commonly referred to as**Re-opening of fixed contracts**, Not pre-registration. Before implementation.  `main`  is
> `01f9bb651e04ba3b0ad9a0d93cf5d044d51da4c8`; shall not change matrix, sequence, sequence based on measured values
> Thresholds, polymers or old observations are included.
> `<TEST_BOARD_IP>`.

## 1. Re-speculation of fixed contracts

### 1.1 Purpose & No Variable

This round is only measuring [S4 A Release in a moment](s4_reference_and_retention_trim_20260901.md).
Explaining [GBS Heavy baseline](gbs_rebaseline_20260903.md)
The only A/mixed with the outside. Freeze parameters are kept word for word:

```text
--threads 4 --seed 20260813 --warmup 5 --duration 20 --idle 15
--idle-trim --post-trim-ops-per-thread 4096 --live-set 4096
--idle-release 50 --release-order high
```

profile Only allowed  `mixed`  Or the warehouse freezed.
[`medium_1k_16k.hist`](../tools/runners/s4_retention_20260901/medium_1k_16k.hist); each cell continues
Collect internal JSON, 4-phase malloc_info XML, external 1 smaps sequence, pre/post glibc head PD,
The recycling rate, trim/refault time-consuming with defaults, exit status. The round records dmesg, zram, swaps and governor.

Two ELF expectations SHA read-only
[`deliverables_manifest.json`](../tools/reproduce/deliverables_manifest.json):

- frozen:`dca27ec8a027356c3eea2962d936d06e688351499ce56a7c66aa69cd1ea761fd`.
- GBS:`88667139f69aac0e2b729a5ea62d7d6d14ba400dd9eb609fc25dfc5824efcffa`.

### 1.2 12 grid matrix and fixed order

The ELF source is rotated according to the following table; reruns, changes in order or elimination of samples are not permitted.

| order | ELF | profile | rep |
|---:|---|---|---:|
| 01 | frozen | mixed | 1 |
| 02 | GBS | mixed | 1 |
| 03 | frozen | medium-only | 1 |
| 04 | GBS | medium-only | 1 |
| 05 | frozen | mixed | 2 |
| 06 | GBS | mixed | 2 |
| 07 | frozen | medium-only | 2 |
| 08 | GBS | medium-only | 2 |
| 09 | frozen | mixed | 3 |
| 10 | GBS | mixed | 3 |
| 11 | frozen | medium-only | 3 |
| 12 | GBS | medium-only | 3 |

### 1.3 Two or one award algorithm

The basic statistical unit is `{ELF × profile}` three recovery rates
`(pretrim_glibc_pd_kb - posttrim_glibc_pd_kb) / pretrim_glibc_pd_kb × 100%`.
Compute `min / median / max / range=max-min` per group; two ELF distribution ranges by closed space
`[min,max]` judges that end-point interfaces are also folded. Values are more consistent with unformatted double-precision values.
Rounded to 6 decimal places.

- **H-L subpath:** All four `{ELF × profile}` ranges are `≤1.5 pp` and for mixed,
  Medium-only two profile, prozen/GBS median absolute difference `>1.5 pp` and equal of two closed compartments
  Do not fold. After hit, a new anchor list for the GBS split is published, with the center being the three-digit repetitions of the GBS for this round.
  Semi-wide fixed `4 pp`; the current anchor point for frozen remains unchanged from the `49% ±4 pp` belt.
- **H-V amplifier:** One group of range `>1.5 pp`, or frozen/GBS closed areas of any profile.
  Total observations combined after hit by profile: three times each of the current routings plus previous frozen/GBS each
  Registered A observation for `n=8/profile`; centre is a combined median with half width
  `max(4 pp,  max-min)`, two construction paths are shared. Previous observation fixed to frozen
  `mixed 51.074077% / medium-only 50.387886%`, GBS
  `mixed 55.243785% / medium-only 50.535918%`, sourced from
  [S4 A Table](s4_reference_and_retention_trim_20260901.md) and
  [GBS A Table](gbs_rebaseline_20260903.md).
- ** Edge scenario:** H-L, H-V stopped when they were not satisfied, only submitted the current round of data and pending reports; did not change the acceptance contract,
  Do not announce GBS correction.

H-V gives priority to the two rules: if there is a high variance within the group or if any problem crosses the ELF, it is possible that the H-V rules will be replaced by the H-V rules.
You cannot be classified as H-L at the same time. After hitting H-L or H-V, you can re-evaluate the previous GBS heavy baseline with the corresponding new belt;
The previously adopted subparagraphs deterministic, validity, B and gst do not run and do not rewrite.

### 1.4 Identity, Health and Stop Door

- Identity gate: `uname -r` includes `rpi4`; `uname -m` is strictly `armv7l`; BUILD_ID
  `tizen-unified-toolchain_20260814.092727_tizen-headed-armv7l`.
- Environmental gate: `glibc-2.40-1.6.armv7l`, MemTOTAL falls within the existing limit of about `8117408 kB`;
  `id -u=0`, 4 nuclei governor, `/opt/usr`.
- Work directory fixed to `/opt/usr/glibc_memopt/a_anchor_replication_20260904/`; all plate commands
  It must be determined with a remote `RC=...` and `DONE_*/FAIL_*` that there is no trust in the SDB self-exit code.
- Initial 4 nuclear governor must be `schedutil` with a run-time unified to `performance` and all exit paths restored
  `schedutil` is reviewed. Two ELF and histogram SHA are verified before and after the delivery.
- stability-monitor v 2  FOR THE FIELD OF CERTAIN CONVENTIONAL: `cpu.relative` , Process basename
  `alloc_bench.armv7l`, windows strictly belong to the above-mentioned 12 grid, with a maximum of 1 and a maximum of 12; matching items
  You must file it individually, check it, clean it up by precise path and review it. Over and above the window, there are more single cells than 1, the total number
  More than 12 may be attributed but the reasons do not match are hard to achieve. No warning is given to `REGISTERED/NOT-EVALUATED`.
- dmesg OOM/LMK, zram three increments, remote exit, JSON/XML resolution, puller manual, work directory cleanup
  or governor restores any failure and immediately ceases the correction of the award and subsequent file.

## 2. Enforcement record

### 2.1 pre-door and product identity

Only one formal execution, `2026-09-04T12:01:16+0900` to
`2026-09-04T12:09:29+0900`. The three-fold identity and environment portal reads:

```text
6.12.80-arm-rpi4-v7l
RC=0
DONE_UNAME_R
armv7l
RC=0
DONE_UNAME_M
NAME=Tizen
VERSION="11.0.0 (Tizen11.0/Unified)"
ID=tizen
VERSION_ID=11.0.0
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
ANSI_COLOR="0;36"
CPE_NAME="cpe:/o:tizen:tizen:11.0.0"
BUILD_ID=tizen-unified-toolchain_20260814.092727_tizen-headed-armv7l
RC=0
DONE_OS_RELEASE
glibc-2.40-1.6.armv7l
RC=0
DONE_GLIBC_RPM
MemTotal:        8117408 kB
RC=0
DONE_MEMTOTAL
0
RC=0
DONE_ROOT_UID
```

Both host input and backboardend files SHA-256 equals the registered value of manifest: frozen
`dca27ec8a027356c3eea2962d936d06e688351499ce56a7c66aa69cd1ea761fd`, GBS
`88667139f69aac0e2b729a5ea62d7d6d14ba400dd9eb609fc25dfc5824efcffa`. See in plain text
[`execution_gates.txt`](../data/raw/a_anchor_replication_20260904/execution_gates.txt). I'll see you in the ID chain.
[`deliverables_manifest.json`](../tools/reproduce/deliverables_manifest.json).

### 2.2 Order, Collection and Health Gate

Controls output `DONE_CELL_<cell>`, 12/12 g `bench_rc=0`, `sampler_rc=0`, each external
1 s series is 41 point; the order of execution is exactly the same as § 1.2, without running, changing or removing. Full pull-back
JSON, 48 phase XML, external sequences, command records, dmesg and humans by resolution, size and Hash
Check; complete pieces are left in local `board_results` and are available as requested.

|Health|Actual|Decision|
|---|---:|---|
|dmesg increment / OOM-LMK hit| `0 / 0` | PASS |
|zram original/compressed/used incremental| `0 / 0 / 0` | PASS |
|Trim / maximum majflt| `0 / 0` | PASS |
|Recovery 4 KiB Alignment| `12/12` | PASS |
|End| `schedutil 4/4` | PASS |
|Work Directory / Our Process / Liveddump| `ABSENT / 0 / 0` | PASS |

Status-monitor from `0` to `12`: each fixed contract coincides with the corresponding PID/ELF
`cpu.relative` livedump, not exceeding the temporary upper bounds of "1 per cell, total 12". 12 files are all archived and accurate
Clear the path and review the remaining `0`, so the v 2 known-alert waiver is recorded as `EXPECTED`; this only proves the trigger,
Window and homeer can be reproduced and do not constitute a cause or proof of non-harm.
[`health.json`](../data/raw/a_anchor_replication_20260904/health.json).

## 3. 12 results and awards

### 3.1 Level result

Main recovery rate denominator is pre-trim glib heap PD; full field includes released payload, recycled/released,
Trim/refault papers and external sequence statistics, see
[`a_cells.tsv`](../data/raw/a_anchor_replication_20260904/a_cells.tsv).

| order | ELF | profile | rep | pre → post PD (KiB) |Recovery (KiB)|Recovery/pre (%)| trim (ms) | refault min/majflt |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | frozen | mixed | 1 | 107336 → 50028 | 57308 | 53.391220 | 15.885352 | 1703 / 0 |
| 2 | GBS | mixed | 1 | 110296 → 52224 | 58072 | 52.651048 | 13.882167 | 1602 / 0 |
| 3 | frozen | medium-only | 1 | 104520 → 53280 | 51240 | 49.024110 | 12.433130 | 3045 / 0 |
| 4 | GBS | medium-only | 1 | 100608 → 47532 | 53076 | 52.755248 | 13.140815 | 3125 / 0 |
| 5 | frozen | mixed | 2 | 109396 → 51484 | 57912 | 52.937950 | 14.683315 | 1595 / 0 |
| 6 | GBS | mixed | 2 | 111132 → 53224 | 57908 | 52.107404 | 14.966092 | 1512 / 0 |
| 7 | frozen | medium-only | 2 | 105260 → 51152 | 54108 | 51.404142 | 13.671278 | 3073 / 0 |
| 8 | GBS | medium-only | 2 | 105268 → 51788 | 53480 | 50.803663 | 13.027408 | 3213 / 0 |
| 9 | frozen | mixed | 3 | 108404 → 53184 | 55220 | 50.939080 | 13.805778 | 1654 / 0 |
| 10 | GBS | mixed | 3 | 108324 → 50032 | 58292 | 53.812636 | 15.182352 | 1729 / 0 |
| 11 | frozen | medium-only | 3 | 100516 → 52432 | 48084 | 47.837160 | 12.318019 | 3095 / 0 |
| 12 | GBS | medium-only | 3 | 109304 → 53468 | 55836 | 51.083217 | 12.692926 | 3071 / 0 |

### 3.2 Fixed contract award

| ELF × profile | n | min (%) | median (%) | max (%) |Extremely bad (pp)|
|---|---:|---:|---:|---:|---:|
| frozen × mixed | 3 | 50.939080 | 52.937950 | 53.391220 | **2.452140** |
| GBS × mixed | 3 | 52.107404 | 52.651048 | 53.812636 | **1.705232** |
| frozen × medium-only | 3 | 47.837160 | 49.024110 | 51.404142 | **3.566982** |
| GBS × medium-only | 3 | 50.803663 | 51.083217 | 52.755248 | **1.951585** |

Four groups of extremely different `>1.5 pp` have been independently satisfied with H-V; in addition, two profile closed frozen/GBS
Both fold. Mixed has only `0.286902 pp`; medium-only is `2.059107 pp`, but between
Still overlapping. Therefore, the H-L 's "Dyedic-specific, low-group internal differences" premise is not valid, and the only decision according to the fixed rule is
**H-V:A anchor difference was previously underestimated**.
[`decision.json`](../data/raw/a_anchor_replication_20260904/decision.json), four groups.
[`group_summary.tsv`](../data/raw/a_anchor_replication_20260904/group_summary.tsv).

### 3.3 v 4 Common anchor belt

Press profile to merge 6 times with previous frozen/GBS, for a total of `n=8/profile`. Semi-wide.
`max(4 pp, )`:

| profile |Merge min-max (%)|Merge Middle (%)|New Half width (pp)|frozen/GBS common belt (%)|
|---|---:|---:|---:|---:|
| mixed | 50.939080–55.243785 | **52.794499** | **4.304705** | 48.489794–57.099204 |
| medium-only | 47.837160–52.755248 | **50.669791** | **4.918088** | 45.751703–55.587879 |

This is the mechanical result of the full observation of the H-V branch on 12, written before the establishment of the company, but due to the absence of an independent pre-demarcation label, it is not possible to find a single label.
The evidence level is reset only as a fixed contract. `acceptance_bands.json` is raised to v 4; the original "n = 1 anchor"
The current limitation label is thus withdrawn.
The historical single value in the original S 4/GBS report continues to be a time-line fact; this old limitation is the source of registration available
[`review_fix_20260903.md` P1-7](review_fix_20260903.md).

## 4. Synchronize conclusions with documents

### 4.1 v 4 calibration belt and GBS status

Archived derivative with v 4 replayed [GBS Full Matrix](gbs_rebaseline_20260903.md): GBS A/mixed
`55.243785%` fell into `52.794499% ±4.304705 pp`, A/media-only `50.535918%`
`50.669791% ±4.918088 pp`. previously adopted bytes, page alignment, majflt,
PASS; gst p 99
The direction is still REPORT_ONLY. Structured Re-entry output `OVERALL PASS` is only a sample of the same belt
It is located in a zone marked with its own participation, not independently certified.
I'll see you in a minute.
[`gbs_v4_recheck.tsv`](../data/raw/a_anchor_replication_20260904/gbs_v4_recheck.tsv).

** 2026-09-04 Final Revision: withdrawal of “GBS re-baseline adopted” and “GBS as HQ preferred L 2 path”.**
The GBS observation is involved in the construction of the v 4 centre and semi-wide, so v 4 is a calibrated belt and can no longer be certified with the same batch of observations
Independent pass. RPM NVR # Three ELF SHA # identity chain on board Hash is still in place; however, path priority
Keeps the frozen message as the default, the GBS is a candidate for certification for help-out. The value of the band is the same.

** 2026-09-04 helped-out Follow-up Award:** The final revision above remains in its current state, and ** 4 continues to refer only to
“Calibration tape./tag Four cells fixed and not involved in the construction of the belt GBS-only Authentication  4/4  It fell into the belt.,
This is the independent closed GBS heavy baseline and restores its HQ preferred path; no help-out data are used to modify the centre or half width.
See [`gbs_heldout_validation_20260904.md`](gbs_heldout_validation_20260904.md).

### 4.2 Contract change of boundary

- Change A anchor rate tolerance differentials only;B,gst,deterministic, Validity Gates and status-monitor
  The regular registration of v 2 has not changed.
- A recovery bytes is still not a certainty; and seed isna-no nailing assigned. v 4 is reset with a fixed contract
  Merges the distribution of absorption layouts/operating differences.
- Temporary registration of 12 for the current round of status-monitor applies only to 12 cells in this report and does not extend to regular S 4
  workflow.

## 5.

The board is located at
[`tools/runners/a_anchor_replication_20260904/`](../tools/runners/a_anchor_replication_20260904/),
Orders, historical observations, H-L/H-V algorithms and alarm windows
[`fixed_contract.json`](../tools/runners/a_anchor_replication_20260904/fixed_contract.json).
Freezing parameters are based on § 1.1. Full display on board:

```sh
bash tools/runners/a_anchor_replication_20260904/run_a_anchor_host.sh \
  --ip <TEST_BOARD_IP> \
  --output board_results/a_anchor_replication_20260904/workflow \
  --frozen /path/to/frozen/alloc_bench.armv7l \
  --gbs /path/to/gbs/alloc_bench.armv7l
```

The decision can only be recalculated in the host minutes by means of a compact public file and verified by word:

```sh
tmp=$(mktemp -d)
python3 tools/runners/a_anchor_replication_20260904/analyze_a_anchor.py \
  --replay data/raw/a_anchor_replication_20260904/a_cells.tsv --output "$tmp"
cmp "$tmp/group_summary.tsv" data/raw/a_anchor_replication_20260904/group_summary.tsv
cmp "$tmp/decision.json" data/raw/a_anchor_replication_20260904/decision.json
```

There are two types of acceptance:

- **Determinative/validity:** Executing identity, sequence, ELF SHA and RC/DONE must be accurately matched; 12 has been successful;
  4 KiB aligning; majflt, Zram three increments to OOM/LMK; 0; the alarm strictly matches the temporary window
  ; final directory, process, livedump does not exist and governor is `schedutil`.
- **Consistency/decision:** A recovery bytes or single recovery rates are not required to be consistent; unmodified § 1.3 rules are required
  Rejudge. Current v 4 co-laces are mixed `52.794499% ±4.304705 pp`, media-only
  `50.669791% ±4.918088 pp`; A trim still requires a single `<20 ms` and does not act as a hook price figure.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/a_anchor_replication_20260904.md)
