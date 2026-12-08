# Demo-v 7 host to deliver authentication supplements

This round will only be used to repair the delivery tool behavior and documentation and to make the old records public. The following two scripts will not connect to the plate end:

```sh
python3 tools/runners/demo_v7_delivery_20260907/publish_gst_retry2.py \
  --workflow board_results/gbs_rebaseline_20260903/workflow_retry2 \
  --output <new-public-gst-directory>
python3 tools/runners/demo_v7_delivery_20260907/publish_gbs_build.py \
  --bundle <successful-gbs-output-dir> --log <raw-workflow-log> \
  --output <new-public-build-directory>
```

The first script calls the existing gst analyser to verify the full pull and compares it to the original bytes without copying the statistical logic.
A second script review has generated four Hashes, archived for a summary, dissensitized host warehouse path.
Publicly available at [`gst retry2`](../../../data/raw/gbs_rebaseline_20260903/gst_retry2/README.md).
With [`Real GBS Build`](../../../data/raw/demo_v7_delivery_20260907/gbs/README.md).
The default minimum/damaged tool matrix entry is still the following:
[`predelivery_check.sh`](../../reproduce/predelivery_check.sh).
