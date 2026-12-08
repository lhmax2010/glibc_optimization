> Public archive note: host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# S 4 New mirror reference grid and retention table trim effects/cost

- Date: 2026-09-01
- Transfer: `sdb`, reporting address is recorded as `<TEST_BOARD_IP>`
- Discipline: The board is written after the identity/environment door passes; the board directory is fixed to `/opt/usr/glibc_memopt/s4_retention_20260901/`; the whole process does not trust the sdb self exit code, which is determined by the remote `RC=0` and `DONE_*` double signage
- harness:[`tools/runners/s4_retention_20260901/`](../tools/runners/s4_retention_20260901/)

## 1. Pre-implementation freeze specifications

This section is defined before any plate-end connection is established. All parameters, repetitions, sequences and references are frozen before the outcome of the current round is seen; the round does not refer to or add duplicates on the basis of the result.

### 1.1 Common environmental contract

- Identity gate: `uname -r` includes `rpi4`; `uname -m` is strictly `armv7l`; `BUILD_ID=tizen-unified-toolchain_20260814.092727_tizen-headed-armv7l`.
- Undefended door: `glibc-2.40-1.6.armv7l`; `MemTotal` accepted as `8117408 kB ±1%` (`8036234–8198582 kB`).
- Binary: Following S2, SHA-256 fixed to `dca27ec8a027356c3eea2962d936d06e688351499ce56a7c66aa69cd1ea761fd`.
- governor: four nuclear opening records and requirements are `schedutil`; operation uniform cuts to `performance`; exit track restores and reviews four nuclear `schedutil` regardless of success or failure.
- Health evidence: `zram0/mm_stat`, `/proc/swaps`, `dmesg`; dmesg increment required OOM/LMK zero hits.
- Each cell with a S2/produc caliber 1 s `smaps` sample, glibc head PD and other-anon column; JSON must resolve success, all `malloc_info` XML must resolve success.

### 1.2 A group: new LLVM mirror release reference (2)

History is reversed by `tools/runners/l6_applicability_curve_20260813/run_frozen_matrix.sh` and the freeze `matrix.tsv`. History is a median of three times each; the current round runs only once under a mission contract, with historical figures only being incomparable and no recovery thresholds set.

Common complete parameters:

```text
--threads 4 --seed 20260813 --warmup 5 --duration 20 --idle 15
--idle-trim --post-trim-ops-per-thread 4096
--live-set 4096 --idle-release 50 --release-order high
```

|This round| `--profile` |Repeat|History is beyond reference.|Image Input|
|---|---|---:|---:|---|
| A-mixed | `mixed` | 1 | 53.55% |built-in mixed|
| A-medium-only | `external:/opt/usr/glibc_memopt/s4_retention_20260901/medium_1k_16k.hist` | 1 | 50.60% |`1024/2048/4096/8192/16384` et al.;hist SHA - 256 `2082e156db133f4e6e900aec7c202e44a453d2f23b60225c40251de08a27960b`|

The reference grid follows the historical report: `(glibc_heap_pd_pretrim - glibc_heap_pd_posttrim) / glibc_heap_pd_pretrim`. The baseline of the mechanism is expected to be the release ratio `50% × 0.98 ≈ 49%`, which is interpreted in terms of compatibility only by the particle size of the page and by single digit; and lists the “recycling bytes / released payload” to avoid confusion of the calibre.

### 1.3 B Group: Stay Table Trim Effect/ Cost (8 cell)

With the exception of `--cycles` from 8 of S 2 to task specified 2, and `--trim-at`, which takes value by matrix, the S 2 freeze parameters are retained word for word:

```text
--threads 4 --seed 20260814 --live-set 512 --idle-release 50
--release-order high --touch-full --cycles 2 --cycle-rise 3.4
--cycle-peak 4.7 --release-duration 19.7 --cycle-valley 20
--warmup 0
```

The matrix order is fixed as:

| profile | `--trim-at valley` | `--trim-at none` |
|---|---:|---:|
| mixed | rep1, rep2, rep3 | rep1 |
| medium-only | rep1, rep2, rep3 | rep1 |

