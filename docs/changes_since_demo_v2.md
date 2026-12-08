> Public archive note: application/process names are aliases. Host-side paths are
> sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is
> intentionally public for reproducibility.

# Comparison of delivery changes since demo-v 2

- Compare starting point: submitted after annotated tag `demo-v2` Peel
  `959b4fb1f18327eaeb07f6b34d9055e993b6a2cd`
- Submitted by: `09075df049c700e9d577c265403e25beabd5023e`
- Delivery to: `e8be0e9652806eef1772dc8dd346770a38551b9d`
- `demo-v3 → demo-v4`: Refurbish the branch assumption of the delivery identity test and add three new forms of pre-delivery self-inspection; no measurement, acceptance tape or technical conclusion change
- `demo-v4 → demo-v5`: Close the third final round A section and close V 4-1 independently with the four previously fixed, uninvolved banded GBS-only help-out; then only deliver text, date path and snapshot identity
- `demo-v5 → demo-v6`: restore only the default host testes' hidden dependence on the RPM tool chain and expand the self-inspection before delivery to three cloned forms multiplied by four optional tools PATH; do not change any measurement, acceptance tape or conclusion
- Scope: Classification index used for the third tripartite review; no new measurements produced, no substitute for official reports
- Review order: `git log --reverse --oneline 959b4fb..e8be0e9`

`demo-v2` is submitted from the delivery snapshot that was then cut from the main, not from the current main; this table follows a common baseline
Main submission sequence lists the changes and maps each submission to the following discovery. `A-*` / `GBS-*`
[`number 2 Round review closed loop`](review_fix_20260903.md); the rest of the numbers are in this table
Definition, quoted item by item in the third review cycle.

See the current decisions on evidence level, acceptance aggregation and path priority.
[`PM The score of the award desk`](pm_decisions.md); this document only indexes the corresponding codes, documents and evidence submission.

## 1. Evaluation and repair of round 2

|Found Item Numbering|Submit|Change|Review entrance|
|---|---|---|---|
| A-1–A-10, GBS-11, GBS-13, GBS-14 | `20ab8c80d7b357254542dd841212ed8d7e7085c8` |corrected middle slot trim; uniform selection SHA; replayable build, manual/workworkflow consistency, deivery activity, GBS spec and host check|[`Closed-ringed List`](review_fix_20260903.md)|
| A-1, A-5, A-10, GBS-12 | `a6cf8fccc8478b5f06573d4189c5f7841fb55c5b` |Register the actual GBS RPM/ ELF identity, update the derivative HTML and source marker|[`GBS Build Record`](../data/raw/gbs_package_20260903/README.md)|
| R2-META | `c44a8a2d4287a26fd6e93276f65b6ea5388dcab2` |Enter the final submission map of A-1 – A-10, GBS-11 – GBS-14 to the closed loop record|[`Review and repair of records`](review_fix_20260903.md)|

## 2. GBS

|Found Item Numbering|Submit|Change|Review entrance|
|---|---|---|---|
| GBS-11–GBS-14 | `20ab8c80d7b357254542dd841212ed8d7e7085c8`, `a6cf8fccc8478b5f06573d4189c5f7841fb55c5b` |Add a new RPM 3 tool spec, nailed to Unified/Base snapshot, recording buildroot, NVR, RPM/ELF SHA; then state is "Standing Baseline"| [`packaging README`](../packaging/README.md), [`build_summary.json`](../data/raw/gbs_package_20260903/build_summary.json) |

## 3. Tool Source Statement and Cline Return

|Found Item Numbering|Submit|Change|Review entrance|
|---|---|---|---|
| SRC-0 | `e8fe1cd4fe35558b2aa1c913ee0b799755cbc819` |Fixing plain plain message failed to parse the verify when delivering labels; `report_only` changed to hint and failed| [`reproduce.sh`](../tools/reproduce/reproduce.sh) |
| SRC-1–SRC-3 | `f0549432073f5b8a5dd6ea39bc532d1203a0f4d9` |Parsing of four configurations, searching for three tools by package/Provides/filelists and zero hits; reviewing sec BuildRequires with official sources; issuing self-study source statements|[`Source report`](tool_provenance_20260903.md), [`Public summary`](../data/raw/tool_provenance_20260903/summary.json)|
| SRC-0-TEST | `0aa1a3d09959b4b1bc37cf31524a7c1e8edd8f8f` |`REPORT_ONLY` with real clean lines over main and `required` identity syntax for delivering snapshots|[`host Test`](../tools/reproduce/test_host.py)|

