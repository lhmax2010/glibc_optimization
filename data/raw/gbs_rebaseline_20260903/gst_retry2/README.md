# GBS retry 2 gst has a tight evidence file

Measurement day: 2026-09-03. Open patch day: 2026-09-07 (N 6-03). This is old
[`GBS rebaseline`](../../../../docs/gbs_rebaseline_20260903.md) retry 2 six.
Not this new measurement, not the alloc_bench help-out four.

[`publication.json`](publication.json) Registers the full manual/ size list of Hashi,
The actual GBS gst/ reclaim_probe and the media SHA, as well as public documents SHA.
Rerun the original analyser, verify the Hash/size by document and confirm that the six derivatives are the same bytes as the original archive.
Complete originals are locally retained and are available upon request.

Rerun from open input (run at the root of the repository):

```sh
out=$(mktemp -d)
python3 tools/runners/gst_trim_cost_20260901/analyze_gst_trim_cost.py \
  --replay-cycles data/raw/gbs_rebaseline_20260903/gst_retry2/cycles.tsv \
  --output "$out"
cmp "$out/repetitions.tsv" data/raw/gbs_rebaseline_20260903/gst_retry2/repetitions.tsv
cmp "$out/arm_summary.tsv" data/raw/gbs_rebaseline_20260903/gst_retry2/arm_summary.tsv
cmp "$out/comparison.json" data/raw/gbs_rebaseline_20260903/gst_retry2/comparison.json
```

Expected: three `cmp` silently and exit code 0. Command output by
[`comparison.json`](comparison.json) corresponds to the original caliber; direction only reports.
[`health.json`](health.json) is the original health summary, which is publicly re-played without re-creating health observations.
Restart the entry from the full archive to
[`publish_gst_retry2.py`](../../../../tools/runners/demo_v7_delivery_20260907/publish_gst_retry2.py).