(b) `trim  /  payload`; M 7 `rest_bytes` and `unsorted_bytes`; `malloc_trim` return values and time-consuming; Minflt/majflt for the next cycle after the first cycle; process/sample exit code; number of external series samples and faulters increase. `none` is in contrast, not interpreting `trim_return=-1` and `trim_elapsed=0` as the result.

### 1.4 Pre-written rules of judgement

1. Group A: Compatibility judged by whether the recovery rate corresponds to the mechanism of `49%`, expected in the same direction, within the extenuating range/singo noise; historical `53.55% / 50.60%` does not use a threshold.
2. Group B: "Standing door control trim" narrative requires the same freeze load to be given simultaneously: counter signals are excluded (S 2 has proven that PD does not automatically decline), M 7 confirms rest/unsorted presence before trim, post-active trim PD drop, recovery/release ratio, trim delay, next cycle minflt/majflt.
3. Either identity/environment gate, JSON/XML integrity, OOM/LMK or governor has failed to restore the door, stopped and reported only partially completed.

## 2. Pre-door and execution timeline

### 2.1 channel and hard-door original

This machine has a `Smart Development Bridge version 4.2.25` client. The `sdb connect` report is connected; the `sdb devices` device address is dissensitized to `<TEST_BOARD_IP>:26101` in the public text and its name is `rpi4`. Neither the name nor the address of the device replaces the tri-identity door.

```text
$ sdb shell uname -r
6.12.80-arm-rpi4-v7l
RC=0
DONE_UNAME_R

$ sdb shell uname -m
armv7l
RC=0
DONE_UNAME_M

$ sdb shell cat /etc/os-release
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

$ sdb shell rpm -q glibc
glibc-2.40-1.6.armv7l
RC=0
DONE_GLIBC_RPM

$ sdb shell awk '/^MemTotal:/ {print}' /proc/meminfo
MemTotal:        8117408 kB
RC=0
DONE_MEMTOTAL
```

The three identification doors, glibc and MemTotal are all passed. The current user is `uid=0(root) ... context="User::Shell"`; no `sdb root on` has been executed during this round. `/opt/usr` is `/dev/mmcblk0p5` and can be used before execution. The `111G` does not exist before the target directory is executed.

### 2.2 Assets, governor and Timeline

|Time/stage|Evidence and determination|
|---|---|
|Before execution|cpu 0 – 3 are all `schedutil`; four upload assets host/ board SHA-256 are consistent|
|Binary door|`dca27ec8a027356c3eea2962d936d06e688351499ce56a7c66aa69cd1ea761fd`, pass|
|Run State|cpu 0 – 3 has been reviewed as `performance`|
| board start | `2026-09-01T17:27:07,555825180+0900` |
| A-mixed / A-medium-only |Bench/sampler `0/0`, 41 samples of 1 s, all DONE|
|B 8|Bench/sampler `0/0`, 96 samples of 1 s, all DONE|
| board end | `2026-09-01T17:41:18,317474858+0900` |
|Exit track|`DONE_GOVERNOR_RESTORE`; cpu 0 – 3 are all `schedutil`|

The controller repeats the identity at the end of the plate, glibc, MemTotal, binary/hist Hasimon, all `RC=0/DONE_*` before cutting governor. 10 is in the same order as § 1, without running, without deleting, without moving.

## 3. A Group result: new mirror anchor

| profile | pre → post trim glibc PD (kB) |Recovery (kB)|Recovery rate / pretrim|Recovery / Released|Institutional expectations|Not as much as expected.|History is beyond reference.| trim (ms) | refault min/maj |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| mixed | 104648 → 51200 | 53448 | **51.074077%** | 108.002588% | 49.0% | +2.074077 pp | 53.55% | 13.331907 | 1655 / 0 |
| medium-only | 107248 → 53208 | 54040 | **50.387886%** | 104.710419% | 49.0% | +1.387886 pp | 50.60% | 12.723240 | 3093 / 0 |

Both `malloc_trim` returns 1, and the trim itself is `6/0`; the external whole journey is 0. The recovery amount `53448/54040 kB` is several times the size of 4 kB page.

