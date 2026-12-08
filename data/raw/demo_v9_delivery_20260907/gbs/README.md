# Demo-v 9 Visible GBS Build Self-Certification

2026-09-07, host-only.
Actual implementation on `de89a10bb187d0a1576aaf24a45b9586c55ba3c1`
`bash tools/reproduce/reproduce.sh gbs --output-dir <new-dir>`, non-post construction, unconnected plate end.
This record only validates the delivery tool and does not add or change experimental measurements, receiving and inspection belts, held-out or technical findings.

- [`execution_provenance.json`](execution_provenance.json) :schema v 2, at startup
  `dirty=false`, binding entry, checker, two config, best, six bytes of Git.
- Before [`build_summary.json`](build_summary.json): checker records proof SHA, original
  `gbs.log` SHA, RPM NVR/Identity, III ELF SHA, Actual argv, UTC/time-consuming and residual position.
- [`workflow_summary.tsv`](workflow_summary.tsv): Filtered original, non-original GBS log.

The proof bytes are the same as before the execution of SHA when the GBS returns; reread the full JSON verification; the output copy is again verified.
(a) Re-read the original log, proof, RPM/ELF under the same clean HEAD, only to remove records and not to replace Hash;
Two JSONs before, after and after the import of three public files, the cmp is silent. Three ELF matches the difference, and three are still silent.
`OVERALL PASS`. The subsequent submission must not change the six bound files, otherwise the archive will have to be reconstructed.

Original GBS merged stdout/stderr SHA as `gbs_log_sha256` in machine summary; original log contains
host path, private, complete original and RPM/ELF locally retained, available upon request. Received original `gbs.log`
After performing `sha256sum gbs.log` against this field; publicsher has actually completed this verification and cannot be used
`workflow_summary.tsv` instead of the original log. The complete local location is
`board_results/demo_v9_delivery_20260907/`.

RPM outer layer SHA does not change the NVR/ %files/ ELF hard door due to the change in archived metadata to `REPORT_ONLY`.
Root master file returns cleanup back to Permission denied, with residual recorded as `REPORT_ONLY`, no automatic sub
Deletes. Those who have the right to do so should first confirm the following only temporary directory attributions and then clean up:

```sh
sudo rm -rf -- /tmp/glibc-memopt-gbs-2533297-7mkw722o
```

This self-recording can check unexpected/quiet manipulations, not signature-level remote proof; entry Hashi is bytes of warehouse documents, not actual
Caller 's identity. The method and boundary are found in [`workflow README`](../../../../tools/reproduce/README.md#gbs-execution-provenance).
[`v8 True Build Record`](../../demo_v7_delivery_20260907/gbs/README.md) is still a history.
Its schema v 1 does not have new logs and expanded files for this round, and does not act as v 9 execution certificate.

2026-09-08 Following: This record is now a v 9 historical execution evidence, and JSON/TSV remains the same. v 10 purification portal is new
Clean submission of actual construction by [v10 Archive](../../demo_v10_delivery_20260908/gbs/README.md);
The old entry bytes in this record cannot be used to claim v 10 has been executed.
