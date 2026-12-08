# Demo-v 10 Visible GBS Build Self-Certification

2026-09-08 Retrospect: This archive is the historical execution record of v 10, which is the same as JSON/TSV; the current delivery portal is already open
[v11 Clean Submission Build](../../demo_v11_delivery_20260908/gbs/README.md) supersed.
The following delivery of HEAD is accompanied by the verification of a description of v 10 at the time, without the use of the old proof to prove v 11 entry.

2026-09-08, host-only; clean submission `6a10812848f31170bacb70022b1b35fe9d161892`
Practically execute `bash tools/reproduce/reproduce.sh gbs --output-dir <new-dir>`. This round only validates
• Cleaned access and delivery tools, unconnected, without adding or changing experimental measurements, receiving and inspection belts, held-out or conclusions.

- [`execution_provenance.json`](execution_provenance.json): checker before calling GBS
  Recording of clean HEAD, trity=false and six documents Git bytes SHA; including the full cleaning of the current round.
- [`build_summary.json`](build_summary.json):proof itself SHA, original gbs.log SHA,
  RPM NVR/Identity, three ELF SHA, actual argv, UTC, time-consuming and residual paths.
- [`workflow_summary.tsv`](workflow_summary.tsv): Filtered entry output, which contains the Overal PASS.

GBS reread proof comparative bytes and then verify JSON; output copy again. Same clean HEAD
publisher as it is and validates original logs and all products; two JSON moves before, after and after, three public files imported
Quiet before and after cmp. Three EF SHAs are the same as menise. Deliver the host test and verify the submission,
The delivery of HEAD and the current document is six bytes, and subsequent changes to these binding documents will have to be re-constructed for archiving.

GBS original log contains host path, not available; summary record `gbs_log_sha256` is available for execution upon receipt
`sha256sum gbs.log` check. The filter TSV cannot be used instead of the original log. The full package, RPM/ELF, is left locally on
`board_results/demo_v10_delivery_20260908/`, available on request.

RPM Outer Layer Metadata SHA Float and Root Masters builtroot cleanup failed according to the current code REPORT_ONLY, which is the most important source of data available in the world.
The ELF/identity door is not hidden, nor is it automatically removed.

```sh
sudo rm -rf -- /tmp/glibc-memopt-gbs-2890993-g7_r3wup
```

This is self-recorded evidence of integrity, not signature-level remote proof, and entry Hashi is the byte of the documents in the warehouse and not the identity of the caller.
See [workflow README](../../../../tools/reproduce/README.md#gbs-execution-provenance) for boundary.
[v9 Archive](../../demo_v9_delivery_20260907/gbs/README.md) Old JSON/TSV remains unchanged and implemented as previously
Submitted for review and no further claims of execution at the v 10 entrance.