**A Group judgement: Compatibility.** Two single mirror anchors are `51.074077%` and `50.387886%`, only `+2.074077 / +1.387886 pp` from `50% × 0.98 = 49%`, which corresponds to the baseline of the mechanism. History `53.55% / 50.60%` comes from the three medians of the old plate/old mirror, with reference only; this round is relative history `-2.475923 / -0.212114 pp`, which does not justify failure.

## 4. Group B results: trim effects and costs

### 4.1 results by type

Recovery per line, M 7  and trim Time is the median of the two cycles of the cell; ” Next cycle faults”Strictly take cycle  1  After that. cycle  2  rise.Every one. profile 2 cycles of release payload Fixed in header instructions:mixed is  `5,742,256 / 6,566,672 B` , medium-only is  `6,288,384 / 6,293,504 B` .

| profile | trim | rep |Medium recovery (kB)|Recovery/release| M7 rest pre→post (B) | M7 unsorted pre→post (B) | trim ret / ms |Next cycle Min/maj|External sample / Full range Min/maj| exit |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| mixed | valley | 1 | 4914 | 81.661264% | 6380078 → 6406806 | 6166817 → 6166922 | 1 / 1.369064 | 1678 / 0 | 96 / 4748 / 0 | 0 |
| mixed | valley | 2 | 4914 | 81.661264% | 6379966 → 6406695 | 6166817 → 6166922 | 1 / 1.446352 | 1678 / 0 | 96 / 4747 / 0 | 0 |
| mixed | valley | 3 | 4914 | 81.661264% | 6379974 → 6406703 | 6166817 → 6166922 | 1 / 1.142324 | 1678 / 0 | 96 / 4748 / 0 | 0 |
| mixed | none | 1 | 0 | 0% | 6361542 → 6361542 | 6166817 → 6166817 |Uncalled / 0| 327 / 0 | 96 / 3391 / 0 | 0 |
| medium-only | valley | 1 | 5188 | 84.446566% | 6587192 → 6613816 | 6433224 → 6433224 | 1 / 1.267972 | 1557 / 0 | 96 / 4690 / 0 | 0 |
| medium-only | valley | 2 | 5188 | 84.446566% | 6587192 → 6613816 | 6433224 → 6433224 | 1 / 1.218361 | 1557 / 0 | 96 / 4689 / 0 | 0 |
| medium-only | valley | 3 | 5188 | 84.446566% | 6587056 → 6613680 | 6433224 → 6433224 | 1 / 0.995379 | 1557 / 0 | 96 / 4687 / 0 | 0 |
| medium-only | none | 1 | 0 | 0% | 6568760 → 6568760 | 6433224 → 6433224 |Uncalled / 0| 92 / 0 | 96 / 3218 / 0 | 0 |

The JSON contract value in `none` is `trim_return=-1`, which is not called, and is not trim failed. See [`b_cycles.tsv`](../data/raw/s4_retention_20260901/b_cycles.tsv) for the exact value by cycle:

- mixed: cycle 1 `11500 → 7004 kB`, recover `4496 kB / 80.175875%`; cycle 2 `12804 → 7472 kB`, recover `5332 kB / 83.146653%`
- Media-only: cycle 1 `11632 → 6508 kB`, recover `5124 kB / 83.439179%`; cycle 2 `11876 → 6624 kB`, recover `5252 kB / 85.453954%`

Three times. valley Repetition, ratio, next cycle faults Word by word.. trim Call Time, M 7  rest bytes With External Full minflt Only a tiny fraction of the population..trim before M 7  The custom is clearly shown  5.7 – 6.8  MB rest,  5.7 – 6.6  MB unsorted.trim after  `malloc_info`  rest/unsorted It’s not like it’s going down. PD Recovery Conflict:M 7  Statistics allocator Logical Freeness chunk, trim Can leave its physics page behind chunk/arena Metadata.

### 4.2 Aggregation effect/cost

| profile |trim recovery range / median (kB)|Recovery/release range / median|trim time range / median (ms)|Minflt: trim / none / incremental| majflt |
|---|---:|---:|---:|---:|---:|
| mixed | 4496–5332 / 4914 | 80.175875–83.146653% / 81.661264% | 1.042000–1.850704 / 1.233269 | 1678 / 327 / **+1351** |All 0|
| medium-only | 5124–5252 / 5188 | 83.439179–85.453954% / 84.446566% | 0.990537–1.280260 / 1.218361 | 1557 / 92 / **+1465** |All 0|

