# Task 10 evidence

Run `python3 docs/pm/task10/evidence/tables.py` from a public checkout to regenerate every delimited report table from the sanitized observations. It requires only the standard library. [Build and probe receipt](receipt.json) records tool versions, input/catalog hashes, linked artifact hashes and the QEMU checks. The five final DSOs from this run are retained locally under `temp/private/task10/artifacts/{c0,c1,c2,c3,g0}/`. The source RPM's embedded revision and Meson defaults are documented in the report.

To repeat the measurements on the research host, use the retained Task 4 snapshot, Task 7 per-PID RELRO/RW join, Task 8 public debug pairs, Task 9 B0 manifests, original armv7l GBS roots and existing pyelftools installation. Start at the workspace root and set HOST_GBS_LOCK to the PM-specified shared lock file. The following sequence takes the shared lock for the complete heavy step. The private input package catalogs resolve alias-to-package identities. Reference URLs can roll forward; use the recorded catalog and RPM digests to identify the measured artifacts. Build output hashes can change with source paths embedded in debug information.

```bash
flock -x "${HOST_GBS_LOCK:?set to the absolute shared lock path specified by the PM}" bash -eu <<'RUN'
e=docs/pm/task10/evidence
export PYTHONPATH=temp/private/task8/python PYTHONDONTWRITEBYTECODE=1
bash "$e/prepare.sh"
python3 "$e/catalog.py"
python3 "$e/catalog.py" --archive
python3 "$e/build_deps.py"
bash "$e/build.sh" c0 c1 c2 c3 g0
bash "$e/probes.sh" > temp/private/task10/probes.log
python3 "$e/inventory.py"
python3 "$e/references.py"
python3 "$e/model.py"
python3 "$e/abi_sources.py"
python3 "$e/lookup_inputs.py"
python3 "$e/mergers.py"
python3 "$e/receipt.py"
python3 "$e/tables.py"
RUN
```

- [Build metrics](builds.json) include all exported thorvg virtual tables and typeinfo objects for each variant. [ABI source screen](abi-source.json) uses hashed source paths and line numbers. The two line-44 hits in the public consumer are wrappers inheriting an internal consumer class. [TV consumer imports](thorvg-clients.json) list all observed direct consumers.
- [Reference comparisons](matches.json) record TV and public triples in the order RELRO bytes, .data.rel.ro bytes and DSO-wide dynamic relocations. Candidate RPM digests identify the public reference trials. A match requires all three metrics and a debug ELF with the runtime build ID. Object alignment reuses the existing [Task 9 B0 implementation](../../task9/evidence/align_tables.py).
- [Cohort order](cohorts.json), [B0/dynamic-symbol attribution](vtables.json) and the [per-process ledger](dirty-ledger.json) support the C++ ranking. Ledger values are RELRO and RW Private_Dirty in KiB. The [all-library sharing model](sharing.json) supplies page counts, per-DSO caps and page-set unions. Values are estimated upper bounds.
- [Lookup-table inputs](lookup-inputs.json) distinguish actual armv7 pass output, TV binary screening and source-attributed entries. [LTO groups](mergers.json) include per-member protected/writable section payloads, incoming NEEDED edges and estimated costs.
