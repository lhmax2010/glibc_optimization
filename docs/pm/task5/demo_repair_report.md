# Demo repair and translation audit

The repair starts from demo `4b0dea4` and compares each changed path against the frozen `demo-v14` tree. The forward demo commit is `cff99e20d447507bbab70ad2c4ab2ca980b8b6fd`. It restores three English originals with policy edits and removes process identities and binary-path pairings from the TV report. The full sentence-by-sentence retranslation remains incomplete. The 95 mixed or non-English originals contain 135,054 non-Latin source characters. The current drafts contain wording inversions and missing literals. A full fidelity review is required before replacing them.

The audit covers 130 changed paths. It classified 13 frozen originals as English and 117 as other or mixed language based on CJK and other non-Latin writing in the source text. Of those paths, 32 were already deleted by the published demo policy pass. The three restored English files passed the checks apart from one documented socket-name exception. The TV report received a privacy-only change preserving the current demo wording and measured figures elsewhere in the file. Its numeric and identifier mismatches versus the frozen original remain open.

Across the 98 surviving paths, 30 failed the replacement-glyph check, 85 the number/unit check, 46 the symbol check, 74 the identifier check, 13 the verdict check and one the terminology check. All passed the language-script scan. The current demo link check resolved 1,109 local links. Token equality checks are mechanical and do not establish semantic fidelity.

## Exceptions and remaining work

- The socket basename in the runner was neutralized as a single shell token. This mandatory terminology change is the one identifier exception in the restored English set.
- The TV report's binary-path and process aliases are deliberate identity exceptions. The translation mismatches that predate this repair still require remediation.
- The existing policy removals are outside the translated-file checks. The original tag and its archived files were preserved.
- The reviewed paired-median rule, signed net reduction, acceptance formulas, hardware-identity statement and commands still need a validated translation pass. Numeric and verdict checks alone miss inverted meaning.

## Per-file results

“English restored” denotes a frozen original with required policy edits. “Privacy only” denotes the scoped TV correction. “Unrepaired translation” denotes the previously published text. Local links passed for every surviving file. The checks compare signed number/unit tokens, technical identifiers, comparison/arrow symbols and verdict counts with the frozen source.