## 4. GBS heavy baseline and A 2 anchorpoint award

|Found Item Numbering|Submit|Change|Review entrance|
|---|---|---|---|
| RB-D1–RB-D5, RB-A-OUT | `01f9bb651e04ba3b0ad9a0d93cf5d044d51da4c8` |GBS workflow First round complete matrix found A/mixed outside of old belts; closed ring remote end SHA, Livedump, stdin, acceptance exit code and immediate cessation of five class implementers defects, maintaining stop door|[`GBS Heavy baseline §3`](gbs_rebaseline_20260903.md)|
| A2-HV, GBS-CALIBRATION | `840b9572ac8ce75b9615141fbdf46b098cd035d4` |12 g frozen/GBS fixed contract re-entangled H-V and formed v 4 calibration belt; final review noted that the GBS observation was involved in the construction of the belt, and therefore withdrew independence by concluding the preferred path, pending help-out validation|[`A2 Report`](a_anchor_replication_20260904.md), [`award JSON`](../data/raw/a_anchor_replication_20260904/decision.json)|

## 5 . Tizen Primary Evidence B / B 2

|Found Item Numbering|Submit|Change|Review entrance|
|---|---|---|---|
| B-T1, B-E1–B-E4, B-INT | `dff8ae677d38f51180fbb43c513319d464f74079` |Create cross-witnesses with official warehouses gdb using Tizen enlightenment, `memps`, `gst-launch-1.0`; retain T 1 `1/5`, E 4 `0/1` and two `<120 s` gaps; confirm that M7 rest does not amount to recoverable amount|[`Native evidence §3–§4`](tizen_native_evidence_20260904.md)|
| B2-T1, B2-E4, B2-INT | `a35413df78f22d68d9eaac2ea59e807005c7f2c2` |Fixed contract to replace official GST `5/5`, primary application `5/5` + E 4' `1/1` and 4 `≥120 s` and keep old cells unrecognised; original Naste time stamp confirmed execution date 2026-09-04|[`B2 Result`](tizen_native_evidence_20260904.md), [`B2 Summary`](../data/raw/tizen_native_evidence_b2_20260904/summary.json)|

## 6. Recoverable estimater

|Found Item Numbering|Submit|Change|Review entrance|
|---|---|---|---|
| EST-1–EST-4 | `a35413df78f22d68d9eaac2ea59e807005c7f2c2` |Add a new `<size>` whole page, top- and bottom-line estimater and certifier; strict pair `15/15` does not cover the facts and the direction is not consistent, and the decision is that the only diagnostic, non-quantifiable access door|[`Estimator report`](trimmable_estimator_20260905.md), [`validation.tsv`](../data/raw/trimmable_estimator_20260905/validation.tsv)|

## 7 . demo-v 3  - Shut up!