16 inside B cycle `peak − valley` is `-28…-8 kB`: free valley has no visible drop in PD, but is only high 8 – 28 kB; this corresponds to the S 2 form of “bin presence, no automatic return”. Valley trim then immediately recovered 4.4 – 5.2 MiB and only extra minflt, no majflt for the next cycle.

## 5. Operating health, integrity and clean-up

|The door.|Result|
|---|---|
| zram `orig/compressed/mem_used_total` |`4096/74/4096 → 4096/74/4096 B`, 3  ⁇  0|
|dmesg increment|before is after full prefix; incremental 0 line; OOM/ LMK 0 hit|
|External sampling|A for 41, B for 96, rows of 850; 10 cell PID constant; deadline overrun for all 0; majflt for all 0|
| JSON/XML | 10/10 JSON parse. 72/72 `malloc_info` XML parse |
|Pull back integrity.|198 menise SHA all pass; 199 liner sizes are not matched to zero; complete directory of 200 files, 1.3 MB|
|Cleaning|Delete `/opt/usr/glibc_memopt/s4_retention_20260901` after accurate path verification; review does not exist; cpu 0 – 3 are `schedutil`; `RC=0/DONE_FINAL_CLEANUP`|

The originals are kept in local `board_results/s4_retention_20260901/` and do not enter the open warehouse.

## 6.

### 6.1 New mirror anchor

** Established. ** Group A new anchors are compatible with the baseline of the mechanism for the return of “recycling rate” x 0.98; official anchors are updated to mix `51.074077%`, medical-only `50.387886%`. The old `53.55% / 50.60%` continues to serve only as a non-comparison reference for replicating images.

### 6.2 Table Door Control Trim

** For S 2 synthesizing detention form, the freezing figures required for narratives are complete and supported:**

1. Anti-sign exclusion: PD drops automatically after no free cycle of 16/16;
2. M 7 Presence Confirmation: before trim rest/unsorted is MB level;
3. Active recycling: mixed/media-only recovered the medium `81.661264% / 84.446566%` of the release of payload;
4. Known cost: the middle of the release point trim is mixed `1.233269 ms` / medium-only `1.218361 ms` and the next cycle adds `1351 / 1465` times Minflt, majt is 0;
5. Health gates: zram unchanged, dmesg no increment, zero OOM/LMK, all exits and clean-up doors pass.

** Numbers not yet available and therefore cannot be upgraded directly to product release conclusion:**

- Product candidate M 7 live/bin decomposition (including `enlightenment +1736 kB`, `ServiceH[ServiceK]` platform and `ServiceA +788 kB`); only synthetic agents are certified.
- trim isna lock stop, business p 99/ frame delay; this round calls only once.
- Additional minflt conversion of operating wall clocks/energy consumption for the next cycle; currently, only faults counts are obtained.
- `none` has only one tranche per tranche, and there is no control difference under the freeze contract; valley is sufficient proof of the repetitive nature of this load but cannot substitute for a wider load coverage.

Therefore, the present round supports “** Counter-Signition Exclude  ⁇  M 7 Confirm presence of trim to clarify page-faault/motion time-cost recovery**” as an experimental narrative; the M 7 side of the product still needs to be filled with business costs for the specific product candidates to be enabled.

## 7. 2026-09-04 A 2 Following

§ 3 / § `51.074077% / 50.387886%` of 6.1 is the single historical sub-value of this round, reserved for the original.
[`A2 Double ELF 12 Re-opening of fixed contracts`](a_anchor_replication_20260904.md) Hit H-V: four
The `{ELF × profile}` group is extremely poor, `>1.5 pp` and has a overlapping distribution of frozen/GBS in both cases.
Current v 4 co-band to mix `52.794499% ±4.304705 pp`, media-only
`50.669791% ±4.918088 pp` (consolidated `n=8` for each tranche); the current limitation label of the old “n= 1” is withdrawn.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/s4_reference_and_retention_trim_20260901.md)