| File | Original language | Disposition | Glyphs | Numbers/units | Symbols | IDs | Verdicts | Terms | Language | Links |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Pass | Pass | Pass | Pass |
| `README.zh-CN.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `data/raw/demo_v10_delivery_20260908/gbs/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Pass | Pass | Pass | Pass |
| `data/raw/demo_v11_delivery_20260908/gbs/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `data/raw/demo_v12_delivery_20260911/gbs/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `data/raw/demo_v12_delivery_20260911/tag_sha_closure/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Pass | Pass | Pass | Pass |
| `data/raw/demo_v12_delivery_20260911/weekend/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Pass | Pass | Pass | Pass |
| `data/raw/demo_v13_delivery_20260915/README.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `data/raw/demo_v13_delivery_20260915/verification.json` | English | Policy removal | — | — | — | — | — | — | — | — |
| `data/raw/demo_v7_delivery_20260907/gbs/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `data/raw/demo_v7_delivery_20260907/gbs/superseded_precommit/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `data/raw/demo_v9_delivery_20260907/gbs/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Pass | Pass | Pass | Pass |
| `data/raw/gbs_rebaseline_20260903/gst_retry2/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `data/raw/product_release_ratio_timeseries_20260814/raw/operations.log` | English | Policy removal | — | — | — | — | — | — | — | — |
| `data/raw/system_level_before_after_20260908/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `data/raw/system_level_before_after_20260908/accepted_matrix/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Pass | Pass | Pass | Pass |
| `data/raw/system_level_before_after_20260908/cleanup_audit_20260911/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `data/raw/system_level_before_after_20260908/cleanup_restricted_20260911/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Pass | Pass | Pass | Pass |
| `data/raw/system_level_before_after_20260908/cleanup_single_20260911/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Pass | Pass | Pass | Pass |
| `data/raw/system_level_before_after_20260908/completed_prefix/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `data/raw/system_level_before_after_20260908/execution/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `data/raw/system_level_before_after_20260908/g4_authorized_20260910/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `data/raw/system_level_before_after_20260908/resume/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Fail | Pass | Pass | Pass |
| `docs/INDEX.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `docs/a_anchor_replication_20260904.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/a_ceiling_lldb_probe.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/ab_matrix_batch1_zh.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/alloc_bench_impl_report.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/alloc_bench_spec_v1_1_delta_zh.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/alloc_bench_spec_v1_1a_zh.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/alloc_bench_spec_v1_zh.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/alloc_bench_v11_impl_report.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/alloc_bench_v11a_impl_report.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/board_ab_batch1_report.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/board_ab_batch25_report.md` | Other or mixed | Unrepaired translation | Pass | Pass | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/board_ab_batch2_report.md` | Other or mixed | Unrepaired translation | Pass | Pass | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/board_baseline_llvm_image_20260831.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/changes_since_demo_v2.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/chromium_load_diagnosis.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/chromium_url_entry.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/cyclic_fall_f2_f3_validation_disagreement_20260901.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/cyclic_fall_mechanism_attribution_20260831.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/cyclic_fall_mechanism_attribution_v2_20260901.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/cyclic_profile_replication.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/cyclic_s2_board_replication_20260831.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/demo_narrative_20260901.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/demo_package_20260902.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/demo_rehearsal_20260902.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/demo_report.html` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `docs/demo_reproduction_guide_20260901.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `docs/demo_v12_delivery_20260911.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `docs/demo_v12_delivery_blocker_20260911.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/demo_v13_delivery_20260915.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/gbs_heldout_validation_20260904.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/gbs_rebaseline_20260903.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/glibc_memopt_program_status_report_zh.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/gst_trim_cost_20260901.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/l6_applicability_curve.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/l6_ffmpeg_swdecode_probe.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/l6_gst_release_phase_probe.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/l6_release_phase_scale.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/l6_target_feasibility.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/l6_tf_chromium_probe.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/l6_ui_release_phase.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/overnight_summary_20260908.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `docs/pg0_decisive_probe.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/pm_decisions.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `docs/product_cyclic_target_probe.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/product_landing_recommendation_20260901.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/product_m7_feasibility_20260902.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/product_plateau_probe.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/product_release_ratio_timeseries.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/reclaim_ceiling_probe.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/repo_migration_plan.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/review_dlconf_rss_spotcheck_codex.md` | English | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_fix_20260903.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `docs/review_glibc_memopt_claude-opus-4.8.md` | English | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_glibc_memopt_codex_gpt5.md` | English | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_glibc_memopt_kimi.md` | English | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_glibc_memopt_v22_claude-opus-4.8.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_glibc_memopt_v22_codex_gpt5.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_glibc_memopt_v22_kimi.md` | English | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_glibc_memopt_v23_claude-opus-4.8.md` | English | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_glibc_memopt_v23_gpt5.md` | English | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_glibc_memopt_v23_kimi.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_program_status_claude-opus-4.8.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_program_status_gpt5.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_program_status_kimi.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_prompt_glibc_memopt.md` | English | English restored | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| `docs/review_protocol_v2_claude-opus-4.8.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_protocol_v2_gpt5.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_protocol_v2_kimi.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_tv_protocol_v1_claude-opus-4.8.md` | English | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_tv_protocol_v1_gpt5.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/review_tv_protocol_v1_kimi.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/rpi4_graphics_diagnosis.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/rpi4_graphics_install.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/s4_reference_and_retention_trim_20260901.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/system_level_before_after_20260908.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `docs/tizen_glibc_memopt_design_v1.md` | English | English restored | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| `docs/tizen_glibc_memopt_design_v2.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Fail | Pass | Pass |
| `docs/tizen_glibc_memopt_design_v2_zh.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/tizen_glibc_protocol_v2_zh.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/tizen_native_evidence_20260904.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/tool_provenance_20260903.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/trimmable_estimator_20260905.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/tv_board_recon_report.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/tv_phase_protocol_v1_zh.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/tv_recon3_report.md` | Other or mixed | Privacy only | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `docs/twoday_summary_20260910.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `docs/v12_review_brief.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `docs/v22_review_arbitration_zh.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `docs/weekend_redaction_20260911.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Pass | Pass | Pass | Pass |
| `docs/weekend_summary_20260914.md` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `tools/report/build_demo_report.py` | Other or mixed | Unrepaired translation | Pass | Fail | Fail | Pass | Pass | Pass | Pass | Pass |
| `tools/report/demo_README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Fail | Pass | Pass | Pass | Pass |
| `tools/report/demo_README.zh-CN.md` | Other or mixed | Policy removal | — | — | — | — | — | — | — | — |
| `tools/report/test_build_demo_report.py` | Other or mixed | Unrepaired translation | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| `tools/reproduce/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Pass | Pass | Pass | Pass |
| `tools/reproduce/deliverables_manifest.json` | Other or mixed | Unrepaired translation | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| `tools/reproduce/test_host.py` | Other or mixed | Unrepaired translation | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| `tools/runners/batch1/generate_board_ab_report.py` | Other or mixed | Unrepaired translation | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| `tools/runners/demo_v7_delivery_20260907/README.md` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Pass | Pass | Pass | Pass |
| `tools/runners/l6_applicability_curve_20260813/generate_report.py` | Other or mixed | Unrepaired translation | Pass | Fail | Pass | Pass | Pass | Pass | Pass | Pass |
| `tools/runners/product_release_ratio_timeseries_20260814/scripts/run_representative_operations.sh` | English | English restored | Pass | Pass | Pass | Exception | Pass | Pass | Pass | Pass |
| `tools/runners/system_level_before_after_20260908/README.md` | Other or mixed | Unrepaired translation | Fail | Fail | Fail | Fail | Fail | Pass | Pass | Pass |
| `tools/runners/system_level_before_after_20260908/contract.json` | Other or mixed | Unrepaired translation | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| `tools/runners/system_level_before_after_20260908/test_sdb_request.py` | Other or mixed | Unrepaired translation | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| `tools/runners/system_level_before_after_20260908/test_single_cleanup.py` | Other or mixed | Unrepaired translation | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| `tools/runners/tool_provenance_20260903/test_host.py` | Other or mixed | Unrepaired translation | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