|Found Item Numbering|Submit|Change|Review entrance|
|---|---|---|---|
| CLOSE-1 | `09075df049c700e9d577c265403e25beabd5023e` |The product start-up contract was finalized in four by three of the old, with the addition of "Same Target, Same-Specific Trim Probe to a pre-fixed threshold" and the old text with date tracking|[`Recommendations for the Droppoint §1`](product_landing_recommendation_20260901.md)|
| CLOSE-2 | `09075df049c700e9d577c265403e25beabd5023e` |The Demo contract incorporates the GBS/v 4 calibration and Tizen birth B/ B 2; HTML adds four new chapters; the GBS path priority is subsequently reduced from final to help-out|[`Demo Contracts`](demo_package_20260902.md#delivery-contracts), [`HTML Decision-making portal`](demo_report.html#decision-gate)|
| CLOSE-3 | `09075df049c700e9d577c265403e25beabd5023e` |The new HTML border with the bilingual template has a very small fractioned presence and two estimaters are not available; preset to `demo-v3`|[`HTML Border`](demo_report.html#boundaries), `Chinese Template`, [`English template`](../tools/report/demo_README.md)|
| CLOSE-META | `accd86b38516939fe9b50111dca898fd1fadc69c` |Add this new index change and write demo-v 3 to the timeline| [`INDEX`](INDEX.md) |
| CLOSE-HTML | `20f5760aa73a97201ac815684bcc8eee830880bb` |Submits as a parent `09075df` containing all HTML inputs, freezing the source marker and bytes HTML| [`source marker`](../tools/report/source_commit.txt), [`HTML`](demo_report.html) |

## 8. demo-v 3  ⁇  demo-v 4

|Found Item Numbering|Submit|Change|Review entrance|
|---|---|---|---|
| DELIVERY-FIXTURE-1 | `demo-v4^{}` |The precise SHA tectonic identity test fixure from the current HEAD, no longer requires the source line to have a local `main`; visible returns three source forms: main, demo, detached-tag|[`host Test`](../tools/reproduce/test_host.py)|
| DELIVERY-PREFLIGHT-1 | `demo-v4^{}` |Add a new remote three-form mandatory self-check script; each form must be completed with a full host verify and a `PASS host-tests`, `OVERALL PASS`|[`predelivery_check.sh`](../tools/reproduce/predelivery_check.sh), [`Contracts executed`](../tools/reproduce/README.md#mandatory-pre-delivery-clone-matrix)|

`demo-v3` is reserved for audit; `demo-v4` carries only the above-mentioned fixure and self-checking before delivery, and increases with labels
The required delivery reference/entry pointers are updated without altering any available experimental data or conclusions.

## 9. demo-v 3

The following 13 may have submitted a complete non-consolidated list comprising `demo-v2..20f5760`, which appears in the above table:

```text
20ab8c8 fix(review): close round-2 A1-A10 and add GBS package
a6cf8fc build(gbs): record A10/GBS-12 artifacts and report
c44a8a2 docs(review): record round-2 A1-A10 GBS-11-14 commits
e8fe1cd fix(reproduce): tolerate unavailable delivery tag on main
f054943 docs(provenance): audit Tizen repos for demo tools
0aa1a3d test(reproduce): exercise full clone identity semantics
01f9bb6 fix(reproduce): stop on failed GBS board acceptance
840b957 board: rebaseline A anchors and promote GBS path
dff8ae6 Add Tizen native trim cross-witness evidence
a35413d evidence: close native B2 gaps and validate trim estimator
09075df docs(demo): finalize four-gate delivery contract
accd86b docs(demo): index changes since demo-v2
20f5760 build(report): freeze demo-v3 source provenance
```

This document is ultimately published without self-writing SHA; it only perfects the above-mentioned index of known submissions and does not carry new technology or
Measuring changes. The third round of evidence boundary can still be used for `demo-v3^{}` and `git log --reverse --no-merges
959 b 4 fb..demo-v 3 ^{} ` .  ` demo-v 4 ^{}` and
`git log --reverse --no-merges demo-v3^{}..demo-v4^{}`, avoids looping self-references.

The fourth round of delivery should be submitted as final snapshot by the Peel of `demo-v4^{}` and through the remote demo branch,
Decached `demo-v4` tag, default main complete three cloning forms verify bilingual README/INDEX
Links, HTML source-marker byte-cmp and desensitization scans. Experimental numbers are still available in the link's official report.
TSV/JSON is the only source of fact.

## 10. Third round of final trials, paragraph A

|Found Item Numbering|Submit|Change|Review entrance|
|---|---|---|---|
| N4-01 / V4-1–V4-4 | `8e117142211f8a66bef0de56337fb51017dec126` |Default Verify to real GBS build; v 4 down to calibration belt and restore the default for frozen items; B 2 date/ evidence level revision; new PM award table account and board prior to rotation tag rule; closed final review sub-item|[`number 3 Round closed circle`](review_fix_20260903.md), [`PM award`](pm_decisions.md)|

## 11. demo-v 4  ⁇  demo-v 5: 3rd final trial A/B closed circle

|Found Item Numbering|Submit / Tag|Change|Review entrance|
|---|---|---|---|
| N4-01 / V4-1–V4-4 | `8e117142211f8a66bef0de56337fb51017dec126` |Section A decoupling default verify to real GBS environment; downgradev 4 to calibration belt; withdraw recycling of the use of the belt sample for BGBS independent adoption; harmonize B 2 date/ evidence level and create PM account|[`number 3 run A Paragraph`](review_fix_20260903.md), [`PM The bill.`](pm_decisions.md)|
| A-CLOSURE | `a7e2379e787a1a1b1bb83440a2515d0994fa5484` |Refill A section to fix SHA, rebuild the derivative HTML and confirm that the default verify does not execute real construction under either/ without BBS and PATH|[`Restoration of records`](review_fix_20260903.md), [`workflow`](../tools/reproduce/README.md)|
| V4-1 / HELDOUT-CONTRACT |`1b6304c583a7ed2e03790ffe5308dabf158eb30c`;weight tag `gbs-heldout-contract-20260904`|Fixed GBS ELF x mixed/media-only x 2 duplicated four-barrel contract, existing v 4 closed-off judgement, anallyzer and runner; confirmed four non-replacement strip samples|[`Contracts`](../tools/runners/gbs_heldout_validation_20260904/contract.json), [`Pre-specification`](gbs_heldout_validation_20260904.md)|
| V4-1 / HELDOUT-RESULT | `7f6d95ff10a3dc5ef7a38ac3724dd9ce8473318a` |Paragraph B 4 4/4 falls into the post-frozen lockroom of v 4, identity, identity, status-monitor and clean-up door pass; closed V 4-1 by stand-alone sample, restored the default L 2 and frozen items option|[`held-out Report`](gbs_heldout_validation_20260904.md), [`Decision JSON`](../data/raw/gbs_heldout_validation_20260904/decision.json)|
| V4-1 / HELDOUT-HTML | `e8be0e9652806eef1772dc8dd346770a38551b9d` |Send results as source marker rebuild offline HTML to align the GBS priority of the delivery layer with independent help-out-based| [`HTML`](demo_report.html#s4), [`source marker`](../tools/report/source_commit.txt) |

The closure logic for V 4-1 is that the value of V 4 continues to be a ** calibration belt based on a sample of frozen/GBS belts**; also taken in the belt
GBS-only four cells submitted in advance and lightweight tag fixed and non-participated after freezing and obtained in the original closed compartment
4/4 PASS. So "GBS heavy baseline passes" is supported only by the help-out results, which cannot be pushed to the A 2 belt sample
Independent conclusions. `demo-v5`  Freezing this evidence level and path priority without changing any measurement numbers or acceptance belts.

## 12. demo-v 5  ⁇  demo-v 6: test environment dependent rehabilitation

|Found Item Numbering|Submit / Tag|Change|Review entrance|
|---|---|---|---|
| V5-RPM-DEPENDENCY | `demo-v6^{}` |Visible GBS environment failure and lock occupancy test no longer applies `rpm` / `rpm2cpio` / `cpio` from host; instead of fail-if-invoked self-incorporation of stakes to make RPM tool chain-free environments actually implement the asserted logic|[`host Test`](../tools/reproduce/test_host.py), [`Reliance on audit`](../tools/reproduce/README.md#default-host-test-dependency-audit)|
| V5-PREDELIVERY-12 | `demo-v6^{}` |The delivery front door was expanded from three cloned forms to three forms x GBS have/ have/ have x RPM tool chains with/ without 12 complete times verify; `minimal-git-python` becomes a mandatory environment|[`predelivery_check.sh`](../tools/reproduce/predelivery_check.sh), [`Delivery contracts`](demo_package_20260902.md)|

`demo-v5`  Retain for audit. `demo-v6`  Relative  `demo-v5`  Change test only fixture, Reliance on declaration, before delivery
The entry references required for self-inspection dimensions and increase with labels; no new or recalculated data on the board, nor technical judgement modifications.

## 13. demo-v6 → demo-v7

This time, only the delivery tool behaviour and document are amended without changing any measurement or technical conclusions.
`demo-v6` original tag retention; repairing advanced main, `demo-v7` is its complete snapshot with bilingual access, `demo-v7^`
This can be deciphered as the final moin of the current round. See [`The bill.`](pm_decisions.md) for PM decision-making.

|Found Number|Fix submission/reference|Closed-ring content and authentication|
|---|---|---|
| N6-01 / V6-02 | `demo-v7^` |Visible GBS missing environment, lock timeout, missing RPM/ any ELF non-zero exit; successfully fully settled, SHA validation; cleanup EPERM only reports. Overwrite success/deficient/facing/cleanup failure test and archive [`Real Build`](../data/raw/demo_v7_delivery_20260907/gbs/build_summary.json)|
| V6-01 | `demo-v7^` |PATH from exclusion to closed white list; Python  ⁇  3.10 door and complete system command list; 3 clones x 5 PATH (with minimum and damaged tools) acceptance|
| N6-02 / V6-1 | `demo-v7^` |Bad rpmspec with cause SKIPPED, static contract hard door retention; damaged tool integrity return|
| N6-03 | `demo-v7^` |help-out limit alloc_bench; [`9/3 retry2 gst It’s a tight one.`](../data/raw/gbs_rebaseline_20260903/gst_retry2/README.md) after validation to include public replaycmp|
| V6-2 / GBS-STATUS | `demo-v7^` |History build command separated from checker runback commands; Manifest command contained fixed source limit; Pending de facto retention date|
| V6-5 / V6-6 / V6-7 | `demo-v7^` |B/B 2 M 7 extract discrepancies disclosure; revision of the date of the estimate/product landing; INDEX completion report and PM account|
| N6-04 / V6-4 | `demo-v7^` |Follow-up contract Annotated tag + tagger/ delivery time +  ⁇  10 Actual audit interval; history tag not rewritten|

## 14. demo-v7 → demo-v8

Only self-certification mechanisms and document amendments for delivery tools, without changes to measurements, acceptance tapes, held-out independence or technical conclusions.
`demo-v7` Reservations, `demo-v8^` points to the final moin of the current round; concrete realization and validation see
[`number 5 Round closed circle`](review_fix_20260903.md) with
[`PM award`](pm_decisions.md).

|Found Number|Fix submission/reference|Change and Validation|
|---|---|---|
| N7-01 | `demo-v8^` |clean HEAD/dirty/ two scripts Hashi/ Python/UTC fingerprints at execution; publicsher reject missing/ drifting and move only; Git object and delivery byte match test; clean submission of real re-build and maintenance of old work tree records|
| N7-02 | `demo-v8^` |Lock/RPM tool/ unknown GBS environmental failure NOT-EVALUATED; IDable source error FAIL; missing product maintenance hard FAIL; pillar regression overlay|
| N7-03 | `demo-v8^` |White List Refuse Functions, aliases and non-enforceable files; 15 review, etc.|
| N7-02b / N7-06 | `demo-v8^` |README title limits alloc_bench; Packaging only workflow entry/ fixed payload source/ only builtroot/ default path/scope to include consistency testing|
| V6-8 / V6-9 / F12 | `demo-v8^` |Fixed repo byte comparison and mobile pointer grouping; change the introduction to two with an existing centre; and clear disclosure of homogeneity basis and lack of sole hardware serial number evidence|

## 15. demo-v8 → demo-v9

Only the tool is delivered to verify the reinforcement and document, without altering any measurement, acceptance tape, help-out independence or technical conclusions.
`demo-v8` Reservations, `demo-v9^` points to the final main of this round. For the basis of ratification, see
[`Round six. PM award`](pm_decisions.md), see item by item
[`Sixth round of repair records`](review_fix_20260903.md).

|Found Number|Fix submission/reference|Change and Validation|
|---|---|---|
| N8-01 | `demo-v9^` |Proof own byte SHA; reopen disk file after construction, JSON after byte; output/publishing copy review; hard to rewrite, cut, delete, and symbolic link replacement|
| N8-02 | `demo-v9^` |Python filesystem guide and shutil. which, untrusted shell command over; export target+ returns; environmental tags block auto-referral|
| CC N8-01 | `demo-v9^` |Two GBS config, climate, all tracked specs joined Git object Hashi; sskip-worktree four input manipulation tests|
| N8-03 / V8-1 | `demo-v9^` |Single column of missing file unknown/ Requires manual double sentencing; clarify the environment where missing file is vague  ⁇  source error  ⁇  unknown diagnostic priority|
| CC N8-02/N8-03 / N8-04 | `demo-v9^` |Self-recording rather than signing level remote certificates, boundary declaration of entry byte non-caller; original GBS log Hash archive/validation; dirty snapshot failed tag|

Achieved submission to `de89a10bb187d0a1576aaf24a45b9586c55ba3c1`; actual GBS on this clean HEAD
Build and publisher by adding [`v9 Build Self-Certification`](../data/raw/demo_v9_delivery_20260907/gbs/README.md),
Keeps the v 8 historical record. This is not a check-up on the board and does not change any of the original experimental data or conclusions.

## 16. demo-v9 → demo-v10

Only environmental purification and documentation is carried out at the entrance without altering measurements, receiving and inspection belts, and the independence of the held-out or technical conclusions.
`demo-v9` Reservations; `demo-v10^` points to the final moin of this round. See the basis
[`Round 7 PM award`](pm_decisions.md),
Achievement and validation are found in [`Restoration of records`](review_fix_20260903.md).

|Found Number|Fix submission/reference|Change and Validation|
|---|---|---|
| independent review N9-01 | `demo-v10^` |Check for unexported functions/ aliases before the shell normal command; real Python execve without a new shell; purification tag preset rejection; quinquies RC = 2 and not entered MODE|
| independent review V9-1 / CC N9-02 | `demo-v10^` |Lack of dependence and environmental injection separated for diagnosis; Modules tips rejected by full-volume functions synchronized with clean process commands; bilingual accesses|
| V10-DELIVERY-MATRIX | `demo-v10^` |15 extended to 18 grid: pre-desired rejection of the injection environment, full run verifiy; Main REPORT_ONLY, demo/tag required|
| CC N9-01 / F01 / F05 | `demo-v10^` |PM only desk records: whole proof counterfeit, media and complete package deliveries outside current threshold; formal release processing without changing current evidence intensity|

Fulfill the real GBS for submission of `6a10812848f31170bacb70022b1b35fe9d161892`; its clean HEAD
Build & Publicsher Validation, [v10 Execute Archive](../data/raw/demo_v10_delivery_20260908/gbs/README.md)
Ties the new entrance. v 9 original JSON/TSV is retained as history; this is not a new board measure.

## 17. demo-v10 → demo-v11

Only the entry point will trust the boundary and the route of the refusal to be reinforced, without altering the measurement, acceptance, held-out independence or technical conclusions.
`demo-v10` reserved; the original v 10 closed judgement of N 9-01 was revoked by the current N 10-01 orientation correction and the historical record was not erased.
`demo-v11^` points to the end of this round.
[`Orientation PM award`](pm_decisions.md), achieve and verify
[`Eighth round of repair records`](review_fix_20260903.md).

|Found Number|Fix submission/reference|Change and Validation|
|---|---|---|
| N10-01(1) | `demo-v11^` |Finally real Python calls nature back RC, not using shell exec/exit transfer refusal; text remains inert before the call; non-empty denial of diagnosis is output from Python|
| N10-01(2) | `demo-v11^` |POSIX Special built-in priority protection of the explosive entry; builtin is hidden or the item counter is not available and is not downgraded to an empty table|
| N10-01(3–4) | `demo-v11^` |43 Hard-assumption case-by-case assertion RC = 2 / non-empty diagnostic/no MODE and PASS/ zero-cost call; remote three clones x six environments 18 complete verify, plus 129 explicit refusal of probes|

Achieved submission of `3fe95c18a52e86ef45ad97ab0b6323737eecd311` has actually completed GBS
Build and publicsher verify; [v11 Archive](../data/raw/demo_v11_delivery_20260908/gbs/README.md)
Binds the new entry bytes, the old proof leaves a history of corresponding execution submissions. There is no plate-end connection or new experimental data.
## v 11  ⁇  v 12: Pre- and post-receipt control and delayed end-of-service integration

Final Delivery (2026-09-11): cecumain `60c102d39fcc6293d3a77ee2081fac83e4f60482`,
Demo/v 12 `9ff3fe9`, anantated tag object `26e46c4` (complete refs in summary below, delivery)
The branch/tag object does not require to be located within the main's no tag history. Segregation and GitHub remote 18/18 complete verify,
129/129 starts with a refusal to pass all; [Summary of weekends](weekend_summary_20260914.md),
[Full scope of review](v12_review_brief.md). The following old suspension/candidacy expressions are kept in history.

The weekend runs (2026-09-11 implementation; 09-12 to 09-14 batch):

|Discovery/authorization number|Rehabilitation of submission/entry points|Closed content|
|---|---|---|
| TCP-REDACTION / WEEKEND-A/D | `0518993f3e905eb6e3f32996bd88288187492134` |Three TCP 7 line/ 14 endpoint irreversibly occupied, public Hashi chain update, original Hashi and historical preservation|
| ENDPOINT-SCANNER |Ibid.; [Scanner](../tools/privacy/README.md)|Proc IPv 4 /IPv 6 /mapped, integer detection; CIDR/JSON/Digital Discretion Control; default verify All Tree Hard Doors|
| WEEKEND-B / SYSTEM-OVERVIEW |[Check notes](weekend_redaction_20260911.md)|Retain the original 21 cell number, mixed net negative system effect, G 4 ptrace border; do not overwrite evidence with a hint of approximity|
| HOST-CONTRACT-SHA / KNOWN-RESIDUE |`b5dd9483548dcbe5827461e5da24d9bee9bf2977`; [The bill](pm_decisions.md)|host fixedcommittee+two files Hash; board-end annotated door unchanged; four non-empty directories known|
| V12-DELIVERY |Full snapshot of the new main + bilingual README|v 11 reserved, v 12 must be archived; three clones x six environment and GitHub remote verification results are archived separately|

Only de-sensitization, host doors and delivery of materials are made public, without changing the accepted and accepted measurements, contracts, acceptances or derivative indicators.

- SYSTEM-CLEANUP-BOUNDS/PM-GDB-DIRECTORIES-20260911: The return of restricted directory implementers and failures,
  [c89c9abd1add883fd35850e805e9d4a7248b2eee](https://github.com/lhmax2010/glibc_optimization/commit/c89c9abd1add883fd35850e805e9d4a7248b2eee).
  The four non-empty directories are actually all kept, UID is restored and health checkout is closed. [evidence](system_level_before_after_20260908.md).
- SYSTEM-ABSOLUTE: a combination of existing `system-before-after-contract-20260908` contracts
  Received 18 + 3, no history STOP, no rerun; [Group certification](../data/raw/system_level_before_after_20260908/accepted_matrix/composition.json).
- DMO-SYSTEM-OverviEW: Add an absolute chapter after HTML digest, two lines of bilingual entrance, L 1 five cmp and
  Cross-carrier numerical assertion; [New Chapter](demo_report.html#system-effect), [Recost](demo_reproduction_guide_20260901.md#l1-system-before-after).
  Keeps the net effect of the mixed system negative, the G 4 boundary containing ptrace, the non-empty catalogue to check and the non-product gain.
- Only host recalculation/test of public messages is added without modification of existing startup injection protection, GBS/hold-out conclusions or
  A copy of the acceptance tape; see [PM The bill](pm_decisions.md) for the basis of the award.

2026-09-11  Previous cessation (historical reservations): above is the candidate integration, **It wasn’t cut. demo-v 12 **.Source Integrating Submission
`7093d8a60814b706f1f6809cf6b6d282a359c402`, HTML Build Submitted/ Real GBS clean HEAD
`4539139956b89d82864a93c57ce68b7b07bdc850`; [Build Certificate](../data/raw/demo_v12_delivery_20260911/gbs/README.md)
Adopted, but a new end-to-end re-play dependent contract tag failed to deliver eight sub-uses without tag fixure.
[Stop reporting](demo_v12_delivery_blocker_20260911.md) Retention root cause; no relaxed testing, no implementation of remote matrix.
Demo-v 11 is still valid for current delivery, and 21 is not affected by all old evidence.

2026-09-11 Follow-up PM Two-Fixing: `STOP_HOST_REPLAY_TAG_DEPENDENCY` Refurbishment Submitted
`b5dd9483548dcbe5827461e5da24d9bee9bf2977`, host read fixed committee, double file SHA-256
and strictly compares original bytes; three actual cloning patterns and re-advertising of missing objects, boarded,
The door is not changed. Four non-empty directories press `SYSTEM-GDB-KNOWN-RESIDUE` as
This time, the data or conclusions will not be changed. [Delivery and acceptance records](demo_v12_delivery_20260911.md)
Scratch status after the connection to [PM award](pm_decisions.md), which was previously discontinued.

Subsequent execution marks: repair and document `b5dd9483548dcbe5827461e5da24d9bee9bf2977` /
`2f0cb95745b9a8df6a6041a021b505e522f9809a` pushed main; new fully sighted TCP
Encoding address 7 has not been replaced, suspending the isolation matrix (only the first two) by the original PM stop rule, and not publishing v 12.
Data, contracts and old evidence are not rewritten, the configuration of the delivery is restored to v 11; [New Disable Record](demo_v12_delivery_20260911.md).

## v 12  ⁇  v 13: Revision of client calibre (2026-09-15)

Revisions and documents are made only to the client calibre and no changes are made to the measurement data, contracts, acceptance tapes or original derivatives.
The restoration submission and validation is in [Close the loops, one by one](demo_v13_delivery_20260915.md), and the award is in [PM The bill](pm_decisions.md).

|Found Number|Change|Counterport|
|---|---|---|
| N12-01 |G 3 cycle = 1 Disaggregated from full-cycle pool, with clear sources of benefits and costs|HTML system-effic/ system report / bilingual README/ builder assertion|
| N12-02 |System net effect is very poor with G4 RSS and NOT-DECTED is displayed locally|Idem and cross carrier tests; original gst orientation unchanged|
| N12-03 |Only 272/36 KiB, 8 – 20 KiB|text of the relevant report; HTML basearies original retained|
| N12-04/V12-3 |Missing historical object to provide fech restoration commands, explicitly publicly recalculated vs complete|host diagnostic negative controls, README/ Guide|
| N12-05 |**WITHDRAWN-BY-PM**, no longer repair display nit, entrance and certificate-proof to maintain v 12 original bytes|Fixed Base HTTP 404;do not replace pedal source, do not trigger ELF revalidation|
| V12-5/6, N12-07 |max field repeats the medium note, the count revision, the full-cycle and the first-cycle distinction|accepted_matrix README/ weekend report / Independent recovery test|
|Formal Release Account|Scan range, historical address, noise, history INDEX border with independent identity|PM bill, no doors.|

Demo-v 12 is reserved; demo-v 13 replaces bilingual access and uses annotated tags only on a full new main snapshot.
Continue to retain the stronger three clones x six environment 18 complete verify and 129 initiation of injection denial check.
2026-09-15  Before the award was dropped  STOP_GBS_PINNED_BASE_UNAVAILABLE :Base  20260813.050338
Repomd 404, Unified is still available and only new GBS construction has been shown to be affected, both the proof and the number.
This round does not change origin or rebuild.
`9b8cdfc` has entered its previous history, showing items withdrawn by `a77293d` and not re-introduced or rewritten
History. See [Current round of verification](demo_v13_delivery_20260915.md) for full matrix and remote delivery.

Delivery line: Çecumain `2bf46f2`, demo-v 13 company `1e8378a`, annotatated tag object
`0353ad4`; v 12 reserved. Segregation and GitHub each remote 18/18 complete verify, 129/129 refused
Adopted, additional demo/tag two HQ clones; HTML re-established cmp, link, dissensitisation all passed.
[Cicque back](../data/raw/demo_v13_delivery_20260915/README.md) was added to the main.
This round only updates the client calibre and documentation, N 12-05 withdrawals and source availability records, and does not change the measurement.

## v 13  ⁇  v 14: Registry and Scene Revision (2026-09-15)

|Found Number|Change|Authentication|
|---|---|---|
| CC N13-01 / independent review V13-1 |The current round runs the full v 13 delivery matrix to update machine reply; first checkback saves, partial adds supersed|predelivery_check Original entrance, three clones x six environments and 129 initiated, rejected, as presented in the delivery section|
| independent review N13-01 |Full cycle overview 41.8/45.2/16.0; G 2 first cycle 45.322245 % separated from full cycle 45.177290 %|Builder from integer KiB to assert independently that the cross vector is positive and variable negative|
| independent review V13-2 |G 2 Extremely Bad End 1 ulp Double rounded to official release recommended account|No change in present value or any derivative data|

Only return registrations and document calibration revisions are issued, and the mechanism, entry points, contracts, receiving and inspection belts, measurements and raw materials remain the same;
Demo-v 13 is kept. For full records see [Continuation of delivery](demo_v13_delivery_20260915.md) and
[PM The bill](pm_decisions.md).

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/changes_since_demo_v2.md)
