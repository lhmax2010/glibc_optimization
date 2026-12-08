# GBS Board Heavy Baseline (2026-09-03)

> ** Stop door conclusion: failed, not corrected. ** On `<TEST_BOARD_IP>`, three extracted from GBS RPM
> After full execution of S4 + gst workwork, S 4 A/mixed anchor is `55.243785%` exceeding fixed contract
> `49% ±4 pp` upper bound `53%`. The receiver is structured to `FAIL`. This round does not run again, does not modify the receiving tape.
> The GBS path continues to be “host built closed and boarded to the baseline for adjudication”, and the frozen items remain the L 2 formal baseline.

This report only registers the implementation completed before the door was stopped, the workflow deficiency repair and site restoration.
Retained in local `board_results/gbs_rebaseline_20260903/` and available as requested; not provided due to stop door trigger
`data/raw/` adds the current round of compact measurements and does not modify the RADEME, the Reattendance Guide or the path priorities of the climate.

## 1. Freezing of contracts and implementation entrances

No changes in specifications and statistical calibres were made during the current round:

- Before implementation `main` is `0aa1a3d09959b4b1bc37cf31524a7c1e8edd8f8f`;
- S 4 A/B follows [S4 Freeze specification](s4_reference_and_retention_trim_20260901.md);
- gst, repeat [gst Freeze specification](gst_trim_cost_20260901.md);
- (a) Receiving and inspection of [`acceptance_bands.json` v3](../tools/reproduce/acceptance_bands.json) as the sole machine contract;
- The GBS RPM build-up identity is from [`deliverables_manifest.json` v2](../tools/reproduce/deliverables_manifest.json).
  The construction source is also found in [`build_summary.json`](../data/raw/gbs_package_20260903/build_summary.json);
- The only official implementation portal is [`reproduce.sh board`](../tools/reproduce/reproduce.sh), this round selected
  `gbs_build_sha256`:

```sh
bash tools/reproduce/reproduce.sh board \
  --ip <TEST_BOARD_IP> \
  --output <LOCAL_BOARD_RESULTS>/workflow_retry2 \
  --artifact-dir <LOCAL_GBS_BUNDLE> \
  --artifact-source gbs
```

`workflow_retry2` is the first time that a complete matrix has been taken after repairing the workflow defects that were exposed on the site and results in the implementation of the acceptance results;
In the first two instances, the full acceptance results that could be used for the award were not produced; see § 3.

## 2. Pre-institution door and product identification chain

