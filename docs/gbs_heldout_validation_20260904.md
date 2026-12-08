# GBS A anchors help-out authentication

> Prior contract, analyser and execution
> `1b6304c583a7ed2e03790ffe5308dabf158eb30c` enters `main` with light labels
> `gbs-heldout-contract-20260904` is fixed; `<TEST_BOARD_IP>` is only connected later. This report does not refill
> v 4  A sample of the belts, no replacement run..

## 1. Fixed specifications

This round only uses GBS `alloc_bench.armv7l` for `gbs_build_sha256` in the first of the most important, Hashi for
`88667139f69aac0e2b729a5ea62d7d6d14ba400dd9eb609fc25dfc5824efcffa`. Four cells are not integrated
There is a taped sample and the sequence is fixed as follows; a single cell or belt may not be replaced by a back-up run.

|Order| ELF | profile |Repeat|
|---:|---|---|---:|
| 1 | GBS | mixed | 1 |
| 2 | GBS | medium-only | 1 |
| 3 | GBS | mixed | 2 |
| 4 | GBS | medium-only | 2 |

Per cell parameters fixed to: `--threads 4 --seed 20260813 --warmup 5 --duration 20 --idle 15
--idle-trim --post-trim-ops-per-thread 4096 --live-set 4096 --idle-release 50
--release-order high `. mixed  ` mixed ', media-only use Hash as
External `2082e156db133f4e6e900aec7c202e44a453d2f23b60225c40251de08a27960b`
Histogram. Machine readable contract.
[`contract.json`](../tools/runners/gbs_heldout_validation_20260904/contract.json).

## 2. Pre-trial award rules

The denominator for the selection is pre-trim glibc heap Private_Dirty:

| profile |v 4 Calibration Belt Centre|Half width|Closed|
|---|---:|---:|---:|
| mixed | 52.794499% | ±4.304705 pp | 48.489794%–57.099204% |
| medium-only | 50.669791% | ±4.918088 pp | 45.751703%–55.587879% |

- All four cells fall into their respective closed compartments: determine the adoption of the GBS heavy baseline and restore the HQ preferred path conclusion.
- Any type of outlet: If the sentence is not passed, the GBS path is maintained as an option, without modification or completion of running brush numbers.

Identity, environment, governor, RC/DONE, Zram, dmesg, major Faault, page alignment and clean-up doors follow A 2.
1 or more `alloc_bench cpu.relative` livedump, 4 in total; hit
Archives, clean-ups and reviews are still required, and the non-registered police failed to report only.

## 3. Pre-executable products

- Host Organization: [`run_heldout_host.sh`](../tools/runners/gbs_heldout_validation_20260904/run_heldout_host.sh)
- Board control: [`run_heldout_remote.sh`](../tools/runners/gbs_heldout_validation_20260904/run_heldout_remote.sh)
- Independent analysis: [`analyze_heldout.py`](../tools/runners/gbs_heldout_validation_20260904/analyze_heldout.py)

## 4. Identity, environment and product chain

The tri-identity and environmental portals are as follows; the order-by-order `RC=0` / `DONE_*` is available at:
[`preflight/`](../data/raw/gbs_heldout_validation_20260904/preflight/):

```text
6.12.80-arm-rpi4-v7l
armv7l
NAME=Tizen
VERSION="11.0.0 (Tizen11.0/Unified)"
ID=tizen
VERSION_ID=11.0.0
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
ANSI_COLOR="0;36"
CPE_NAME="cpe:/o:tizen:tizen:11.0.0"
BUILD_ID=tizen-unified-toolchain_20260814.092727_tizen-headed-armv7l
glibc-2.40-1.6.armv7l
MemTotal:        8117408 kB
```

The product identification chain is: `glibc-memopt-tools-1.0.0-1.armv7l` RPM, RPM SHA-256
`efad4a0d202785f8c201977fd8aef35752af1bddde163f1063151621e0ac4e0e`
`alloc_bench.armv7l` SHA-256
`88667139f69aac0e2b729a5ea62d7d6d14ba400dd9eb609fc25dfc5824efcffa`  ⁇ host and Board
Review agreed. See RPM/NVR link.
[`build_summary.json`](../data/raw/gbs_package_20260903/build_summary.json), see the ELF records for this round.
[`artifact_manifest.tsv`](../data/raw/gbs_heldout_validation_20260904/artifact_manifest.tsv).

## 5. Four-barrel result and help-out award

|Order| profile | rep | pre-trim PD (KiB) | post-trim PD (KiB) |Recovery (KiB)|Recovery/pre-trim|Relative centre deviation|v 4 Closed slot|Decision|
|---:|---|---:|---:|---:|---:|---:|---:|---|---|
| 1 | mixed | 1 | 108664 | 54884 | 53780 | 49.492012% | -3.302487 pp | 48.489794%–57.099204% | PASS |
| 2 | medium-only | 1 | 105052 | 50628 | 54424 | 51.806724% | +1.136933 pp | 45.751703%–55.587879% | PASS |
| 3 | mixed | 2 | 109400 | 50032 | 59368 | 54.266910% | +1.472411 pp | 48.489794%–57.099204% | PASS |
| 4 | medium-only | 2 | 105252 | 52988 | 52264 | 49.656064% | -1.013727 pp | 45.751703%–55.587879% | PASS |

Machine determines to be ** 4/4 Dropbelt, GBS help-out authentication PASS**. So choose one rule as before, GBS
Heavy baseline passed; these four sets are independent samples outside the existing v 4 calibration belt, which are not used to change the centre or half width. See type-by-line input.
[`heldout_cells.tsv`](../data/raw/gbs_heldout_validation_20260904/heldout_cells.tsv), see border-by-border determination
[`decision.json`](../data/raw/gbs_heldout_validation_20260904/decision.json).

## 6. Health, alarm and recovery on site

|The door.|Current round value|Decision|
|---|---:|---|
|Trim/refault majflt| 0 / 0 | PASS |
|zram `orig/compr/mem_used` increment| 0 / 0 / 0 | PASS |
|dmesg incremental OOM/LMK| 0 | PASS |
|4 KiB Recycle Page Alignment| 4/4 | PASS |
|A single time trim maximum time| 15.046870 ms(<20 ms) | PASS |
|End| 4/4 `schedutil` | PASS |
|Working directory and empty parent directory|None exists.| PASS |

A complete health summary can be found in [`health.json`](../data/raw/gbs_heldout_validation_20260904/health.json). Before running
Liveddump numbers 0; 1 `alloc_bench cpu.relative` in each of the four quartiles, total 4, all match the previous registration.
Four pieces have been pulled back to the local `board_results/` and verified by SHA-256 and then cleaned up individually; the second snapshot was empty after the clean-up.
This is `EXPECTED` of known-alert waiver, which only proves that the trigger reason, PID/window, quantity and disposal are in accordance with the contract,
This does not constitute a cause or proof of non-harm.
[`stability_final.json`](../data/raw/gbs_heldout_validation_20260904/stability_final.json), full archive
It is still kept locally only and is available upon request.

## 7 . Workflow Discovery and Conclusion

Directly running the pre-submitted host runner; identity/environment, host/board-end Hashi, 4-bard sequence, external 1 s
Samples, pullbacks, analyses, alarm filings/clean-up, work catalogue deletions, and governor restores all completions at once.
No workflow defects were identified that would require amendments to the contract, parameters, doors or clean-up logic.

Conclusion: **GBS heavy baseline adopted, GBS `git clone → gbs build →  ELF → board workflow`
Restore to HQ preferred L 2 path.** Freezing is still an auditable option. This conclusion only covers specified mirrors, glibc 2.40,
Current round of `alloc_bench` GBS ELF and current A anchor contract; not write back v 4 calibration belts
Revenue from the memory of the extrapolation product.

> ** 2026-09-07 Scope Limit (N 6-03:** help-out covers `alloc_bench` only and cannot be claimed on this basis
> `gst_loop_decode` or `reclaim_probe` is also independently validated on the help-out board. The latter two are also certified on the GBS ELF
> The identity chain is the same as the previous one, and is based on 2026-09-03 rebaseline retry 2.
> A/mixed Stop Doors Unpublicized Close Messages, now available from local full-text verification
> [`gst retry2 - The evidence.`](../data/raw/gbs_rebaseline_20260903/gst_retry2/README.md), provided
> `cycles.tsv → `  . This patch does not add a new measurement, and does not change the original decision.

## 8.

Previous contract: `gbs-heldout-contract-20260904`; harness:
[`tools/runners/gbs_heldout_validation_20260904/`](../tools/runners/gbs_heldout_validation_20260904/).
The board operates under the same contract:

```sh
bash tools/runners/gbs_heldout_validation_20260904/run_heldout_host.sh \
  --ip <TEST_BOARD_IP> \
  --output board_results/gbs_heldout_validation_20260904/workflow \
  --gbs /path/to/gbs/alloc_bench.armv7l
```

Only recalculated public compacts:

```sh
tmp=$(mktemp -d)
python3 tools/runners/gbs_heldout_validation_20260904/analyze_heldout.py \
  --replay data/raw/gbs_heldout_validation_20260904/heldout_cells.tsv --output "$tmp"
cmp "$tmp/heldout_cells.tsv" data/raw/gbs_heldout_validation_20260904/heldout_cells.tsv
cmp "$tmp/decision.json" data/raw/gbs_heldout_validation_20260904/decision.json
```

Expected original `replayed cells=4 verdict=PASS passed=4/4`, two `cmp` silence. The certainty check is the contract
The sequence is equal to GBS/ Histogram SHA; value dates are page alignment, majflt, Zram and OOM/LMK are precise to zero.
governor/clean-up review passed; the tolerance item is the v 4 closed-room, A-bar
A single trim `<20 ms`. Recycles payload/bytes are not used as an element of certainty, and this round does not change a belt sample.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/gbs_heldout_validation_20260904.md)
