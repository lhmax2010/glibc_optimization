> Public archive note: application/process names are aliases. Host-side paths are
> sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is
> intentionally public for reproducibility.

# HQ Demo Recurring Guide

The archived [demo-v14 release](https://github.com/lhmax2010/glibc_optimization/tree/demo-v14) provides the exact inputs for these frozen verification and replay commands.

- Date: 2026-09-01
- Target: Recreate Demo numbers by engineering staff with LLVM/Tizen tool chain base but who are not aware of the project
- Proof boundary: L 1 Open warehouse only; L 2 Rerun Test Board Synthesis Experiment; L 3 Select re-mining product board only read time order
- Main report: [`demo_narrative_20260901.md`](demo_narrative_20260901.md)

Three levels of decoupling. L 1 can check by bytes the release of derivative evidence; L 2 can independently run the rerun test panel
S 4 and real multi-line GStreamer release; L 3 is only implemented when re-routing the product is required.
Not a prefix for L 1/L 2.

Same-sex statement (2026-09-07, F 12): The contrast in the same round is executed by the same controlled workflow session sequence, which is a series of events that can be used to create a common web-based web-based web-based information platform.
There are running time lines and serial identity/environment gates; cross-wheel “symmetric” follows the identification of the test panel by the delivery party.
Unarchived public files can independently authenticate the only hardware serial number of the physical device, so the environment is the same or the IP is the same itself
It cannot be proved that the cross wheel is the same physical plate; the limitation is not elevated to a new simultaneous certificate.

<a id="workflow-fast-path"></a>
## Workflow Fast Channel

The warehouse provides a single portal, [`tools/reproduce/reproduce.sh`](../tools/reproduce/reproduce.sh), which is organized only
The guide is linked to a harness/analyst, and the statistical logic is maintained by the only analyser in each wheel:

```sh
# default mode;host-only, minute
bash tools/reproduce/reproduce.sh

# Equivalent to upper line
bash tools/reproduce/reproduce.sh verify

# Full L 2; RPI 4, mirror, SDB and internal product packages, hourly
bash tools/reproduce/reproduce.sh board --ip <addr>
```

The entrance must run in real `git clone`, GitHub ZIP/source report unsupported; workflow will
`HEAD` compares the delivery references to [`delivery_refs.json`](../tools/reproduce/delivery_refs.json) records.
The default `verify` relies on system commands from Git, Python  ⁇  3.10, Bashir/POSIX sh and the visible white list.
Including `awk`, `sha256sum`, `cat`, `wc`, `stat`, `sort`. Full list and item by item preflight
[`Default verify System Dependence`](../tools/reproduce/README.md#default-verify-system-dependencies).
Base userland also counts dependency; not both GBS, RPM Tool Chain, ARM Tool Chain, SDB, root and Network
Default hard door. The `SKIPPED` must be exported if the environment is not available. The test fixture has failed backwards;
See [`workflow README`](../tools/reproduce/README.md#default-host-test-dependency-audit) for a document-by-document audit.
Only develop debugable visible settings for `REPRODUCE_ALLOW_DIRTY=1`, `REPRODUCE_SKIP_TESTS=1` or
`REPRODUCE_EXPECTED_SHA=<commit-or-ref>`; delivery acceptances cannot jump through these doors in secret.

`verify` executes all L 1 in turn, recalculates and `cmp`, rebuilds offline HTML, checks local links, runs host
Test and output item by item `PASS/FAIL`; any failure returns non-zero. `board` executes identity/environment/capacity door, assets
Hashi, S 4 and gst freeze matrix, pullback, v 2 known-alert waiter, precise clean-up and governor review. Two models
Read machine-readable together.
[`acceptance_bands.json`](../tools/reproduce/acceptance_bands.json): Output when registered
`REGISTERED/NOT-EVALUATED`; `EXPECTED` indicates only actual hits registered and filed/cleaned/reviewed on board;
`REPORT_ONLY`  Express directional results or non-others/Unidentified attribution,
No disposal; `FAIL` fails the total process. Manual steps are still authoritative references to the process and cross-check with the workflow output.

## L 1 .

### General environment

Execute in the repository root directory. The only running dependent is Python 3. The following commands do not connect to the panel end, nor do they
Rewrite `data/raw/`. The analyser that needs an output directory should write to the host temporary directory.

```sh
REPO=/path/to/glibc_optimization
cd "$REPO"
OUT=$(mktemp -d /tmp/glibc-memopt-demo.XXXXXX)
python3 --version
```

<a id="l1-servicea"></a>
### ServiceA: Peak Valley, Change the Exclusion and Time Hypothetical

The input is from the product cycle probe.
[`timeseries.tsv`](../data/raw/product_cyclic_target_probe_20260814/raw/timeseries.tsv),
[`key_timeline.tsv`](../data/raw/product_cyclic_target_probe_20260814/raw/key_timeline.tsv),
and the independent recovery process that was issued
[`recompute_cyclic.py`](../data/raw/cyclic_fall_mechanism_attribution_20260831/recompute_cyclic.py).

```sh
python3 data/raw/cyclic_fall_mechanism_attribution_20260831/recompute_cyclic.py \
  --timeseries data/raw/product_cyclic_target_probe_20260814/raw/timeseries.tsv \
  --keys data/raw/product_cyclic_target_probe_20260814/raw/key_timeline.tsv \
  --output "$OUT/cyclic"
```

The expected output is as follows. This is also a review of the PD-round drop, Zram-no positive increment, majflt
Down window zero, no business and no PID changes; Middle Peak Valley is `6212 KiB`, or among Demo
`6.07 MiB`. These values are also solidified in
[`cyclic_rounds.tsv`](../data/raw/cyclic_fall_mechanism_attribution_20260831/cyclic_rounds.tsv)
and
[`cyclic_quality.json`](../data/raw/cyclic_fall_mechanism_attribution_20260831/cyclic_quality.json).
Below `minflt_rise` is the field name retained by the old recalcitrant. The actual caliber is
`minflt_start_to_peak`, not an official 10 %  ⁇  90 % Upward route; Demo 's attribute chain does not use the column, calibration
For amendments, see
[`Attribution v2 §2`](cyclic_fall_mechanism_attribution_v2_20260901.md).

```text
ServiceA
R1 P-V=9796kB zorig=0B zused=0kB minflt_rise=10652 majflt_fall=0
R2 P-V=6244kB zorig=0B zused=0kB minflt_rise=9436 majflt_fall=0
R3 P-V=8620kB zorig=0B zused=0kB minflt_rise=1238 majflt_fall=0
R4 P-V=6676kB zorig=0B zused=0kB minflt_rise=959 majflt_fall=0
R5 P-V=4032kB zorig=0B zused=0kB minflt_rise=1082 majflt_fall=0
R6 P-V=6180kB zorig=-262144B zused=-256kB minflt_rise=857 majflt_fall=0
R7 P-V=4332kB zorig=0B zused=0kB minflt_rise=9615 majflt_fall=0
R8 P-V=5792kB zorig=0B zused=0kB minflt_rise=5477 majflt_fall=0
median_P-V_kB 6212.0
zram_total -262144 -256
missing_rows 0 pid_changes {'ChannelLoader': 0, 'ServiceA': 0, 'ServiceB': 0, 'WebRuntime': 0}
```

All window `majflt` first and last count is from the same quality summary
([evidence](../data/raw/cyclic_fall_mechanism_attribution_20260831/cyclic_quality.json)):

```sh
python3 -c 'import json; q=json.load(open("data/raw/cyclic_fall_mechanism_attribution_20260831/cyclic_quality.json")); x=q["target_counters"]["ServiceA"]; print("ServiceA majflt=%d->%d delta=%d"%(x["majflt_first"],x["majflt_last"],x["majflt_delta"]))'
```

```text
ServiceA majflt=167->167 delta=0
```

F 2 / F 3 is reconstructed using the current host analyser and compared by bytes with the compact files being submitted:

```sh
python3 tools/runners/cyclic_fall_attribution_20260901/analyze_attribution.py \
  --timeseries data/raw/product_cyclic_target_probe_20260814/raw/timeseries.tsv \
  --keys data/raw/product_cyclic_target_probe_20260814/raw/key_timeline.tsv \
  --published-analyzer tools/runners/product_cyclic_target_probe_20260814/analyze_cyclic.py \
  --output "$OUT/attribution"
cmp "$OUT/attribution/serviceA_large_steps.tsv" \
  data/raw/cyclic_fall_attribution_20260901/serviceA_large_steps.tsv
cmp "$OUT/attribution/serviceA_fall_recheck.tsv" \
  data/raw/cyclic_fall_attribution_20260901/serviceA_fall_recheck.tsv
cmp "$OUT/attribution/summary.json" \
  data/raw/cyclic_fall_attribution_20260901/summary.json
```

Three.  `cmp`  All should return quietly.
[`summary.json`](../data/raw/cyclic_fall_attribution_20260901/summary.json):
`32` large steps, near-equipment complementary to `0`, release step total PD drop `14/14`; old
`fall_edge` medium `19.683240 s` while the delay in entering the valley floor `5%` belt is as follows:
`5.223693–8.910626 s`. So Demo only treats the former as a pseudonym and no longer as long as it is released.

<a id="l1-phenotypes"></a>
### Tabled census and candidate

Runs the public sentencing device and crosses two submissions bytes:

```sh
python3 tools/runners/cyclic_fall_attribution_20260901/audit_phenotypes.py \
  --repo-root . --output "$OUT/phenotypes"
cmp "$OUT/phenotypes/release_ratio_phenotypes.tsv" \
  data/raw/cyclic_fall_attribution_20260901/release_ratio_phenotypes.tsv
cmp "$OUT/phenotypes/plateau_cyclic_crosscheck.tsv" \
  data/raw/cyclic_fall_attribution_20260901/plateau_cyclic_crosscheck.tsv
```

Both `cmp` should return quietly. Python only extracts Demo fields from these tables:

```sh
python3 - <<'PY'
import csv
from pathlib import Path
p = Path("data/raw/cyclic_fall_attribution_20260901")
rr = {r["target"]: r for r in csv.DictReader((p / "release_ratio_phenotypes.tsv").open(), delimiter="\t")}
pc = {r["target"]: r for r in csv.DictReader((p / "plateau_cyclic_crosscheck.tsv").open(), delimiter="\t")}
e = rr["enlightenment"]
print("enlightenment class=%s retained=%+dkB drawdown=%dkB ratio=%s%%" % (e["classification"], int(e["retained_height_kb"]), int(e["max_drawdown_kb"]), e["drawdown_to_retained_pct"]))
print("ServiceH release_floor=%+dkB plateau_upper=%dkB cyclic_floor=%+dkB" % (int(rr["ServiceH"]["retained_height_kb"]), int(pc["ServiceH[ServiceK]"]["max_rise_kb"]), int(pc["ServiceH[ServiceK]"]["cyclic_end_minus_start_kb"])))
print("ServiceA residual=%+dkB" % int(pc["ServiceA"]["cyclic_final_round_floor_delta_kb"]))
print("ServiceE class=%s" % rr["ServiceE"]["classification"])
print("AppProcD class=%s" % rr["AppProcD"]["classification"])
print("ServiceB class=%s" % pc["ServiceB"]["classification"])
PY
```

Expected original text:

```text
enlightenment class=a-self-reclaim+b-retention retained=+1736kB drawdown=120kB ratio=6.912442%
ServiceH release_floor=+580kB plateau_upper=2360kB cyclic_floor=+868kB
ServiceA residual=+788kB
ServiceE class=c-byte-exact-no-response
AppProcD class=n-subthreshold
ServiceB class=u-cross-probe-unstable
```

<a id="l1-batch-release"></a>
### Batch process release phase

Open compact input
[`batch_release_phase.tsv`](../data/raw/demo_reproduction_20260901/batch_release_phase.tsv)
Line-by-line transcription of the single-process report and the eight-process extension report; source description available in the same directory
[`README.md`](../data/raw/demo_reproduction_20260901/README.md).
These figures are derived from the compatible comparison of `<TEST_IMAGE_B>` / `glibc-2.40-2.8`, which is not part of the freeze matrix.
Transfer consistency can be run separately by `python3 tools/reproduce/check_batch_transcription.py` authentication.

```sh
python3 -c 'import csv,statistics; r=list(csv.DictReader(open("data/raw/demo_reproduction_20260901/batch_release_phase.tsv"),delimiter="\t")); s=[x for x in r if x["series"]=="single"]; m=[x for x in r if x["series"]=="scale"]; print("single median=%.4f%%/%.6fMiB; demo=48.9%%/1.36MiB"%(statistics.median(float(x["reclaim_pct"]) for x in s),statistics.median(float(x["reclaimed_mib"]) for x in s))); print("scale process_count=%d pct_range=%.4f-%.4f%%"%(len(m),min(float(x["reclaim_pct"]) for x in m),max(float(x["reclaim_pct"]) for x in m)))'
```

```text
single median=48.9451%/1.359375MiB; demo=48.9%/1.36MiB
scale process_count=8 pct_range=48.5232-49.3671%
```

<a id="l1-s4"></a>
### S 4 anchorpoints, recovery effects and costs

Enter as
[`a_cells.tsv`](../data/raw/s4_retention_20260901/a_cells.tsv),
[`b_cells.tsv`](../data/raw/s4_retention_20260901/b_cells.tsv),
[`b_cycles.tsv`](../data/raw/s4_retention_20260901/b_cycles.tsv) and
[`health.json`](../data/raw/s4_retention_20260901/health.json). The following commands keep the report for use
Decimal semi-rounded rules:

```sh
python3 - <<'PY'
import csv, json, statistics
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
p = Path("data/raw/s4_retention_20260901")
a = list(csv.DictReader((p / "a_cells.tsv").open(), delimiter="\t"))
b = list(csv.DictReader((p / "b_cells.tsv").open(), delimiter="\t"))
c = list(csv.DictReader((p / "b_cycles.tsv").open(), delimiter="\t"))
h = json.loads((p / "health.json").read_text())
print("A anchors: " + " ".join("{}={:.6f}%".format(r["profile"], float(r["reclaim_pct_of_pretrim"])) for r in a))
v = [r for r in c if r["trim_at"] == "valley"]
print("B reclaim/released range=%.6f-%.6f%%" % (min(float(r["trim_reclaim_pct_of_released"]) for r in v), max(float(r["trim_reclaim_pct_of_released"]) for r in v)))
for profile in ("mixed", "medium-only"):
    cells = {r["trim_at"]: r for r in b if r["profile"] == profile and r["rep"] == "1"}
    extra = int(cells["valley"]["cycle1_next_minflt"]) - int(cells["none"]["cycle1_next_minflt"])
    print("%s next_minflt_extra=%+d" % (profile, extra))
medians = {}
for profile in ("mixed", "medium-only"):
    times = [Decimal(r["trim_elapsed_ms"]) for r in v if r["profile"] == profile]
    medians[profile] = statistics.median(times).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
print("trim_ms_median_by_profile: mixed=%s medium-only=%s" % (medians["mixed"], medians["medium-only"]))
payloads = {}
for r in c:
    payloads.setdefault((r["profile"], int(r["cycle"])), set()).add(int(r["released_payload_bytes"]))
assert all(len(values) == 1 for values in payloads.values())
print("released_payload_bytes: " + " ".join(
    "%s=%s" % (profile, ",".join(str(next(iter(payloads[(profile, cycle)]))) for cycle in (1, 2)))
    for profile in ("mixed", "medium-only")
))
print("reclaimed_4k_aligned=%d/%d" % (sum((int(r["trim_reclaimed_kb"]) * 1024) % 4096 == 0 for r in v), len(v)))
print("majflt_all_zero=%s" % str(all(int(r["next_cycle_majflt"]) == 0 for r in c)).lower())
print("zram_deltas=%d,%d,%d dmesg_increment=%d oom_lmk=%d" % (h["zram_original_data_size_delta"], h["zram_compressed_data_size_delta"], h["zram_mem_used_total_delta"], h["dmesg_increment_lines"], len(h["oom_lmk_matches"])))
PY
```

Expected original text:

```text
A anchors: mixed=51.074077% medium-only=50.387886%
B reclaim/released range=80.175875-85.453954%
mixed next_minflt_extra=+1351
medium-only next_minflt_extra=+1465
trim_ms_median_by_profile: mixed=1.233269 medium-only=1.218361
released_payload_bytes: mixed=5742256,6566672 medium-only=6288384,6293504
reclaimed_4k_aligned=12/12
majflt_all_zero=true
zram_deltas=0,0,0 dmesg_increment=0 oom_lmk=0
```

<a id="l1-a-anchor-replication"></a>
### A anchor v 4

S 4 original two cells are still used to recalculate historical single values; the current cross-frozen/GBS calibration belt is generated by re-issuing A 2 fixed contract.
The GBS observation is involved in the construction of the belt and therefore it does not constitute independent evidence of passage through the GBS path.
Read only the public 12 grid to recreate the four sets of abstracts and the H-V award:

```sh
python3 tools/runners/a_anchor_replication_20260904/analyze_a_anchor.py \
  --replay data/raw/a_anchor_replication_20260904/a_cells.tsv \
  --output "$OUT/a-anchor"
cmp "$OUT/a-anchor/group_summary.tsv" \
  data/raw/a_anchor_replication_20260904/group_summary.tsv
cmp "$OUT/a-anchor/decision.json" \
  data/raw/a_anchor_replication_20260904/decision.json
```

The output is expected to be as follows, and two `cmp` are silently successful:

```text
replayed cells=12 verdict=H-V
```

Machine ruling gets mixed `52.794499% ±4.304705 pp`, media-only
`50.669791% ±4.918088 pp`, merge `n=8/profile`, two ELF paths are shared. See data and decision explanation
[`A2 Report`](a_anchor_replication_20260904.md).

<a id="l1-gbs-heldout"></a>
### GBS help-out independent validation

All four are in addition to the sample of A 2 belts, and the contract starts with light tag
`gbs-heldout-contract-20260904` is fixed.

```sh
python3 tools/runners/gbs_heldout_validation_20260904/analyze_heldout.py \
  --replay data/raw/gbs_heldout_validation_20260904/heldout_cells.tsv \
  --output "$OUT/gbs-heldout"
cmp "$OUT/gbs-heldout/heldout_cells.tsv" \
  data/raw/gbs_heldout_validation_20260904/heldout_cells.tsv
cmp "$OUT/gbs-heldout/decision.json" \
  data/raw/gbs_heldout_validation_20260904/decision.json
```

The original text is expected to be `replayed cells=4 verdict=PASS passed=4/4`, with two `cmp` silent.
Mixed `49.492012% / 54.266910%`, Media-only `51.806724% / 49.656064%`; determination and
See [`held-out Report`](gbs_heldout_validation_20260904.md) for the health boundary.

<a id="l1-gst-trim-cost"></a>
### GStreamer Real Multi-Range Target Business P 99, Trim Distribution and First Recovery

This entrance is open only.
[`cycles.tsv`](../data/raw/gst_trim_cost_20260901/cycles.tsv). Level external samples,
Overrun and exit codes have been saved repeatedly in each cycle line, so the file can be independently rebuilt
[`repetitions.tsv`](../data/raw/gst_trim_cost_20260901/repetitions.tsv),
[`arm_summary.tsv`](../data/raw/gst_trim_cost_20260901/arm_summary.tsv) and
[`comparison.json`](../data/raw/gst_trim_cost_20260901/comparison.json), do not read local
`board_results/` or other public evidence documents.

```sh
python3 tools/runners/gst_trim_cost_20260901/analyze_gst_trim_cost.py \
  --replay-cycles data/raw/gst_trim_cost_20260901/cycles.tsv \
  --output "$OUT/gst-trim-cost"
cmp "$OUT/gst-trim-cost/repetitions.tsv" \
  data/raw/gst_trim_cost_20260901/repetitions.tsv
cmp "$OUT/gst-trim-cost/arm_summary.tsv" \
  data/raw/gst_trim_cost_20260901/arm_summary.tsv
cmp "$OUT/gst-trim-cost/comparison.json" \
  data/raw/gst_trim_cost_20260901/comparison.json
```

The expected output of the analyser is as follows:  `cmp`  The specter is still a specter.
nearest-rank, Main statistics still fixed for each repetition cycle  2 – 51  50  A sample..

```text
replayed cells=6 cycles=306 primary=300
delta_p99_ms=6.228611 none_dispersion_ms=6.784167 visible=false
```

Trim merge distribution with three first releases directly from the same input-by-value recalculation:

```sh
python3 - <<'PY'
import csv, math
from pathlib import Path
p = Path("data/raw/gst_trim_cost_20260901")
rows = list(csv.DictReader((p / "cycles.tsv").open(), delimiter="\t"))
def nr(values, q):
    values = sorted(values)
    return values[max(1, math.ceil(q * len(values))) - 1]
trim = [float(r["trim_elapsed_ms"]) for r in rows if r["arm"] == "trim-at-loop-release"]
first = [r for r in rows if r["arm"] == "trim-at-loop-release" and r["cycle"] == "1"]
pct = [float(r["reclaim_pct_of_pre"]) for r in first]
mib = [int(r["glibc_pd_reclaimed_kb"]) / 1024 for r in first]
print("gst trim calls=%d p50=%.6f p95=%.6f p99=%.6f max=%.6f ms" %
      (len(trim), nr(trim, .50), nr(trim, .95), nr(trim, .99), max(trim)))
print("gst first-release=%.6f-%.6f%% / %.6f-%.6f MiB" %
      (min(pct), max(pct), min(mib), max(mib)))
PY
```

```text
gst trim calls=153 p50=0.671556 p95=0.818315 p99=0.842185 max=0.856944 ms
gst first-release=51.014041-51.406250% / 1.277344-1.285156 MiB
```

<a id="l1-tizen-native-b2"></a>
### Tizen Native B 2 and the entire page estimater

The following commands will only extract public compacts and recreate the entire page estimate validation form from the open XML; no test boards are connected:

```sh
python3 - <<'PY'
import csv, json
from pathlib import Path
p = Path("data/raw/tizen_native_evidence_b2_20260904")
s = json.loads((p / "summary.json").read_text())
v = list(csv.DictReader(open("data/raw/trimmable_estimator_20260905/validation.tsv"), delimiter="\t"))
paired = [r for r in v if r["validation_status"] == "paired"]
print("B2 completion gst=%d/%d app=%d/%d e4=%d/%d" % (
    s["completion"]["t1_prime_completed"], s["completion"]["t1_prime_fixed_contract"],
    s["completion"]["e4_app_cycles_completed"], s["completion"]["e4_app_cycles_fixed_contract"],
    s["completion"]["e4_prime_completed"], s["completion"]["e4_prime_fixed_contract"]))
print("B2 gst_reclaim=%sKiB interval=%.9f-%.9fs" % (
    "/".join(map(str, s["t1_prime"]["reclaimed_kb"])),
    s["t1_prime"]["interval_min_s"], s["t1_prime"]["interval_max_s"]))
e = s["e4_prime"]
print("B2 E4 rest=%dB heap=%d->%dKiB reclaim=%dKiB" % (
    e["m7"]["rest_bytes"], e["project_pre_kb"], e["project_post_kb"], e["reclaimed_kb"]))
print("estimator outside=%d/%d E4=%d-%dKiB measured=%dKiB" % (
    sum(r["measured_within_bounds"] == "false" for r in paired), len(paired),
    e["estimator_lower_bytes"] // 1024, e["estimator_upper_bytes"] // 1024,
    e["reclaimed_kb"]))
PY

python3 tools/analysis/validate_trimmable_estimator.py \
  data/raw/trimmable_estimator_20260905/cases.tsv \
  --output "$OUT/trimmable-validation.tsv"
cmp "$OUT/trimmable-validation.tsv" \
  data/raw/trimmable_estimator_20260905/validation.tsv
```

The output is expected to be as follows, and `cmp` should succeed silently:

```text
B2 completion gst=5/5 app=5/5 e4=1/1
B2 gst_reclaim=8/16/16/20/16KiB interval=120.122271759-120.142672892s
B2 E4 rest=6019572B heap=3324->3288KiB reclaim=36KiB
estimator outside=15/15 E4=2200-7976KiB measured=36KiB
```

<a id="l1-system-before-after"></a>
### L 1 . System back-to-back comparison (accepted 18 + 3, delayed end-to-end integration)

The only thing that is needed is this warehouse and Python  ⁇  3.10; no board, no rerun. The original contract/analizer remains unchanged.
Two STOPs in history. Received data are divided into 18 cells before restart and G 4 3 cells after restart, and end with a further delay
Validation closed; this is not a continuous operation without interruption.
[composition.json](../data/raw/system_level_before_after_20260908/accepted_matrix/composition.json).

Replay to [contract_refs.json](../tools/runners/system_level_before_after_20260908/contract_refs.json)
in which the fixedcommittee checks the original byte with two files; the machine does not parse the tag name.
`--no-tags` cloning can be recalculated. Light cloning is clearly not zero when the object is missing; the same command is executed after acquisition:

```sh
git fetch --no-tags --unshallow origin
# Or just get fixed line/tree, keep light cloned boundaries:
git fetch --no-tags origin 54ee2ba8d2819014f3e5656de023ffaf283b4a4a
```

This is only the method of obtaining the host verification object; new rounds on the board
The interval door is the same. [Separating decision and authentication](demo_v12_delivery_20260911.md).

```sh
system_out=$(mktemp -d)
system_source=data/raw/system_level_before_after_20260908/accepted_matrix
python3 tools/runners/system_level_before_after_20260908/replay_compact.py \
  --points "$system_source/point_source.json" \
  --gst-cycles "$system_source/gst_cycles.tsv" --output-dir "$system_out"
cmp "$system_source/cycles.tsv" "$system_out/cycles.tsv"
cmp "$system_source/summary.tsv" "$system_out/summary.tsv"
cmp "$system_source/gst_repetitions.tsv" "$system_out/gst_repetitions.tsv"
cmp "$system_source/gst_arms.tsv" "$system_out/gst_arms.tsv"
cmp "$system_source/gst_comparison.json" "$system_out/gst_comparison.json"
```

The only expected output is five cmps silent and RC=0; expected minutes. Workforce is included in the same
`system-before-after-public-replay-cmp`, call old analizer, do not copy statistical logic.

```text
PASS system-before-after compact replay cells=21 cycles=333 group_arms=7
```

|New Demo Number|Open input and derivative fields|Interpretation/ Unit|
|---|---|---|
| mixed RSS 13.015625→7.718750 MiB, 40.696279%. medium-only 13.152344→7.191406 MiB, 45.322245% |[point_source.json](../data/raw/system_level_before_after_20260908/accepted_matrix/point_source.json)  →  [summary.tsv](../data/raw/system_level_before_after_20260908/accepted_matrix/summary.tsv)  rss_pre / post_kib_median ,  rss_drop_pct_median|KiB/ 1024; ccycle=1, repeats in three arms, with three rows taking the median|
|gst RSS 8.671875  ⁇  6.859375 MiB, 21.009919 %; none RSS down 0|Ibid. Summary; [cycles.tsv](../data/raw/system_level_before_after_20260908/accepted_matrix/cycles.tsv)|Not counting percentages using median; 0 means only RSS drops|
|Net effect of the system pair - 0.167969 / + 5.304688 / + 1.855469 MiB|memavailable_net_mb_median, or cycles memavailable_net_mib|old field is decimal MB divided by 1.048576 to MiB; compared to none in duplicate/cycle order, not parallel period|
|Call Median 1.458574/1.478167/0.843612 ms|trim_elapsed_ms_median from Summary|G 1 / G 2 / G 3 Release Point About 1 ms does not contain G4|
|G 4 head 88/0/4 KiB, RSS 0.033659 %, injected 1899.209517 ms|heap_drop_kib for cycles; rss_drop_pct_median for Summary; trim_elapsed_ms_median|The denominator for approximately 0.03% is RSS; time count is gdb/ptrace; no none, system net effect NA|
|gst p 99 - 1.652834 ms for none separated 11.794149 ms, undetected| [gst_cycles.tsv](../data/raw/system_level_before_after_20260908/accepted_matrix/gst_cycles.tsv) → [gst_comparison.json](../data/raw/system_level_before_after_20260908/accepted_matrix/gst_comparison.json) |Old nearest-rank and fixed rules; orientation REPORT_ONLY, not equal to zero cost, not mixed with old gst wheel|
|major fine 0; G 4 static Minflt 1/0/1|capture_majflt, next_cycle_majflt, idle_120s_minflt/majflt|Last cycle next-cycle NA, does not declare any window without initials|

2026-09-15 caliber supplement (N 12-01/02, V 12-5): G 3 is loaded on 51 cycle with headline cycle = 1;
Three repeats of the cycle.  153  Light it. RSS Medium Decline  16.038164 %( 13.28 – 21.04 %, Full Scope
13.282648 – 21.043165 %).First-time income and operational costs  primary_cycles =" 2-51 "(Exclude first cycle)
Different windows, the first cycle does not represent typical benefits of a continuous cycle. G 1 / G 2 / G 3 have very poor systems net effects to repeat.
9.394531/8.136719/2.816406 MiB; neither of the medians is above extreme, NOT-DESTECTED. G 4 RSS dropped
0.003906 MiB is extremely poor for 0.089844 MiB, the same as NOT-DESTECTED. Follow gst p 99 range/dispersion
In principle, the system has a two-way median > very poor, and gst has a positive downgrading rule; it is not a significant test or has proven the benefit of the whole machine.
The above can be recalculated from cycles rss_pre / drop_kib, memavailable_net_kib, independent assertion.

2026-09-15  Revision(independent review N 13-01 ):Full-cycle caliber is G 1 /G 2 /G 3  41.8 % /  45.2 % /  16.0 %.
G 2 first cycle 45.322245 %, full cycle 45.177290 % (two cycles x three repeat 6 points); not commingled.
The input is still [Original cycles.tsv](../data/raw/system_level_before_after_20260908/accepted_matrix/cycles.tsv),
Rerun from integer KiB independently, without modifying any published TSV/JSON:

```sh
python3 - <<'PY'
import csv, statistics
with open('data/raw/system_level_before_after_20260908/accepted_matrix/cycles.tsv') as f:
    rows = [r for r in csv.DictReader(f, delimiter='\t') if r['group']=='G2' and r['arm']=='trim']
for label, selected in [('cycle=1', [r for r in rows if r['cycle']=='1']), ('all cycles', rows)]:
    value = statistics.median(100 * int(r['rss_drop_kib']) / int(r['rss_pre_kib']) for r in selected)
    print(f'G2 {label}: {value:.6f}%')
PY
```

Original language:

```text
G2 cycle=1: 45.322245%
G2 all cycles: 45.177290%
```

The old `gst_arms.tsv` field `trim_max_ms_across_repeats` is actually a "repeated median of maximum value by value"
1.097408 ms; the pool is the real largest 1.376555 ms. Freezing fields do not change their name to keep five bytes of cmp,
See [Field Comment and Input](../data/raw/system_level_before_after_20260908/accepted_matrix/README.md#display-scope-correction-2026-09-15-n12-0102-v12-5) for further details.

This section publicly recalculates without the name of the tag, but complete delivery has another identity and historical object; missing tag is desirable
@`git fetch origin tag demo-v14` (current snapshot) or identify with a credible `REPRODUCE_EXPECTED_SHA` identity, which can be found in the website of the #ChooseChooseChoosePhoto.commit
Missing historical object obtained by diagnostic `git fetch --no-tags origin <sha>`, without skipping any verification.
[Complete Git Request](../tools/reproduce/README.md#public-replay-versus-full-verify).

All originals SHA/Runback integrity double-checked at the host combination entrance; complete originals are left locally, as requested
Available. Open L 1 only redisguised points and gst cycle transcribes, not replacing the original independent source audit.
For the final text and independent review, see [Report §12.1](system_level_before_after_20260908.md):
The four non-empty GDB directories were retained as known residuals by the PM award and were not written as “zero residuals”.
The test plate size is not equal to the product yield; the whole machine/product side still needs to be verified separately, and the negative system net effect of mixed retains the original symbol.

### Demo numbers to a publicly entered summary table

|Demo display value|Open Inputs|Recosting portal|
|---|---|---|
|ServiceA `6.07 MiB` (accurate medium `6212 KiB`)| [`serviceA_fall_recheck.tsv`](../data/raw/cyclic_fall_attribution_20260901/serviceA_fall_recheck.tsv) | [ServiceA](#l1-servicea) |
|The old `19.683240 s` is a fake| [`summary.json`](../data/raw/cyclic_fall_attribution_20260901/summary.json) | [ServiceA](#l1-servicea) |
| `enlightenment +1736 KiB` | [`release_ratio_phenotypes.tsv`](../data/raw/cyclic_fall_attribution_20260901/release_ratio_phenotypes.tsv) |[Table](#l1-phenotypes)|
| `ServiceH 2360/+868/+580 KiB` | [`plateau_cyclic_crosscheck.tsv`](../data/raw/cyclic_fall_attribution_20260901/plateau_cyclic_crosscheck.tsv), [`release_ratio_phenotypes.tsv`](../data/raw/cyclic_fall_attribution_20260901/release_ratio_phenotypes.tsv) |[Table](#l1-phenotypes)|
| `ServiceA +788 KiB` | [`plateau_cyclic_crosscheck.tsv`](../data/raw/cyclic_fall_attribution_20260901/plateau_cyclic_crosscheck.tsv) |[Table](#l1-phenotypes)|
|Batch phase `48.9% / 1.36 MiB × 8` (`<TEST_IMAGE_B>` / `glibc-2.40-2.8` compatibility contrast, non-freezing matrix)| [`batch_release_phase.tsv`](../data/raw/demo_reproduction_20260901/batch_release_phase.tsv) |[Batch phase](#l1-batch-release)|
|S 4 historical single value `51.07% / 50.39%`; current A with mixed `52.794499% ±4.304705 pp`, medium-only `50.669791% ±4.918088 pp` (merger n= 8)| [`S4 a_cells.tsv`](../data/raw/s4_retention_20260901/a_cells.tsv), [`A2 decision.json`](../data/raw/a_anchor_replication_20260904/decision.json) | [S4](#l1-s4), [A2](#l1-a-anchor-replication) |
|S 4 `80.175875%–85.453954%`, call to medium mid-term `1.233269 ms` / medium-only `1.218361 ms`, `+1351/+1465 minflt`| [`b_cycles.tsv`](../data/raw/s4_retention_20260901/b_cycles.tsv), [`b_cells.tsv`](../data/raw/s4_retention_20260901/b_cells.tsv) | [S4](#l1-s4) |
|S 4 `majflt=0`, Zram 3 `Δ=0`, OOM/LMK `0`| [`health.json`](../data/raw/s4_retention_20260901/health.json) | [S4](#l1-s4) |
|gst p 99 `+6.228611 ms` pair of none separated `6.784167 ms`, margin `0.555556 ms` (91.8 %); same rule p 50 `+1.870462` versus `0.173927 ms`; `+359 minflt/`| [`cycles.tsv`](../data/raw/gst_trim_cost_20260901/cycles.tsv), [`arm_summary.tsv`](../data/raw/gst_trim_cost_20260901/arm_summary.tsv) | [gst L1](#l1-gst-trim-cost) |
| gst trim `0.671556/0.818315/0.842185/0.856944 ms`(p50/p95/p99/max) | [`cycles.tsv`](../data/raw/gst_trim_cost_20260901/cycles.tsv) | [gst L1](#l1-gst-trim-cost) |
|gst first request `51.014041%–51.406250% / 1.277344–1.285156 MiB`| [`cycles.tsv`](../data/raw/gst_trim_cost_20260901/cycles.tsv) | [gst L1](#l1-gst-trim-cost) |
|Tizen GST `5/5`, Recycle `8/16/16/20/16 KiB`, interval `120.122271759–120.142672892 s`| [`cells_derived.tsv`](../data/raw/tizen_native_evidence_b2_20260904/cells_derived.tsv), [`summary.json`](../data/raw/tizen_native_evidence_b2_20260904/summary.json) |[Native B2 L1](#l1-tizen-native-b2)|
|E 4, rest `6019572 B`, heap `3324→3288 KiB`, recovery `36 KiB`| [`malloc_info_E4_PRIME.xml`](../data/raw/tizen_native_evidence_b2_20260904/malloc_info_E4_PRIME.xml), [`summary.json`](../data/raw/tizen_native_evidence_b2_20260904/summary.json) |[Native B2 L1](#l1-tizen-native-b2)|
|E 4' `2200–7976 KiB`; strict matching of `15/15`| [`validation.tsv`](../data/raw/trimmable_estimator_20260905/validation.tsv) |[Native B2 L1](#l1-tizen-native-b2)|
|Control system front and back RSS / pairing system net effect / release point and injection cost / gst p 99|[Point Record](../data/raw/system_level_before_after_20260908/accepted_matrix/point_source.json), [gst cycles](../data/raw/system_level_before_after_20260908/accepted_matrix/gst_cycles.tsv)|[System back-to-back check L1](#l1-system-before-after), field-by-field map of the above table|

## L 2 . Test plate rerun

<a id="l2-prerequisites"></a>
### Mirror, SDB and binary prefix

The mirror must be available after start-up.
`BUILD_ID=tizen-unified-toolchain_20260814.092727_tizen-headed-armv7l`, test batch
glibc must be `glibc-2.40-1.6.armv7l`; both original baselines are available
[`preflight_and_integrity.txt`](../data/raw/s4_retention_20260901/preflight_and_integrity.txt) and
[`board_baseline_llvm_image_20260831.md`](board_baseline_llvm_image_20260831.md).

No mirror files are distributed in this warehouse, nor are verifiable mirror filenames, mirrors SHA or special burners recorded.
HQ should obtain the above-mentioned BUILD_ID from the internal mirror delivery channel constructed by Tizen United Toolchain
It’s bound. RPI 4  Mirror, check the delivery side for the check and then follow the mirror package. RPI 4  SD/eMMC Burn Note
Writes in media. The `reference` software source recorded in the repository is a mobile pointer and cannot replace the non-variable mirror identification;
See the limit.
[`board_baseline_llvm_image_20260831.md`](board_baseline_llvm_image_20260831.md).
The burning was completed and determined only as a triple door and BUILD_ID and not as an address or device name board.

SDB provided with Tizen Studio. Baseline used
`Smart Development Bridge version 4.2.25`
([evidence](../data/raw/s4_retention_20260901/preflight_and_integrity.txt)); will Tizen Studio
`tools/`  Add  `PATH`  Run After  `sdb version`  Check. The board will go. SDB, Do Not Configure SSH.

ARM binary does not enter an open repository. GBS is the default L 2 path (validated by independent help-out four-barrel 4/4);
Freezing units and fixed directory source re-establishment are optional. The following two give alternative paths:

1. Obtained 2 / S 4 used `alloc_bench.armv7l` from internal product delivery, checking SHA-256 must
   `dca27ec8a027356c3eea2962d936d06e688351499ce56a7c66aa69cd1ea761fd`
   ([evidence](../data/raw/s4_retention_20260901/preflight_and_integrity.txt) )
2. Co-source preparation through the Tizen United Toolchain/GBS Project for mirror construction
   `scratch.armv7l.0`; where the compiler baseline is GCC `14.2.0`
   ([Build Record](cyclic_s2_board_replication_20260831.md) ) Then press
   [`tools/alloc_bench/README.md`](../tools/alloc_bench/README.md#build) Build:

```sh
make -C tools/alloc_bench armv7l ARMV7L_ROOT=/path/to/scratch.armv7l.0
file tools/alloc_bench/alloc_bench.armv7l
sha256sum tools/alloc_bench/alloc_bench.armv7l
```

`file` should report the dynamic link to the ARM EABI 5 ELF. The old SHA is associated with the current fixed path,
`-fdebug-prefix-map=<dir>=.` Recurring of the build chain SHA is registered separately and cannot be mixed into an expected value; complete
SHA, volume and delivery mode
[`deliverables_manifest.json`](../tools/reproduce/deliverables_manifest.json) is the only manifest.
Runs the following host test in two different checkout paths to verify the independent path of the three ELF builders SHA:

```sh
python3 tools/reproduce/check_reproducible_build_paths.py
```

Check the source code, GCC, if the current tool chain construct value is different from the `reproducible_build_sha256` of the first
Scratch/ sysroot and flags; registered as a new build batch if still inconsistent and cannot be called byte runback.

Therefore, the "new line + standalone use of this repository" is not enough to start L 2 with media input. The deliverer must provide it separately before starting.
Internal package with SHA-256 mine (S 4 bench, gst bench/probe/media) or available
Scratch root/ sysroot path. Self-produced/redistributable project of media assets is not yet established and is therefore not available
Open warehouse; pick-up location provided by the deliverer with the delivery mail, checked on the best SHA-256 after receipt.
** The board mode cannot be started without an internal booklet** and must be registered as an external front block.
There is no room for improvisation on the board to replace documents.

<a id="l2-gbs-build"></a>
### HQ Default L 2 Path: GBS constructs three ELFs (validated by help-out 4/4)

2026-09-15 Available Acquiring: fixed Base `20260813.050338` repomd already HTTP 404, United
still available; construction/certification of new GBS is blocked without prejudice to existing performance certificates, delivered SHA verifications or issued
Numerical. Do not change the source. PM withdraws N12-05 display nit, entry/current-proof to keep v 12 original bytes,
Source failure is no longer a condition for this round of delivery; formal release recommends long-term availability or internal repodata/product archiving.
See [Record of the award](demo_v13_delivery_20260915.md).

For three ELFs, build from the real `git clone` using the spec and fixed snapshot configuration in the repository. Real GBS
Build not a minute-scale host Verify; recommended to be executed through a visible entrance:

```sh
git clone <repository-url> glibc_optimization
cd glibc_optimization
bash tools/reproduce/reproduce.sh gbs --output-dir /path/to/new-gbs-bundle
# checker Actual implementation:gbs -c <unique-temporary-config> build -A armv 7 l  --overwrite  -c  20 ab 8 c 80 d 7 b 357254542 dd 841212 ed 8 d 7 e 7085 c 8
rpm -qpl /path/to/new-gbs-bundle/glibc-memopt-tools-1.0.0-1.armv7l.rpm
sha256sum /path/to/new-gbs-bundle/*.armv7l
# Add the separately delivered, SHA-verified small_320x240.mp4 before board mode.
```

[`glibc-memopt-tools.spec`](../packaging/glibc-memopt-tools.spec) Generates
`alloc_bench`, `gst_loop_decode` and `reclaim_probe`;
[`gbs_llvm.conf`](../config/gbs_llvm.conf) fixed to the same source as BUILD_ID
`20260814.092727` and its built metadata point to Base `20260813.050338`. RPM NVR, volume,
SHA, buildroot compiler/ glibc version and three ELF `gbs_build_sha256` are recorded in
[`deliverables_manifest.json`](../tools/reproduce/deliverables_manifest.json) and
[`GBS Build Record`](../data/raw/gbs_package_20260903/README.md). The official four warehouses are by name, Provides,
Source Quilelists and five BuildRequires versions reviewed
[`Three Tool Source Statement`](tool_provenance_20260903.md). `verify` is only a spec, `%files`, manifest
Static hard doors such as Consistency do not activate real GBS construction. Visible `reproduce.sh gbs` requires a warehouse network,
(a) The implemented root built GBS environment, the built root disk space and the time significantly longer than the minute verify;
Use the only buildroot and cross-process lock each time. Environments are not available/ locked in `NOT-EVALUATED` without a zero exit.
RPM or any ELF missing/identified Hashimen failure `FAIL`; `--output-dir` does not have complete verification product to be allowed
Yes. The root file led to temporary bildroot clean-up only `REPORT_ONLY gbs-buildroot-residue`, which is the only source of information that can be found in the file.
The manual verification of the specific path can be cleared using `sudo rm -rf -- <path>`; no change in the product door determination.
`command` of `build_summary.json` retains its historical call in its original language and is not a runback command; the runback is based on checker.

GBS Three ELF was involved
[`A2 Fixed contracts H-V Calibration`](a_anchor_replication_20260904.md) , So the batch itself is only for the belt..
Later on, the 4/4 was independently released by submitting a prior and lightweight tag fixed GBS-only four-bed-out contract, and
No refilling strip samples; see
[`held-out Report`](gbs_heldout_validation_20260904.md) with
[`decision.json`](../data/raw/gbs_heldout_validation_20260904/decision.json). Therefore workflow
Select `gbs_build_sha256` by default; i. e. GBS is the default L 2 path (alloc_bench verified by help-out) and freeze bookle is the visible option
`--artifact-source frozen`. Even if three ELFs are created by GBS, the media must be left out of the box
Delivery.

** 2026-09-07 Scope Limit: ** help-out 4 boxes validate only `alloc_bench`. GBS `gst_loop_decode` and
`reclaim_probe` has the best identity chain, which is based on 2026-09-03 behavior retry 2;
The round is now open because the A-Glock has stopped the door without synchronized compacts.
[`gst retry2 Previous compact and recalculated commands`](../data/raw/gbs_rebaseline_20260903/gst_retry2/README.md).
They do not belong to the help-out four cells, nor do they fit in with the A belt sample.

<a id="l2-run"></a>
### Complete execution of the command

The only source of freezing specifications is
[`S4 §1`](s4_reference_and_retention_trim_20260901.md), enforceable contract
[`tools/runners/s4_retention_20260901/`](../tools/runners/s4_retention_20260901/).
Do not modify the parameters in `run_s4_remote.sh`. The following examples keep the dissensitized address; the implementer has his shell
, the report still writes `<TEST_BOARD_IP>`.

```sh
export SDB_SERIAL='<TEST_BOARD_IP>:26101'
export S4_REMOTE='/opt/usr/glibc_memopt/s4_retention_20260901'
export S4_HOST='board_results/s4_retention_20260901_reproduction'
export S4_BENCH='/path/to/frozen-bundle/alloc_bench.armv7l'
export S4_EXPECTED_SHA='dca27ec8a027356c3eea2962d936d06e688351499ce56a7c66aa69cd1ea761fd'
mkdir -p "$S4_HOST"

sdb version
sdb connect '<TEST_BOARD_IP>'
sdb devices
SDB_SERIAL="$SDB_SERIAL" sh \
  tools/runners/s4_retention_20260901/preflight_gate.sh "$S4_HOST/preflight"
grep -Fx IDENTITY_AND_ENV_GATE_PASS "$S4_HOST/preflight/gate_verdict.txt"
sha256sum "$S4_BENCH"

sdb -s "$SDB_SERIAL" shell 'd=/opt/usr/share/crash/livedump; if [ -d "$d" ]; then find "$d" -maxdepth 1 -type f -name "*.zip" | LC_ALL=C sort | while IFS= read -r f; do n=$(wc -c < "$f") || exit 1; m=$(stat -c %Y "$f") || exit 1; h=$(sha256sum "$f" | awk "{print \$1}") || exit 1; printf "%s\t%s\t%s\t%s\n" "$f" "$n" "$m" "$h"; done; fi; rc=$?; echo RC=$rc; test $rc -eq 0 && echo DONE_STABILITY_SNAPSHOT || echo FAIL_STABILITY_SNAPSHOT' >"$S4_HOST/stability_before.tsv.raw"
printf 'remote_path\tsize\tmtime_epoch\tsha256\n' >"$S4_HOST/stability_before.tsv"
tr -d '\r' <"$S4_HOST/stability_before.tsv.raw" | awk -F '\t' 'NF==4 && $1 ~ /^\/opt\/usr\/share\/crash\/livedump\// {print}' >>"$S4_HOST/stability_before.tsv"
```

Only after all the above-mentioned doors have succeeded in creating a fixed work catalogue and transferring four assets:

```sh
sdb -s "$SDB_SERIAL" shell "test ! -e '$S4_REMOTE' && mkdir -p '$S4_REMOTE'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_CREATE_WORKDIR || echo FAIL_CREATE_WORKDIR" | tee "$S4_HOST/create_workdir.txt"
grep -Fx RC=0 "$S4_HOST/create_workdir.txt"
grep -Fx DONE_CREATE_WORKDIR "$S4_HOST/create_workdir.txt"

sdb -s "$SDB_SERIAL" push "$S4_BENCH" "$S4_REMOTE/alloc_bench.armv7l"
sdb -s "$SDB_SERIAL" push tools/runners/s4_retention_20260901/run_s4_remote.sh "$S4_REMOTE/run_s4_remote.sh"
sdb -s "$SDB_SERIAL" push tools/runners/s4_retention_20260901/sample_smaps_1s.sh "$S4_REMOTE/sample_smaps_1s.sh"
sdb -s "$SDB_SERIAL" push tools/runners/s4_retention_20260901/medium_1k_16k.hist "$S4_REMOTE/medium_1k_16k.hist"

sdb -s "$SDB_SERIAL" shell "chmod 0755 '$S4_REMOTE/alloc_bench.armv7l' '$S4_REMOTE/run_s4_remote.sh' '$S4_REMOTE/sample_smaps_1s.sh' && sha256sum '$S4_REMOTE/alloc_bench.armv7l' '$S4_REMOTE/medium_1k_16k.hist'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_ASSET_VERIFY || echo FAIL_ASSET_VERIFY" | tee "$S4_HOST/asset_verify.txt"
grep -F '88667139f69aac0e2b729a5ea62d7d6d14ba400dd9eb609fc25dfc5824efcffa' "$S4_HOST/asset_verify.txt"
grep -F '2082e156db133f4e6e900aec7c202e44a453d2f23b60225c40251de08a27960b' "$S4_HOST/asset_verify.txt"
grep -Fx RC=0 "$S4_HOST/asset_verify.txt"
grep -Fx DONE_ASSET_VERIFY "$S4_HOST/asset_verify.txt"
```

The controller will re-enact I.D./Environment/Hashimon, record the four cores governor, cut to `performance`, press
S 4 § 1 Runs the A/B full grid and restores `schedutil` in all exit paths:

```sh
sdb -s "$SDB_SERIAL" shell "EXPECTED_ALLOC_SHA='$S4_EXPECTED_SHA' sh '$S4_REMOTE/run_s4_remote.sh'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_S4_REMOTE_INVOKE || echo FAIL_S4_REMOTE_INVOKE" | tee "$S4_HOST/remote_invoke.txt"
grep -Fx RC=0 "$S4_HOST/remote_invoke.txt"
grep -Fx DONE_S4_REMOTE_INVOKE "$S4_HOST/remote_invoke.txt"
grep -Fx DONE_S4_CONTROLLER "$S4_HOST/remote_invoke.txt"

sdb -s "$SDB_SERIAL" shell 'd=/opt/usr/share/crash/livedump; if [ -d "$d" ]; then find "$d" -maxdepth 1 -type f -name "*.zip" | LC_ALL=C sort | while IFS= read -r f; do n=$(wc -c < "$f") || exit 1; m=$(stat -c %Y "$f") || exit 1; h=$(sha256sum "$f" | awk "{print \$1}") || exit 1; printf "%s\t%s\t%s\t%s\n" "$f" "$n" "$m" "$h"; done; fi; rc=$?; echo RC=$rc; test $rc -eq 0 && echo DONE_STABILITY_SNAPSHOT || echo FAIL_STABILITY_SNAPSHOT' >"$S4_HOST/stability_after.tsv.raw"
printf 'remote_path\tsize\tmtime_epoch\tsha256\n' >"$S4_HOST/stability_after.tsv"
tr -d '\r' <"$S4_HOST/stability_after.tsv.raw" | awk -F '\t' 'NF==4 && $1 ~ /^\/opt\/usr\/share\/crash\/livedump\// {print}' >>"$S4_HOST/stability_after.tsv"
```

From 2026-09-02, each plate must be stored separately before and after load
A precise list and count of documents for the status-monitor/livedump. v 1 Rules retained as a historical decision; v 2 added
The new items must be checked from the internal `dump_reason` and `info.json` files.
Process name, execute path, occurrence window and number: with registered trigger reason, window, owner and number
Record, archive, clean up and review as `EXPECTED` passes when all upper bounds match; when not observed
Only `REGISTERED/NOT-EVALUATED` cannot be written as "included and passed".
This round of unregistered or ultra-frontier alerts is still `FAIL`; only `REPORT_ONLY` is not the current round or belongs to the unknown.
As reported and not disposed of. This item is paralleled to the dmesg OOM/LMK, Zram and governor doors and cannot be analysed by value
Success and neglect. See machine readable rules.
[`acceptance_bands.json`](../tools/reproduce/acceptance_bands.json), report template and archive/cleanup
Command to [`health_gate_template.md`](../tools/reproduce/health_gate_template.md).

The first entry is registered as S4A group: `alloc_bench.armv7l` in `A/mixed/rep1` with
`A/medium-only/rep1` window created by `cpu.relative` gives a total of up to `2` and applies
This is proof that the trigger and the window are re-emergible,** which is not proven by the root cause**; trigger reason,
Any discrepancy between binary, window or quantity is not covered by that registration.

Generate a Hash/ size list in a fixed directory after running; pull back and validate it with the released analyser; any one of these items
If you fail, you keep the host evidence and don't record it as complete:

```sh
sdb -s "$SDB_SERIAL" shell "cd '$S4_REMOTE' && find . -type f ! -name board_manifest.sha256 ! -name board_file_sizes.tsv | LC_ALL=C sort | while IFS= read -r f; do sha256sum \"\$f\" || exit 1; done > board_manifest.sha256 && find . -type f ! -name board_file_sizes.tsv | LC_ALL=C sort | while IFS= read -r f; do n=\$(wc -c < \"\$f\") || exit 1; printf '%s\\t%s\\n' \"\$n\" \"\$f\"; done > board_file_sizes.tsv; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_MANIFEST || echo FAIL_MANIFEST" | tee "$S4_HOST/manifest.txt"
grep -Fx RC=0 "$S4_HOST/manifest.txt"
grep -Fx DONE_MANIFEST "$S4_HOST/manifest.txt"

test ! -e "$S4_HOST/board_pull"
sdb -s "$SDB_SERIAL" pull "$S4_REMOTE" "$S4_HOST/board_pull"
python3 tools/runners/s4_retention_20260901/analyze_s4.py \
  --pull "$S4_HOST/board_pull" --output "$S4_HOST/derived"
```

Analyse successfully to clean up the precise directory; control track has been restored governor, host and independently reviewed:

```sh
sdb -s "$SDB_SERIAL" shell "test '$S4_REMOTE' = '/opt/usr/glibc_memopt/s4_retention_20260901' && rm -rf '$S4_REMOTE' && test ! -e '$S4_REMOTE'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_FINAL_CLEANUP || echo FAIL_FINAL_CLEANUP" | tee "$S4_HOST/cleanup.txt"
grep -Fx RC=0 "$S4_HOST/cleanup.txt"
grep -Fx DONE_FINAL_CLEANUP "$S4_HOST/cleanup.txt"

sdb -s "$SDB_SERIAL" shell "rmdir /opt/usr/glibc_memopt && test ! -e /opt/usr/glibc_memopt; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_EMPTY_PARENT_CLEANUP || echo FAIL_EMPTY_PARENT_CLEANUP" | tee "$S4_HOST/parent_cleanup.txt"
grep -Fx RC=0 "$S4_HOST/parent_cleanup.txt"
grep -Fx DONE_EMPTY_PARENT_CLEANUP "$S4_HOST/parent_cleanup.txt"

sdb -s "$SDB_SERIAL" shell "n=0; for p in /sys/devices/system/cpu/cpu[0-3]/cpufreq/scaling_governor; do g=\$(cat \"\$p\") || exit 1; echo \"\$p=\$g\"; test \"\$g\" = schedutil && n=\$((n+1)); done; test \$n -eq 4; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_GOVERNOR_FINAL || echo FAIL_GOVERNOR_FINAL" | tee "$S4_HOST/governor_final.txt"
grep -Fx RC=0 "$S4_HOST/governor_final.txt"
grep -Fx DONE_GOVERNOR_FINAL "$S4_HOST/governor_final.txt"
```

<a id="l2-acceptance"></a>
### Accept and accept belts: certainty items, Validity Gates and tolerance items

The acceptance configuration is only maintained in
[`acceptance_bands.json`](../tools/reproduce/acceptance_bands.json); this section is its manual readable
Explanation. Unique certainty figures from freeze payload
([Periodicity TSV](../data/raw/s4_retention_20260901/b_cycles.tsv),
[Health JSON](../data/raw/s4_retention_20260901/health.json):

- The bytes must be consistent with the same freeze-by-value value for file/cycle; the open base is
  mixed `5742256/6566672 B`, medium-only `6288384/6293504 B`.
- validity dates: trim recovery must be several times the size of `4 KiB`; `majflt=0` for the next cycle;
  Zram `orig/compressed/mem_used_total` three `Δ=0`; dmesg OOM/LMK zero hit.

The formal meaning of “repeated data with the same conditions” is therefore: payload by bytes consistent with the value, with the margin band, and
All pass by the value bytes. The recovery bytes are not definitive in themselves. bench/ sampler/controller 's
Remote `RC=0/DONE_*`, JSON/XML parsing, rehabilitation and site restoration are pre-conditions for process integrity; any
Failure also terminates the cell.

The difference item is the cross-board/cross-barrel recommendation of the Guide and is not a new measurement value; A calibration belt is based on a fixed contract
[`A2 H-V award`](a_anchor_replication_20260904.md), B has the basis
[`S4 Result`](s4_reference_and_retention_trim_20260901.md):

- A group release rate instantaneously: mixed `52.794499% ±4.304705 pp`, medium-only
  `50.669791% ±4.918088 pp`; for each set, the combination of frozen/GBS is `n=8`, with the denominator being pre-trim head.
  The current limitation of the old `n=1` anchor points has been revoked by H-V; historical single values remain as source records.
  This is still a calibration belt; the four cells that did not participate in the belt are independently passed by 4/4. See
  [`heldout_cells.tsv`](../data/raw/gbs_heldout_validation_20260904/heldout_cells.tsv).
- Group B trim recovery/released: the receiving and inspection unit is fixed to three medians of each duplicate, i.e., each duplicate first
  Median, repeated three times medium for two cycles; mixed anchor release `81.661264% ±5 pp`, mediam-only
  The anchor release value `84.446566% ±5 pp`. The median `n=3` tolerates one stratum repetition, but does not cover two deviations
  repeats;no hard door is used for single repetition or single-cycle recovery bytes.
- `trim_reclaimed_kb` is a Banded reference item per cycle, relative to profile/rep/cycle release value allowed
  `±1024 KiB`; it is used to expose about 1 MiB steps, not to be elevated to the element of certainty.
- Release point trim (B group valley and gst loop-release): `<5 ms` every call.
- A group instant anchor trim: every call to `<20 ms`; it is completed with a large release anchor, not running time
  The hook cost number.
- Minflt increments for the next cycle should be on the same order of magnitude as the recovery pages; the majflt is still required to be zero.

Fixed `seed` determines the load of random sequences, but does not crucify the glibc arena assignment. Because of the change in the schedule and the status of the arena, it's not possible for you to be able to use the cipher.
A single repetition can occur.  `1 MiB`  ..of the step of the particle scale. HQ It’s a rehearsal. medium-only  `rep2`  Two cycles.
Example, which repeats the median `68.169197%` with two cycles less than the release batch `1024000 B`. No
Rewriting the release figures and not “relaxing” the differences into random fluctuations:
Fixed contract absorbs the separation with three repeat medians and `±5 pp` bands, payload bytes, 4 kB alignment,
majflt, Zram and OOM/LMK value cases still need to be created. Examples are available at the end of the day.
[`s4_medium_only_rep2_reclaim.tsv`](../data/raw/demo_rehearsal_20260902/s4_medium_only_rep2_reclaim.tsv),
See [`Rehearsal report. §8.2`](demo_rehearsal_20260902.md) for explanation.

MemTotal or Kernel small version changes do not automatically reject the above-mentioned mechanism, but must be recorded as a batch variable.
glibc main version must belong to `2.40`; if `2.41+`, stop using this baseline and press
The version of `Status report §2.5` was re-audited.

<a id="l2-gst-trim-cost"></a>
### Real and simultaneous GStreamer target trim resembling costs

This section repeats the 2 arm x 3 in the 2 week week. Freezing parameters and rules are used for
The only source is [`gst_trim_cost_20260901.md §1`](gst_trim_cost_20260901.md), which is the first of its kind.
The place where the enforceable contract is
[`tools/runners/gst_trim_cost_20260901/`](../tools/runners/gst_trim_cost_20260901/). Media assets
Continue  `l6_gst_release_phase_20260811`  `small_320x240.mp4` , It has to be taken from the internal product archive.
SHA-256
`3df34a234c69d51d543aed8d379aa0e18fe01839e20ac213a1b3061acb67f72d`; open warehouse does not distribute media
Or ARM ELF.

The current GBS default bench SHA-256 is
`7549f309fd26da2d2aff3e36772fecdceb9394931b0f74d597788dc645fcc034`;freeze option
`204d64f5d66419025d2d4c4af40c86a9fb5301bd6e7cde2d8cf9e5df5caf62e6`, also available
GCC  `14.2.0`  glibc- 2.40  scratch root And Ham GStreamer  1.24  armv 7 l devel/runtime Link
Enter compatible sysroot reconstruction:

```sh
TOOLCHAIN_ROOT=/path/to/toolchain/scratch.armv7l.0 \
GST_SYSROOT=/path/to/gstreamer/scratch.armv7l.0 \
  tools/runners/gst_trim_cost_20260901/build_armv7l.sh \
  /tmp/gst_loop_decode.armv7l
sha256sum tools/gst_loop_decode/gst_loop_decode.c /tmp/gst_loop_decode.armv7l
```

Checked source SHA-256 is
`4b00e4ad7fb38c5e51c772e1ba0d8a7d7eb44045d45ec34978317ecaae5d9552`. Same tolchain,
sysroot and source code by fixing `.build/armv7l/gst_loop_decode/` with
`-fdebug-prefix-map=<dir>=.` Rebuild; expected from expected human SHA
`reproducible_build_sha256`, not an old frozen SHA. Registers new build batches and retains ELF,
Compiler, sysroot and SHA records, cannot claim to run bytes.

Read only the implementation of the identity/environment and capability portal. The competency script lists the RPMs of the GStreamer core, six element
The size of the belonging/installation, and `/`, `/opt/usr` space; cannot skip `1.2 GiB` in the current cycle report without the package
The residual budget of the root section and the recording of installation services.

```sh
export SDB_SERIAL='<TEST_BOARD_IP>:26101'
export GST_REMOTE='/opt/usr/glibc_memopt/gst_trim_cost_20260901'
export GST_HOST='board_results/gst_trim_cost_20260901_reproduction'
export GST_BENCH='/path/to/frozen-bundle/gst_loop_decode.armv7l'
export GST_PROBE='/path/to/frozen-bundle/reclaim_probe.armv7l'
export GST_MEDIA='/path/to/small_320x240.mp4'
export GST_EXPECTED_SHA='204d64f5d66419025d2d4c4af40c86a9fb5301bd6e7cde2d8cf9e5df5caf62e6'
export GST_PROBE_EXPECTED_SHA='3b0703fd96dfde95a3287129208784f19f74b4929774fbde644b542e16e441e7'
export GST_MEDIA_EXPECTED_SHA='3df34a234c69d51d543aed8d379aa0e18fe01839e20ac213a1b3061acb67f72d'
mkdir -p "$GST_HOST"

sdb version
sdb connect '<TEST_BOARD_IP>'
sdb devices
SDB_SERIAL="$SDB_SERIAL" sh \
  tools/runners/gst_trim_cost_20260901/preflight_gate.sh "$GST_HOST/preflight"
grep -Fx IDENTITY_AND_ENV_GATE_PASS "$GST_HOST/preflight/gate_verdict.txt"
SDB_SERIAL="$SDB_SERIAL" sh \
  tools/runners/gst_trim_cost_20260901/capability_probe.sh "$GST_HOST/capability"
grep -Fx CAPABILITY_GATE_PASS "$GST_HOST/capability/capability_verdict.txt"

sdb -s "$SDB_SERIAL" shell 'd=/opt/usr/share/crash/livedump; if [ -d "$d" ]; then find "$d" -maxdepth 1 -type f -name "*.zip" | LC_ALL=C sort | while IFS= read -r f; do n=$(wc -c < "$f") || exit 1; m=$(stat -c %Y "$f") || exit 1; h=$(sha256sum "$f" | awk "{print \$1}") || exit 1; printf "%s\t%s\t%s\t%s\n" "$f" "$n" "$m" "$h"; done; fi; rc=$?; echo RC=$rc; test $rc -eq 0 && echo DONE_STABILITY_SNAPSHOT || echo FAIL_STABILITY_SNAPSHOT' >"$GST_HOST/stability_before.tsv.raw"
printf 'remote_path\tsize\tmtime_epoch\tsha256\n' >"$GST_HOST/stability_before.tsv"
tr -d '\r' <"$GST_HOST/stability_before.tsv.raw" | awk -F '\t' 'NF==4 && $1 ~ /^\/opt\/usr\/share\/crash\/livedump\// {print}' >>"$GST_HOST/stability_before.tsv"
```

Creates a fixed `/opt/usr` directory and sends it after the door passes. The three assets of the current default freeze path SHA must be separate
`204d64…f62e6`, `3b0703…441e7` and `3df34a…f72d` full manfect values; complete check for execution
Output instead of comparing only this abbreviation.

```sh
sdb -s "$SDB_SERIAL" shell "test ! -e '$GST_REMOTE' && mkdir -p '$GST_REMOTE'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_CREATE_WORKDIR || echo FAIL_CREATE_WORKDIR"
sdb -s "$SDB_SERIAL" push "$GST_BENCH" "$GST_REMOTE/gst_loop_decode.armv7l"
sdb -s "$SDB_SERIAL" push "$GST_PROBE" "$GST_REMOTE/reclaim_probe.armv7l"
sdb -s "$SDB_SERIAL" push "$GST_MEDIA" "$GST_REMOTE/small_320x240.mp4"
sdb -s "$SDB_SERIAL" push tools/runners/gst_trim_cost_20260901/run_gst_trim_cost_remote.sh "$GST_REMOTE/run_gst_trim_cost_remote.sh"
sdb -s "$SDB_SERIAL" push tools/runners/gst_trim_cost_20260901/sample_smaps_1s.sh "$GST_REMOTE/sample_smaps_1s.sh"
sdb -s "$SDB_SERIAL" shell "chmod 0755 '$GST_REMOTE/gst_loop_decode.armv7l' '$GST_REMOTE/reclaim_probe.armv7l' '$GST_REMOTE/run_gst_trim_cost_remote.sh' '$GST_REMOTE/sample_smaps_1s.sh' && cd '$GST_REMOTE' && sha256sum gst_loop_decode.armv7l reclaim_probe.armv7l small_320x240.mp4; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_ASSET_VERIFY || echo FAIL_ASSET_VERIFY"
```

Controller fixed running `none-r1 → trim-r1 → trim-r2 → none-r2 → none-r3 → trim-r3`, each cell
51 wheel, PLAYING `20 s`, NULL valley `1 s`; do not edit script internal matrices:

```sh
sdb -s "$SDB_SERIAL" shell "EXPECTED_GST_SHA='$GST_EXPECTED_SHA' EXPECTED_RECLAIM_SHA='$GST_PROBE_EXPECTED_SHA' EXPECTED_MEDIA_SHA='$GST_MEDIA_EXPECTED_SHA' sh '$GST_REMOTE/run_gst_trim_cost_remote.sh'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_GST_TRIM_REMOTE_INVOKE || echo FAIL_GST_TRIM_REMOTE_INVOKE" | tee "$GST_HOST/remote_invoke.txt"
grep -Fx RC=0 "$GST_HOST/remote_invoke.txt"
grep -Fx DONE_GST_TRIM_REMOTE_INVOKE "$GST_HOST/remote_invoke.txt"
grep -Fx DONE_GST_TRIM_CONTROLLER "$GST_HOST/remote_invoke.txt"

sdb -s "$SDB_SERIAL" shell 'd=/opt/usr/share/crash/livedump; if [ -d "$d" ]; then find "$d" -maxdepth 1 -type f -name "*.zip" | LC_ALL=C sort | while IFS= read -r f; do n=$(wc -c < "$f") || exit 1; m=$(stat -c %Y "$f") || exit 1; h=$(sha256sum "$f" | awk "{print \$1}") || exit 1; printf "%s\t%s\t%s\t%s\n" "$f" "$n" "$m" "$h"; done; fi; rc=$?; echo RC=$rc; test $rc -eq 0 && echo DONE_STABILITY_SNAPSHOT || echo FAIL_STABILITY_SNAPSHOT' >"$GST_HOST/stability_after.tsv.raw"
printf 'remote_path\tsize\tmtime_epoch\tsha256\n' >"$GST_HOST/stability_after.tsv"
tr -d '\r' <"$GST_HOST/stability_after.tsv.raw" | awk -F '\t' 'NF==4 && $1 ~ /^\/opt\/usr\/share\/crash\/livedump\// {print}' >>"$GST_HOST/stability_after.tsv"
```

Generate lists after running successfully, pull back and compute all JSON; only when the analyser succeeds can the clean-up be done:

```sh
sdb -s "$SDB_SERIAL" shell "cd '$GST_REMOTE' && find . -type f ! -name board_manifest.sha256 ! -name board_file_sizes.tsv | LC_ALL=C sort | while IFS= read -r f; do sha256sum \"\$f\" || exit 1; done > board_manifest.sha256 && find . -type f ! -name board_file_sizes.tsv | LC_ALL=C sort | while IFS= read -r f; do n=\$(wc -c < \"\$f\") || exit 1; printf '%s\\t%s\\n' \"\$n\" \"\$f\"; done > board_file_sizes.tsv; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_MANIFEST || echo FAIL_MANIFEST"
test ! -e "$GST_HOST/board_pull"
sdb -s "$SDB_SERIAL" pull "$GST_REMOTE" "$GST_HOST/board_pull"
python3 tools/runners/gst_trim_cost_20260901/analyze_gst_trim_cost.py \
  --pull "$GST_HOST/board_pull" --output "$GST_HOST/derived"

sdb -s "$SDB_SERIAL" shell "test '$GST_REMOTE' = '/opt/usr/glibc_memopt/gst_trim_cost_20260901' && rm -rf '$GST_REMOTE' && test ! -e '$GST_REMOTE'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_FINAL_CLEANUP || echo FAIL_FINAL_CLEANUP"
sdb -s "$SDB_SERIAL" shell "rmdir /opt/usr/glibc_memopt && test ! -e /opt/usr/glibc_memopt; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_EMPTY_PARENT_CLEANUP || echo FAIL_EMPTY_PARENT_CLEANUP"
sdb -s "$SDB_SERIAL" shell "ok=1; n=0; for p in /sys/devices/system/cpu/cpu[0-3]/cpufreq/scaling_governor; do if g=\$(cat \"\$p\"); then echo \"\$p=\$g\"; test \"\$g\" = schedutil && n=\$((n+1)); else ok=0; fi; done; test \$ok -eq 1 && test \$n -eq 4; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_GOVERNOR_FINAL || echo FAIL_GOVERNOR_FINAL"
```

The analyser of the current base batch is expected to output the original text:

```text
validated cells=6 cycles=306 primary=300
delta_p99_ms=6.228611 none_dispersion_ms=6.784167 visible=false
```

The current result can be recalculated with the release of compact input by bytes:
[`cycles.tsv`](../data/raw/gst_trim_cost_20260901/cycles.tsv),
[`repetitions.tsv`](../data/raw/gst_trim_cost_20260901/repetitions.tsv),
[`arm_summary.tsv`](../data/raw/gst_trim_cost_20260901/arm_summary.tsv),
[`comparison.json`](../data/raw/gst_trim_cost_20260901/comparison.json) with
[`health.json`](../data/raw/gst_trim_cost_20260901/health.json). See full explanation
[`Experimental report`](gst_trim_cost_20260901.md).

Process integrity item: Assets SHA corresponds to the frozen batch; 6 grid, 51 wheel, master count repeats 50
Samples are itemized; none arm is all uncalled sentry, Trim arm calls 51 every time; 306 group pre/post
JSON can be parsed and PID is constant; bench/sampler/controller exits all 0; dmesg zero OOM/LMK; nuclei
Ultimately `schedutil`; the plate-end directory has been deleted. The Zram three columns must obtain the same round-to-front value and report delta, not
cross-barrel absolutes as constants.

The same health portal of the same status-monitor v 2 also applies to gst: recording the alarm list and count before and after running.
PID/process/enable path attribution for new items. There are no gst entries at this time, so they can be attributed to the current cycle
The new alarm is still `FAIL`; the new alarm, `REPORT_ONLY`, which is not the current round or belongs to an unknown group, is reported to remain unchanged.

Additional Capture-meta `majflt`, currently executed, is unified to `S0` because of an error by POSIX sh `$10`;
Release controller changed to `${10}`. The analyser allows only the whole batch 306 to be the known defect or the whole batch
value, current batch is clearly marked as not available; target cycle `getrusage` and external 1 s `/proc/stat` majflt
Still two mandatory numerical sources. The field should be a value when running back to the release of the Harness release, and `S0` should not appear again.

Operations p 99 in the direction of `REPORT_ONLY`: workflow only hard-check Nearest-rank, three-over, nonone
`max−min` Whether or not `>` compares correctly; `visible=true/false` does not itself trigger acceptance or acceptance
FAIL. If visible on the backtrack, the triple recovery value should be maintained, reporting beyond the noon free zone margin, and
As a cost to the business, the report is not rewritten as a workflow failure. The amount recovered is only current.
`48.9451% / 1.359375 MiB` for compatibility; value from `<TEST_IMAGE_B>` /
`glibc-2.40-2.8`, which is a compatible, non-freezing matrix.
p 50 / p 95 / p 99 / max must be reported in full and in the middle of S4 synthesis release point
Mixed `1.233269 ms` / media-only `1.218361 ms`
Replace the end with a single median.

153 times per tim p 50 / p 95 / p 99 / max is
`0.671556/0.818315/0.842185/0.856944 ms`; first request is
`51.014041–51.406250% / 1.277344–1.285156 MiB`. These are the reference results of the runback, not the new hard threshold;
The official output is still calculated according to the fixed contract p 99 rule above, the orientation log `REPORT_ONLY`.

<a id="l2-tizen-native-evidence"></a>
### Tizen Processes and Tools Cross-View

This section reproduces [`tizen_native_evidence_20260904.md`](tizen_native_evidence_20260904.md),
Not S 4 / gst access matrix. It only validates Tizen daemon, Tizen `memps`, official repository
Can `gdb` and glibc `malloc_info` cross-witness the same recovery event?
[`fixed_contract.json`](../tools/runners/tizen_native_evidence_20260904/fixed_contract.json)
Yes, the boundary is known to be closed: T 1, `1/5`, UI Release Phase `0/1`, T 2 two presamples between
`119.806876910/119.856460299 s`, both slightly lower than 120 s on fixed contracts.

T 2 M 7 `rest` of the current publicly available compact package is approximately `5.84 MiB`, with three main stacks in descending order
`272 / 4 / 4 KiB`; Tizen `memps [heap]` corresponds to the item 's calibration. The above is only current
The observations of the completed cells, not the receiving and inspection threshold, are entered.
[`summary.json`](../data/raw/tizen_native_evidence_20260904/summary.json) with
[`cells_derived.tsv`](../data/raw/tizen_native_evidence_20260904/cells_derived.tsv).

First implement this guide with a triple identity/environment door and keep status-monitor, dmesg, zram and governor
Prevalue. The mirror initially does not have `gdb`; the following is the only value of the original image from the official Base Toolchain
`20260813.050338` Fast download and check 6 ARM RPM, pre-check services, and ensure that the size budget is applied
Root partition still has at least `1.2 GiB`:

```sh
export NATIVE_ADDR='<TEST_BOARD_IP>'
export NATIVE_SERIAL="$NATIVE_ADDR:26101"
export NATIVE_REMOTE='/opt/usr/glibc_memopt/tizen_native_evidence_20260904'
export NATIVE_HOST='board_results/tizen_native_evidence_20260904_reproduction'
export NATIVE_MEDIA='/path/to/small_320x240.mp4'
mkdir -p "$NATIVE_HOST"

SDB_SERIAL="$NATIVE_SERIAL" sh \
  tools/runners/s4_retention_20260901/preflight_gate.sh "$NATIVE_HOST/preflight"
grep -Fx IDENTITY_AND_ENV_GATE_PASS "$NATIVE_HOST/preflight/gate_verdict.txt"
sha256sum "$NATIVE_MEDIA"
# It must be equal to 3 df 34 a 234 c 69 d 51 d 543 aed 8 d 379 aa 0 e 18 fe 01839 e 20 ac 213 a 1 b 3061 acb 67 f 72 d

sh tools/runners/tizen_native_evidence_20260904/manage_gdb_official_snapshot.sh \
  install --ip "$NATIVE_ADDR" --cache "$NATIVE_HOST/rpm-cache"
```

Helper's complete installation collections are `gdb-16.3-1.1.armv7l`, `python3-3.14.2-1.5.armv7l`,
`python3-base-3.14.2-1.6.armv7l`, `libpython3_141_0-3.14.2-1.6.armv7l`,
`libgmp-4.2.1-1.6.armv7l`, `gdbm-1.8.3-1.7.armv7l`, total installation volume
`53,010,679 B`. If any SHA, service pre-screening or space door fails, stop and no mobile warehouse or alternative package is used.
Run § 1.2 first on `alloc_bench` PID starting this round after installation
[`trim_via_gdb.sh`](../tools/reclaim_probe/trim_via_gdb.sh), request trim return value exists, setach
The PID is still alive; it is forbidden to place the first attach self-detection on the system process.

Send media and two scripts, and check media SHA again at the end. Official T1 uses a controller without override;
The current freeze combination is expected to stop in non-zero status after T1_1 and must be pulled back without changing parameters.
T 2 can be executed as a stand-alone phase after EOS is published:

```sh
sdb -s "$NATIVE_SERIAL" push "$NATIVE_MEDIA" "$NATIVE_REMOTE/small_320x240.mp4"
sdb -s "$NATIVE_SERIAL" push tools/reclaim_probe/trim_via_gdb.sh \
  "$NATIVE_REMOTE/trim_via_gdb.sh"
sdb -s "$NATIVE_SERIAL" push \
  tools/runners/tizen_native_evidence_20260904/run_native_evidence_remote.sh \
  "$NATIVE_REMOTE/run_native_evidence_remote.sh"
sdb -s "$NATIVE_SERIAL" shell \
  "chmod 0755 '$NATIVE_REMOTE/trim_via_gdb.sh' '$NATIVE_REMOTE/run_native_evidence_remote.sh'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_NATIVE_ASSET_MODE || echo FAIL_NATIVE_ASSET_MODE"

sdb -s "$NATIVE_SERIAL" shell \
  "'$NATIVE_REMOTE/run_native_evidence_remote.sh'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_NATIVE_T1 || echo FAIL_NATIVE_T1" \
  | tee "$NATIVE_HOST/t1_invoke.txt"
sdb -s "$NATIVE_SERIAL" pull "$NATIVE_REMOTE" "$NATIVE_HOST/t1-board-pull"

sdb -s "$NATIVE_SERIAL" shell \
  "NATIVE_PHASE=t2 '$NATIVE_REMOTE/run_native_evidence_remote.sh'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_NATIVE_T2 || echo FAIL_NATIVE_T2" \
  | tee "$NATIVE_HOST/t2_invoke.txt"
sdb -s "$NATIVE_SERIAL" pull "$NATIVE_REMOTE" "$NATIVE_HOST/t2-board-pull"

python3 tools/runners/tizen_native_evidence_20260904/analyze_native_evidence.py \
  --t1-pull "$NATIVE_HOST/t1-board-pull" \
  --pull "$NATIVE_HOST/t2-board-pull" \
  --output "$NATIVE_HOST/derived"
```

Compared by General Health Gate upon completion Status/dmesg/zram, archive and verify all files and unload the current round 6 package
And clean up precise rotor directory only:

```sh
sh tools/runners/tizen_native_evidence_20260904/manage_gdb_official_snapshot.sh \
  remove --ip "$NATIVE_ADDR"
sdb -s "$NATIVE_SERIAL" shell \
  "test '$NATIVE_REMOTE' = /opt/usr/glibc_memopt/tizen_native_evidence_20260904 && find '$NATIVE_REMOTE' -depth -delete && test ! -e '$NATIVE_REMOTE'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_NATIVE_CLEANUP || echo FAIL_NATIVE_CLEANUP"
```

Identification/validity check as identity, media SHA, TSV/XML parable, PID + starttime unchanged,
`memps [heap]` corresponds to the project's main stack value, majflt/zram/OOM-LMK/Additional alarms are 0, and packages,
Directory, process, governor recovery. The amount recovered from the original process and the gdb containing ptrace do not have fixed bands;
They are reported only by observation, not by the S4 belt, or by the cost of hooks. Current completion and spacing deviations are correct
Recurring interpretation is `INCOMPLETE/PROTOCOL-DEVIATION`, not the whole round of PASS.

<a id="l2-tizen-native-evidence-b2"></a>
#### 2026-09-04 B 2: Fixed contract re-laying and page-wide estimater

B 2 does not rewrite the above-mentioned old; it runs the official GST 5 with a new contract and E 4 after the UI event, E 1-E 3 does not run again.
Authoritative specifications and results
[`fixed_contract.json`](../tools/runners/tizen_native_evidence_b2_20260904/fixed_contract.json)
And [`Report §6–§8`](tizen_native_evidence_20260904.md).

The original nanosecond time stamp confirms that the actual date of execution on the board is 2026-09-04. There is no pre-independence commission/tag, so the following
Content is re-encumbering of fixed contracts, not pre-registration; complete original pull local retention, availability as requested, public compacts
Not enough to run the complete `analyze_b2.py` alone.
B 2 is published with an expected output of: T 1' `5/5` for recycling `8/16/16/20/16 KiB`; four intervals
`120.122271759–120.142672892 s`; E 4 'rest `6019572 B`, Recycle `36 KiB`, heap
This is the same value-by-value as `memps`. The estimater for E 4 '`2200–7976 KiB` is certified with a history pair
`15/15` Outside; original field
[`B2 summary.json`](../data/raw/tizen_native_evidence_b2_20260904/summary.json) with
[`cells_derived.tsv`](../data/raw/tizen_native_evidence_b2_20260904/cells_derived.tsv).
Re-open the ID/environment door and prepare the outside media and GBS `alloc_bench`:

```sh
export B2_ADDR='<TEST_BOARD_IP>'
export B2_SERIAL="$B2_ADDR:26101"
export B2_REMOTE='/opt/usr/glibc_memopt/tizen_native_evidence_b2_20260904'
export B2_HOST='board_results/tizen_native_evidence_b2_20260904_reproduction'
export B2_MEDIA='/path/to/small_320x240.mp4'
export B2_ALLOC='/path/to/gbs/alloc_bench.armv7l'
mkdir -p "$B2_HOST"

sha256sum "$B2_MEDIA" "$B2_ALLOC"
# media = 3df34a234c69d51d543aed8d379aa0e18fe01839e20ac213a1b3061acb67f72d
# alloc = 88667139f69aac0e2b729a5ea62d7d6d14ba400dd9eb609fc25dfc5824efcffa
sdb -s "$B2_SERIAL" shell '
  k=$(uname -r) && a=$(uname -m) &&
  b=$(awk -F= "/^BUILD_ID=/{print \$2; exit}" /etc/os-release) &&
  g=$(rpm -q glibc) && m=$(awk "/^MemTotal:/{print \$2}" /proc/meminfo) && u=$(id -u)
  rc=$?; printf "kernel=%s\narch=%s\nBUILD_ID=%s\nglibc=%s\nMemTotal_kB=%s\nuid=%s\nRC=%s\n" "$k" "$a" "$b" "$g" "$m" "$u" "$rc"
  test "$rc" -eq 0 && test "${k#*rpi4}" != "$k" && test "$a" = armv7l &&
  test "$b" = tizen-unified-toolchain_20260814.092727_tizen-headed-armv7l &&
  test "$g" = glibc-2.40-1.6.armv7l && test "$m" = 8117408 && test "$u" = 0
  rc=$?; echo RC=$rc; test "$rc" -eq 0 && echo DONE_B2_PREFLIGHT || echo FAIL_B2_PREFLIGHT
' | tee "$B2_HOST/preflight.txt"
sdb -s "$B2_SERIAL" shell \
  < tools/runners/tizen_native_evidence_b2_20260904/recon_idle_remote.sh \
  | tee "$B2_HOST/enlightenment_idle_raw.txt"
sh tools/runners/tizen_native_evidence_b2_20260904/manage_gdb_official_snapshot.sh \
  install --ip "$B2_ADDR" --cache "$B2_HOST/rpm-cache"
```

Helper still allows only the six official snapshots described above to be installed by RPM, SHA and the `≥1.2 GiB` budget for cleaning the root sector.
After that, you have to do a self-study process in this cycle, attach self-measure and two pre-frozen detections; each plate-end command is only for the far end.
`RC=0` and corresponding `DONE_*`:

```sh
sdb -s "$B2_SERIAL" shell \
  "mkdir -p '$B2_REMOTE/selftest'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_SELFTEST_DIR || echo FAIL_SELFTEST_DIR"
sdb -s "$B2_SERIAL" push "$B2_ALLOC" "$B2_REMOTE/selftest/alloc_bench.armv7l"
sdb -s "$B2_SERIAL" push tools/reclaim_probe/trim_via_gdb.sh "$B2_REMOTE/selftest/trim_via_gdb.sh"
sdb -s "$B2_SERIAL" push tools/runners/tizen_native_evidence_b2_20260904/recon_gdb_selftest_remote.sh "$B2_REMOTE/selftest/recon_gdb_selftest_remote.sh"
sdb -s "$B2_SERIAL" shell \
  "chmod 0755 '$B2_REMOTE/selftest/'*.sh '$B2_REMOTE/selftest/alloc_bench.armv7l' && '$B2_REMOTE/selftest/recon_gdb_selftest_remote.sh'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_SELFTEST_INVOKE || echo FAIL_SELFTEST_INVOKE"

sdb -s "$B2_SERIAL" push "$B2_MEDIA" "$B2_REMOTE/small_320x240.mp4"
sdb -s "$B2_SERIAL" push tools/runners/tizen_native_evidence_b2_20260904/recon_gst_sequence_remote.sh "$B2_REMOTE/recon_gst_sequence_remote.sh"
sdb -s "$B2_SERIAL" push tools/runners/tizen_native_evidence_b2_20260904/recon_app_remote.sh "$B2_REMOTE/recon_app_remote.sh"
sdb -s "$B2_SERIAL" shell \
  "chmod 0755 '$B2_REMOTE/recon_gst_sequence_remote.sh' '$B2_REMOTE/recon_app_remote.sh' && '$B2_REMOTE/recon_gst_sequence_remote.sh'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_GST_RECON_INVOKE || echo FAIL_GST_RECON_INVOKE"
sdb -s "$B2_SERIAL" shell \
  "'$B2_REMOTE/recon_app_remote.sh' setting-myaccount-efl; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_APP_RECON_INVOKE || echo FAIL_APP_RECON_INVOKE"
```

GST reconnaissance must be 5/5 single-softly defunct, 30 seconds alive, buffer, ERROR = 0, total width
`≥300 s`; application must survive with starttime in 30 seconds and `-t` is not sent until all is passed
The version of the contract and the official runner are banned from editing at the end of the board:

```sh
sdb -s "$B2_SERIAL" push tools/reclaim_probe/trim_via_gdb.sh "$B2_REMOTE/trim_via_gdb.sh"
sdb -s "$B2_SERIAL" push tools/runners/tizen_native_evidence_b2_20260904/fixed_contract.json "$B2_REMOTE/fixed_contract.json"
sdb -s "$B2_SERIAL" push tools/runners/tizen_native_evidence_b2_20260904/run_b2_remote.sh "$B2_REMOTE/run_b2_remote.sh"
sdb -s "$B2_SERIAL" shell \
  "chmod 0755 '$B2_REMOTE/trim_via_gdb.sh' '$B2_REMOTE/run_b2_remote.sh' && sha256sum '$B2_REMOTE/fixed_contract.json' '$B2_REMOTE/run_b2_remote.sh'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_FORMAL_STAGE || echo FAIL_FORMAL_STAGE"
sdb -s "$B2_SERIAL" shell \
  "'$B2_REMOTE/run_b2_remote.sh'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_B2_FORMAL_INVOKE || echo FAIL_B2_FORMAL_INVOKE" \
  | tee "$B2_HOST/formal_invoke.txt"
```

Runner takes his own identity, environment, SHA, governor, Zram, dmesg and stability-monitor; T 1's absolute
Substantial cut-off time to ensure that the next-door injection starts at `≥120000000000 ns`. E 4's fixed for 5 applications 30 seconds
Survive./Could not close temporary folder: %s enlightenment M 7  and trim.Confirm 4 cores after exit.  `schedutil` , Again.
Generate lists, pull back and verify, eventually unpack, delete precise directories:

```sh
sdb -s "$B2_SERIAL" shell \
  "cd '$B2_REMOTE' && find . -type f ! -name manifest.tsv | LC_ALL=C sort | while IFS= read -r f; do n=\$(wc -c < \"\$f\") || exit 1; h=\$(sha256sum \"\$f\"); h=\${h%% *}; printf '%s\\t%s\\t%s\\n' \"\$f\" \"\$n\" \"\$h\"; done > manifest.tsv; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_MANIFEST || echo FAIL_MANIFEST"
sdb -s "$B2_SERIAL" pull "$B2_REMOTE/" "$B2_HOST/board_pull/"
python3 tools/runners/tizen_native_evidence_b2_20260904/analyze_b2.py \
  --pull "$B2_HOST/board_pull" --idle-log "$B2_HOST/enlightenment_idle_raw.txt" \
  --output "$B2_HOST/derived"

sh tools/runners/tizen_native_evidence_b2_20260904/manage_gdb_official_snapshot.sh \
  remove --ip "$B2_ADDR"
sdb -s "$B2_SERIAL" shell \
  "test '$B2_REMOTE' = /opt/usr/glibc_memopt/tizen_native_evidence_b2_20260904 && rm -rf -- '$B2_REMOTE' && test ! -e '$B2_REMOTE'; rc=\$?; echo RC=\$rc; test \$rc -eq 0 && echo DONE_B2_CLEANUP || echo FAIL_B2_CLEANUP"
```

B 2 's certainty/validity and tolerance/observation items are listed in § 8. host can also be calculated by word; `cmp`
It should be silent, but it is not the same algorithm as a plate recovery that passes:

```sh
python3 tools/analysis/validate_trimmable_estimator.py \
  data/raw/trimmable_estimator_20260905/cases.tsv \
  --output "$B2_HOST/trimmable-validation.tsv"
cmp "$B2_HOST/trimmable-validation.tsv" \
  data/raw/trimmable_estimator_20260905/validation.tsv
```

`15/15` Quantified decision on failure of pairs
[`trimmable_estimator_20260905.md`](trimmable_estimator_20260905.md).

## L 3 . Re-emergence of product plate measurements (optional)

It requires access to the product board, available remote key injections into the environment, and continued implementation of "read-only collection, no modification of configuration,
The product board addresses are externally dependent and are provided by PM before execution.
Address at that time; report must use an existing dissensitization code.

Collection contract
[`tools/runners/product_cyclic_target_probe_20260814/`](../tools/runners/product_cyclic_target_probe_20260814/).
Run `vk_preflight.sh` first, verify the key and life cycle; then start in parallel
`collect_timeseries.sh` and `run_vk_rounds.sh`. Collect scripts for fixed writing boardends
`/tmp/product_cyclic_target_probe_20260814`, must be cleaned up and reviewed for non-existent recovery.

```sh
export PRODUCT_SERIAL='<PRODUCT_BOARD_IP>:26101'
export PRODUCT_HOST='board_results/product_cyclic_target_probe_reproduction'
mkdir -p "$PRODUCT_HOST/scripts"
test ! -e "$PRODUCT_HOST/raw"

sdb -s "$PRODUCT_SERIAL" push tools/runners/product_cyclic_target_probe_20260814/vk_preflight.sh /tmp/vk_preflight.sh
sdb -s "$PRODUCT_SERIAL" push tools/runners/product_cyclic_target_probe_20260814/collect_baseline.sh /tmp/collect_baseline.sh
sdb -s "$PRODUCT_SERIAL" push tools/runners/product_cyclic_target_probe_20260814/collect_timeseries.sh /tmp/collect_timeseries.sh
sdb -s "$PRODUCT_SERIAL" push tools/runners/product_cyclic_target_probe_20260814/run_vk_rounds.sh /tmp/run_vk_rounds.sh
sdb -s "$PRODUCT_SERIAL" shell 'sh /tmp/vk_preflight.sh'
sdb -s "$PRODUCT_SERIAL" shell 'sh /tmp/collect_baseline.sh'
sdb -s "$PRODUCT_SERIAL" shell 'SAMPLES=660 sh /tmp/collect_timeseries.sh' >"$PRODUCT_HOST/collector.stdout" 2>&1 &
collector_host_pid=$!
sdb -s "$PRODUCT_SERIAL" shell 'sh /tmp/run_vk_rounds.sh' >"$PRODUCT_HOST/runner.stdout" 2>&1
wait "$collector_host_pid"
sdb -s "$PRODUCT_SERIAL" pull /tmp/product_cyclic_target_probe_20260814 "$PRODUCT_HOST/raw"
```

Released analyser relies on the original `raw/` and script `scripts/` homogene layout; running after copying:

```sh
cp tools/runners/product_cyclic_target_probe_20260814/analyze_cyclic.py "$PRODUCT_HOST/scripts/analyze_cyclic.py"
python3 "$PRODUCT_HOST/scripts/analyze_cyclic.py"
python3 tools/runners/cyclic_fall_attribution_20260901/analyze_attribution.py \
  --timeseries "$PRODUCT_HOST/raw/timeseries.tsv" \
  --keys "$PRODUCT_HOST/raw/key_timeline.tsv" \
  --published-analyzer "$PRODUCT_HOST/scripts/analyze_cyclic.py" \
  --output "$PRODUCT_HOST/attribution"
```

When the reconciliation is completed, the exact `/tmp` directory and four supporting scripts above are deleted, and the PID is reviewed as the target remains unchanged,
The temporary path does not exist and the original cleanup is saved. L 3 is not executed without prejudice to L 1's by-the-word recalculation of published numbers.
L 2 does not affect the independent runback over the board of S 4 Demo.

```sh
sdb -s "$PRODUCT_SERIAL" shell 'test /tmp/product_cyclic_target_probe_20260814 = /tmp/product_cyclic_target_probe_20260814 && rm -rf /tmp/product_cyclic_target_probe_20260814 /tmp/vk_preflight.sh /tmp/collect_baseline.sh /tmp/collect_timeseries.sh /tmp/run_vk_rounds.sh && test ! -e /tmp/product_cyclic_target_probe_20260814; rc=$?; echo RC=$rc; test $rc -eq 0 && echo DONE_PRODUCT_CYCLIC_CLEANUP || echo FAIL_PRODUCT_CYCLIC_CLEANUP'
```

## Recurring contracts reported on the follow-up board

Since this Guide, any cycled report on board must be accompanied by a “recurring” subsection and as a review entry:

- Give the wheel `tools/runners/<>/` path;
- Linking to parameter specifications before the result freeze, and prohibiting recasting on the basis of result;
- Lists the definitive acceptances, the Validity Gates and the cross-board/spread load bands;
- The method of determining the identity, integrity, exit signs, site recovery and clean-up.
- Give pre- and post-danger alarm count and new attribution; distinguish registered by v 2
  After actual hits  `EXPECTED` , Unobserved  `REGISTERED/NOT-EVALUATED` , We’re not registered.  `FAIL`
  With non-other/ unknown `REPORT_ONLY`. The expected police must meet the reasons,
  Window, owner and quantitatively upper bounds, with archiving completed, precise clean-up and secondary review; the registration form and reporting fields are available
  [`health_gate_template.md`](../tools/reproduce/health_gate_template.md).

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/demo_reproduction_guide_20260901.md)