### 2.1 Original language of identity and environment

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
```

Additional preflight hard door is also fully passed: `id -u=0`, 4 governor file available, `/opt/usr`
Available; S 4, gst consulter and each cell echo `RC=0` and corresponding `DONE_*`.

### 2.2 RPM → ELF → manifest

|Level|Identity|Check this round before delivery.|
|---|---|---:|
| RPM | `glibc-memopt-tools-1.0.0-1.armv7l`, `32956 B` | SHA-256 `efad4a0d202785f8c201977fd8aef35752af1bddde163f1063151621e0ac4e0e` |
| `alloc_bench.armv7l` | RPM `/usr/bin/alloc_bench` | `88667139f69aac0e2b729a5ea62d7d6d14ba400dd9eb609fc25dfc5824efcffa` |
| `gst_loop_decode.armv7l` | RPM `/usr/bin/gst_loop_decode` | `7549f309fd26da2d2aff3e36772fecdceb9394931b0f74d597788dc645fcc034` |
| `reclaim_probe.armv7l` | RPM `/usr/bin/reclaim_probe` | `e71d4aa59dffe9027ec58c2cef88a899facdbf295df82a882a58e611daef4d31` |
| `small_320x240.mp4` |Local Retained Media, Non RPM Content| `3df34a234c69d51d543aed8d379aa0e18fe01839e20ac213a1b3061acb67f72d` |

The three ELFs are consistent with the `gbs_build_sha256` bytes of the climate, the media and the media are the ones that are the ones that are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the ones who are the
`frozen_sha256` is the same; workflow pushes to check SHA at the end of the plate again. RPM corresponds to the source code
Commit to `20ab8c80d7b357254542dd841212ed8d7e7085c8`, builtroot as
`clang-22.1.8-1.6.armv7l` / `glibc-2.40-1.6.armv7l`. The above registration values are from
[`deliverables_manifest.json`](../tools/reproduce/deliverables_manifest.json), not rewriting this round.

## 3. Workflow execution record and first class discovery

|Implementation|Coverage|Result and recovery.|Root causes and repairs|
|---|---|---|---|
| `workflow` |S 4 complete in full; stopped in S 4 status snapshot|Autorestore `RC=0 / DONE_WORKFLOW_RECOVERY`; two S 4 A livedump first pull back Hashi and then clean up by precise path|**D 1 **: remote `awk` quote sign error; change to shell parameter to initiate the interception of SHA.**D 2 **: solver accepts only members of the ZIP root directory, while the actual is `*.dump_reason` / `*.info.json` with prefixes; add a suffix matching and still requires the sole member.|
| `workflow_retry1` |S 4 full-size completed; failed when the whistleblower classification is known, gst manual aborted after initial start|Autorecover success; an archived but omitted livedump is completed by precise path and no review exists|**D 3 **: `sdb` Succession Clearing List, which was transferred within the cycle, stdin, swallows the next path; all `sdb` calls for a unified redirection `</dev/null`.**D 5 **: S 4 status failed only after the end of the entire workload; now S 4 Cleaning and governor was restored. Aborting to avoid continuing work that is not valid for approximately two hours, not data selection, after the known failure of the S4 Health Gate.|
| `workflow_retry2` |First complete completion of S4 10 and gst 6 to generate JSON acceptance|2 S 4 A registration alarms filed, cleaned, reviewed; gst no new alarms; all work catalogue clean-up, governor restored|JSON correctly gave `FAIL` but the top script misprinted `OVERALL PASS` and returned 0. **D 4**: POSIX Pipe returned `tee` to cover up the receiver 's non-zero status; it was taken first and the command was dropped/showed and returned as it was.|

D 1 – D 5 has host return coverage: non-empty livedump directory snapshot, real Tizen prefix, clean loop
stdin quarantine, S 4 failure before the order door that started at gst, and the command "Exited but Exited 7"
Status confirmed..D 4  The original contradiction is that the same log first appeared.
`OVERALL FAIL` and subsequently added `OVERALL PASS` by mistake; the award has always been based on
`acceptance_result.json`  `outcome: FAIL`  and the semantics of the exit after repair.

## 4. S 4 Case-by-case result with acceptance v 3

### 4.1  A Group anchors (various)  `n=1` , denominator is pre-trim heap)

Published value from [S4 A Group Results](s4_reference_and_retention_trim_20260901.md),
Receiving and Inspection has been brought from [`s4_a_anchor_reclaim_pct`](../tools/reproduce/acceptance_bands.json).

| profile |Release anchor|GBS reality pre  ⁇  post/ recycling|GBS recovery rate|Fixed contract belts| trim |Decision|
|---|---:|---:|---:|---:|---:|---|
| mixed | `51.074077%` | `112476 → 50340 / 62136 KiB` | **`55.243785%`** | `45%–53%` | `13.573371 ms` |**FAIL: Super-Supreme 2.243785 pp**|
| medium-only | `50.387886%` | `105240 → 52056 / 53184 KiB` | `50.535918%` | `45%–53%` | `12.762907 ms` | PASS |

A group of trims is twice below `<20 ms` when they delay the door. Mixed failed without using "historical incomparable" or
After-action tape coverage; it alone is sufficient to trigger the cessation of the current round.

### 4.2 B Group

Dissemination centre and cycle-by-cycle reference from [S4 B Group Table](s4_reference_and_retention_trim_20260901.md)
& Open [`b_cycles.tsv`](../data/raw/s4_retention_20260901/b_cycles.tsv). The official file door is
3 Repeated Median `mixed 81.661264% ±5 pp`, `medium-only 84.446566% ±5 pp`; `none`
It's contrast, not trigger trim.

| profile / arm | rep |Two-cycle recovery `KiB`|Repeat median recovery/release|Trim Middle `ms`|Next cycle Minflt / majflt|Issue values by cycle `±1024 KiB`|
|---|---:|---:|---:|---:|---:|---|
| mixed / valley | 1 | `4496 / 5332` | `81.661264%` | `1.425260` | `1678 / 0` | PASS |
| mixed / valley | 2 | `4496 / 5332` | `81.661264%` | `1.439907` | `1678 / 0` | PASS |
| mixed / valley | 3 | `4472 / 5320` | `81.353708%` | `1.238139` | `1678 / 0` | PASS |
| mixed / none | 1 | `0 / 0` | `0%` | `0` | `327 / 0` |Contrast|
| medium-only / valley | 1 | `5124 / 5252` | `84.446566%` | `1.238445` | `1557 / 0` | PASS |
| medium-only / valley | 2 | `5124 / 5252` | `84.446566%` | `1.161315` | `1557 / 0` | PASS |
| medium-only / valley | 3 | `5120 / 5144` | `83.535378%` | `1.121796` | `1557 / 0` | PASS |
| medium-only / none | 1 | `0 / 0` | `0%` | `0` | `92 / 0` |Contrast|

The median three repetitions are `81.661264%` and `84.446566%`, both in line with the distribution centre; 12 is valid
Recycle all `4096 B` alignments, release point trim max `1.587648 ms < 5 ms`.

Positive payload also passed by by bytes: mixed with `5742256 / 6566672 B`, medical-only
For `6288384 / 6293504 B`, with [`acceptance_bands.json`](../tools/reproduce/acceptance_bands.json)
The value is the same. The recovery bytes is based on v 3 and is not part of the certainty.

## 5. gst results

Release batch-by-peer values for public [`repetitions.tsv`](../data/raw/gst_trim_cost_20260901/repetitions.tsv).
See [gst Freezing rules](gst_trim_cost_20260901.md) for fixed contract determination. This round is still taken every time you repeat it.
cycle  2 – 51  50  Main sample, p 99  is nearest-rank.

(a) In order to avoid the difference between long shielded arms during 20 seconds of fixed cycle, the following table of operating wall clocks is written as "absolute value minus `20 s` " ;
Original absolute values are still stored locally in loop-by-cycle files.

| arm | rep |p 50  / p 95  / p 99  Relative  `20 s`  Offset  `ms`| trim p50 / p95 / p99 / max `ms` |Centre Recycle `KiB`| primary minflt / majflt |Decision|
|---|---:|---:|---:|---:|---:|---|
| none | 1 | `7.049951 / 10.065025 / 17.562914` | `0 / 0 / 0 / 0` | `0` | `2260 / 0` |Full|
| trim | 1 | `8.874247 / 13.667248 / 19.063377` | `0.675148 / 0.865148 / 1.278518 / 1.278518` | `1056` | `22217 / 0` |Full|
| trim | 2 | `8.825229 / 15.748488 / 18.623025` | `0.689740 / 0.921481 / 1.052759 / 1.052759` | `968` | `22801 / 0` |Full|
| none | 2 | `7.031506 / 12.807395 / 15.886636` | `0 / 0 / 0 / 0` | `0` | `3989 / 0` |Full|
| none | 3 | `7.112858 / 11.887192 / 13.919007` | `0 / 0 / 0 / 0` | `0` | `3207 / 0` |Full|
| trim | 3 | `8.886414 / 14.440284 / 15.371526` | `0.657760 / 0.790111 / 0.942037 / 0.942037` | `1012` | `22486 / 0` |Full|

153 merges p 50 / p 95 / p 99 / max as
`0.670648 / 0.874537 / 1.052759 / 1.278518 ms`, meets a single `<5 ms`. Operating rules are independent
Recalculated result is: triple repeat p 99 medium difference `2.736389 ms`, none repeat separated band
`3.643907 ms`, so `visible=false`; rules are implemented by PASS in the direction of v 3
`REPORT_ONLY`, which cannot be used to offset the failure of S 4 A/mixed. As a non-acceptance description, trim three start cycles
Recycle as `1320 / 1316 / 1316 KiB` (`51.482059% / 51.406250% / 51.326053%`).

## 6. Validity, health doors and site recovery

|Item| S4 | gst |Decision|
|---|---:|---:|---|
| majflt | next-cycle `0` | primary-cycle `0` | PASS |
| zram `orig/compressed/mem_used_total` Δ | `0 / 0 / 0` | `0 / 0 / 0` | PASS |
| dmesg OOM/LMK | `0` | `0` | PASS |
|Recycle Page Alignment|`12/12` is multiple of 4096 B|S 4 date| PASS |
| stability-monitor v2 |2 A grid `cpu.relative`, window/PID/quantity matching; archived, cleaned, reviewed|No new alarm| `EXPECTED` / `REGISTERED/NOT-EVALUATED` |

Two S 4 alerts fell on `A/mixed/rep1` and `A/medium-only/rep1` respectively, meeting the registered "total maximum "
2 "know-alert waiver; this conclusion only indicates the cause of the trigger, window, attribution, quantity and disposal contract matching,
It is not claimed that the cause has been proven.

Workflow clean-up is originally `RC=0 / DONE_WORKDIR_CLEANUP`,
`RC=0 / DONE_EMPTY_PARENT_CLEANUP` and `RC=0 / DONE_GOVERNOR_FINAL`. Stop and do it again
Read-only on-site audit: 4 nuclei governor is all `schedutil`, `/opt/usr/glibc_memopt`, S 4/gst
None, no `alloc_bench`, `gst_loop_decode` or sampling script process, no livedump; end
`RC=0 / DONE_FINAL_FIELD_AUDIT`.

## 7. Award and to PM

1. **GBS heavy baseline not passed.** The only external item with a field item is S 4 A/mixed `55.243785%`; the rest deterministic,
   The medians of Validity Gates, Group B III repeat, trim time extension, gst rule enforcement, and health portals are passed.
2. **GBS path does not change.** [`deliverables_manifest.json`](../tools/reproduce/deliverables_manifest.json)
   `built_host_only_pending_board_rebaseline` continues; README/Guide continues to use frozen files
   The baseline is formally determined on board.
3. ** Do not do anything later.** This round does not change `49% ±4 pp`, does not rerun the number, does not put n= 1A anchor
   Change to a different polymeric caliber. PM may then decide whether to accept the unipolar deviation, the alternative contract rehearsing or the amendment of the agreement;
   This report does not select for PM.
4. **Workflow Reparable Impairments Closed.** D 1 – D 5 is an implementer's correctness problem and fixes do not change freeze parameters,
   Analyzer or acceptance tape; in particular D 4 ensures that any future receiver FAIL will remove board workwork without zero.

## 8.

### 8.1 Harness and freeze parameters

- Organization portal: [`tools/reproduce/reproduce.sh`](../tools/reproduce/reproduce.sh);
- Board Achieved: [`board_workflow.sh`](../tools/reproduce/board_workflow.sh);
- S4 harness:[`tools/runners/s4_retention_20260901/`](../tools/runners/s4_retention_20260901/).
- gst harness:[`tools/runners/gst_trim_cost_20260901/`](../tools/runners/gst_trim_cost_20260901/).
- Freezing parameters and manual equivalent processes: [`demo_reproduction_guide_20260901.md` L2](demo_reproduction_guide_20260901.md#l2-run);
- GBS product identity and acquisition: [`demo_reproduction_guide_20260901.md` GBS Subsection](demo_reproduction_guide_20260901.md#l2-gbs-build).

§ 1 command after obtaining three GBS ELF matching media.** The current formal recurrence should not be
This round of GBS round is considered to have passed the baseline**; if measured again for the positioning belt, the new wheel must be frozen by PM first.
Repeats and awards calibres cannot be used directly to recreate the current round of orders.

### 8.2 Two types of admissions.

- **Specific entry:** Released payload bytes with profile/cycle
  [`acceptance_bands.json`](../tools/reproduce/acceptance_bands.json) is consistent by value.
- **Validity dates:** Recycled 4096 B, majflt= 0, Zram  ⁇  0, dmesg zero
  OOM/LMK; remote RC/DONE, JSON/XML rectifiable, complete and site recovery must also be passed.
- **Consistency/rule item:** A is `49% ±4 pp`; B repeats the middle of the three tranches and publishes the respective centres `±5 pp`;
  S 4 B and gst release-point single trim `<5 ms`, S 4A single `<20 ms`; gst p 99 only check
  Nearest-rank/ repeat medium/ discrete band/ stricter than the rule, in the direction of `REPORT_ONLY`.
- **Stability-monitor v 2:** Unobserved Registered Item `REGISTERED/NOT-EVALUATED`; only reason,
  The `EXPECTED` is only recorded when windows, attributions, quantities are fully matched and archived, cleaned, reviewed.

The results of this round show the right behavior of the workforce when it comes to the outside: preserving structured evidence, returning failed and stopped, and then turning back to the other side.
, instead of turning the GBS path right automatically.

## 9. 2026-09-04 A 2 Fixed Contract Re-introducing

§ 7 of this report, “not passed/not corrected”, is a historical award by 2026-09-03 under the v 3 contract, which is retained without rewriting.
Then re-executed by 12 under fixed contract (no independent pre-submission/tag certificate)
[`A2 Report`](a_anchor_replication_20260904.md): Extreme average of four `{ELF × profile}` groups
`>1.5 pp`, and the two profile distributions of frozen/GBS are collided, so the hit is fixed **H-V** instead of
Binary specific H-L. Combining two previous observations with six observations in this round, v 4 is:

- mixed:`52.794499% ±4.304705 pp`(`n=8`).
- medium-only:`50.669791% ±4.918088 pp`(`n=8`).

Full archive in v 4 rescission: A/mixed `55.243785%` and A/ medical-only `50.535918%`
PASS, § 4 – § 6 has been left unchanged and has been structured to `OVERALL PASS`.

** 2026-09-04 Final Revision:** GBS observations are involved in the above v 4 centre and semi-widest structure, so here
`OVERALL PASS` is reset within the calibration sample and cannot be used as evidence for the GBS independently. Withdraw "GBS re-baseline passed"
With 'GBS Paths Positively HQ First '; Freezing Items Restore to Current Default, GBS Waits for help-out validation.
No change.

## 10. 2026-09-04 help-out independent validation chase

§ The final revision of 9 remains in its current state: the same tape sample cannot prove its passage.
Four GBS-only contract and analyser submitted by `1b6304c583a7ed2e03790ffe5308dabf158eb30c`
and light label `gbs-heldout-contract-20260904` fixed; results are not integrated into calibrated samples. mixed
`49.492012% / 54.266910%`, medium-only, two are `51.806724% / 49.656064%`, 4/4
Independence falls into the present. v 4  In the closed room, all the doors are closed and clean..

Therefore, following the prior rules, **GBS re-baseline, GBS reverts to the HQ default L2 path, and the freezer is optional**.

> ** 2026-09-07 Scope/Public Retrospective (N 6-03):** The above-mentioned independent help-out-based coverage only
> `alloc_bench`A anchor four cells. The basis for the behaviour on board of GBS `gst_loop_decode` and `reclaim_probe` remains
> Present report retry 2  Original gst - You can’t push it out. held-out Overwrite. Locally complete pull Retest
> Senior/Size, three assets SHA and derivatives by bytes to be made public
> [`gst retry2 Close`](../data/raw/gbs_rebaseline_20260903/gst_retry2/README.md).
> The original stop gate and historical values are maintained and the patches do not produce new measurements.
The centre, half width, classification and `n=8/profile` belt samples remain unchanged.
[`gbs_heldout_validation_20260904.md`](gbs_heldout_validation_20260904.md).
See you on the machine contract.
[`acceptance_bands.json`](../tools/reproduce/acceptance_bands.json). See you at A 2.
[`data/raw/a_anchor_replication_20260904/`](../data/raw/a_anchor_replication_20260904/).

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/gbs_rebaseline_20260903.md)
