#!/usr/bin/env python3
"""Build the self-contained Chinese glibc memory-optimization Demo report."""

from __future__ import annotations

import argparse
import csv
import html
import json
import math
import statistics
import subprocess
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def nearest_rank(values: list[float], quantile: float) -> float:
    ordered = sorted(values)
    return ordered[max(1, math.ceil(quantile * len(ordered))) - 1]


def scale(value: float, low: float, high: float, start: float, extent: float) -> float:
    if high == low:
        return start + extent / 2
    return start + (value - low) * extent / (high - low)


def servicea_chart(rows: list[dict[str, str]], rounds: list[dict[str, str]]) -> str:
    width, height = 980, 360
    left, top, plot_w, plot_h = 62, 24, 888, 270
    samples = [(int(row["sample"]), int(row["glibc_heap_pd_kb"])) for row in rows]
    xmin, xmax = samples[0][0], samples[-1][0]
    ymin, ymax = min(value for _, value in samples), max(value for _, value in samples)
    points = " ".join(
        f"{scale(sample, xmin, xmax, left, plot_w):.2f},{top + plot_h - scale(value, ymin, ymax, 0, plot_h):.2f}"
        for sample, value in samples
    )
    grid = []
    for index in range(5):
        y = top + plot_h * index / 4
        value = ymax - (ymax - ymin) * index / 4
        grid.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_w}" y2="{y:.1f}" class="grid"/>')
        grid.append(f'<text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end">{value / 1024:.1f}</text>')
    markers = []
    for item in rounds:
        round_id = esc(item["round"])
        peak_sample = int(item["peak_sample"])
        peak_value = int(item["peak_glibc_kb"])
        valley_sample = int(item["valley_sample"])
        valley_value = int(item["valley_glibc_kb"])
        px = scale(peak_sample, xmin, xmax, left, plot_w)
        py = top + plot_h - scale(peak_value, ymin, ymax, 0, plot_h)
        vx = scale(valley_sample, xmin, xmax, left, plot_w)
        vy = top + plot_h - scale(valley_value, ymin, ymax, 0, plot_h)
        markers.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="4" class="peak"/>')
        markers.append(f'<circle cx="{vx:.2f}" cy="{vy:.2f}" r="4" class="valley"/>')
        markers.append(f'<text x="{px:.2f}" y="{max(14, py - 9):.2f}" text-anchor="middle" class="round">{round_id}</text>')
    return f"""
<svg class="chart" viewBox="0 0 {width} {height}" role="img" aria-labelledby="servicea-title servicea-desc">
  <title id="servicea-title">ServiceA glibc heap Private Dirty Periodic timeline </title>
  <desc id="servicea-desc"> Top and bottom of the eight-round cycle; orange dots are peaks, green dots are valley dots.</desc>
  {''.join(grid)}
  <line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" class="axis"/>
  <polyline points="{points}" class="series"/>
  {''.join(markers)}
  <text x="18" y="{top + plot_h / 2}" transform="rotate(-90 18 {top + plot_h / 2})" text-anchor="middle">glibc heap PD (MiB)</text>
  <text x="{left + plot_w / 2}" y="330" text-anchor="middle"> Sequence number(1 s caliber)</text>
  <g class="legend"><circle cx="690" cy="346" r="4" class="peak"/><text x="700" y="350"> Peak </text><circle cx="770" cy="346" r="4" class="valley"/><text x="780" y="350"> Valley Bottom </text></g>
</svg>"""


def bar_chart(items: list[tuple[str, float, str]], *, title: str, unit: str, ceiling: float | None = None) -> str:
    width, height = 820, 300
    left, top, plot_w, plot_h = 80, 36, 700, 210
    maximum = ceiling or max(value for _, value, _ in items) * 1.18
    bar_width = min(110, plot_w / max(1, len(items)) * 0.55)
    slot = plot_w / len(items)
    bars = []
    for index, (label, value, css_class) in enumerate(items):
        x = left + slot * index + (slot - bar_width) / 2
        bar_h = value / maximum * plot_h
        y = top + plot_h - bar_h
        bars.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" height="{bar_h:.1f}" class="bar {css_class}"/>')
        bars.append(f'<text x="{x + bar_width / 2:.1f}" y="{y - 9:.1f}" text-anchor="middle" class="value">{value:.3f}</text>')
        bars.append(f'<text x="{x + bar_width / 2:.1f}" y="{top + plot_h + 23:.1f}" text-anchor="middle">{esc(label)}</text>')
    return f"""
<svg class="chart" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title)}">
  <title>{esc(title)}</title>
  <line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" class="axis"/>
  {''.join(bars)}
  <text x="20" y="{top + plot_h / 2}" transform="rotate(-90 20 {top + plot_h / 2})" text-anchor="middle">{esc(unit)}</text>
</svg>"""


def dot_chart(values: list[float]) -> str:
    width, height = 820, 190
    left, top, plot_w = 70, 42, 700
    low, high = min(values), max(values)
    dots = []
    for index, value in enumerate(sorted(values)):
        x = scale(value, low, high, left, plot_w)
        y = top + (index % 7) * 11
        dots.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.5" class="dot"/>')
    ticks = []
    for index in range(5):
        value = low + (high - low) * index / 4
        x = left + plot_w * index / 4
        ticks.append(f'<line x1="{x:.1f}" y1="125" x2="{x:.1f}" y2="132" class="axis"/><text x="{x:.1f}" y="151" text-anchor="middle">{value:.2f}</text>')
    return f"""
<svg class="chart" viewBox="0 0 {width} {height}" role="img" aria-label="153 Number of times GStreamer release-point trim Time-consuming distribution">
  <title>153 Number of times GStreamer release-point trim Time-consuming distribution </title>
  {''.join(dots)}
  <line x1="{left}" y1="128" x2="{left + plot_w}" y2="128" class="axis"/>
  {''.join(ticks)}
  <text x="{left + plot_w / 2}" y="178" text-anchor="middle">trim elapsed (ms)</text>
</svg>"""


def build(repo: Path, source_commit: str) -> str:
    raw = repo / "data/raw"
    guide = "demo_reproduction_guide_20260901.md"
    service_rows = [
        row for row in read_tsv(raw / "product_cyclic_target_probe_20260814/raw/timeseries.tsv")
        if row["target"] == "ServiceA"
    ]
    rounds = read_tsv(raw / "cyclic_fall_attribution_20260901/serviceA_fall_recheck.tsv")
    quality = json.loads((raw / "cyclic_fall_mechanism_attribution_20260831/cyclic_quality.json").read_text())
    attribution = json.loads((raw / "cyclic_fall_attribution_20260901/summary.json").read_text())
    release = read_tsv(raw / "cyclic_fall_attribution_20260901/release_ratio_phenotypes.tsv")
    plateau = read_tsv(raw / "cyclic_fall_attribution_20260901/plateau_cyclic_crosscheck.tsv")
    a2_cells = read_tsv(raw / "a_anchor_replication_20260904/a_cells.tsv")
    a2_decision = json.loads((raw / "a_anchor_replication_20260904/decision.json").read_text())
    heldout_cells = read_tsv(raw / "gbs_heldout_validation_20260904/heldout_cells.tsv")
    heldout_decision = json.loads((raw / "gbs_heldout_validation_20260904/decision.json").read_text())
    heldout_health = json.loads((raw / "gbs_heldout_validation_20260904/health.json").read_text())
    b_cells = read_tsv(raw / "s4_retention_20260901/b_cells.tsv")
    b_cycles = read_tsv(raw / "s4_retention_20260901/b_cycles.tsv")
    s4_health = json.loads((raw / "s4_retention_20260901/health.json").read_text())
    gst_cycles = read_tsv(raw / "gst_trim_cost_20260901/cycles.tsv")
    gst_reps = read_tsv(raw / "gst_trim_cost_20260901/repetitions.tsv")
    gst_comparison = json.loads((raw / "gst_trim_cost_20260901/comparison.json").read_text())
    batch_rows = read_tsv(raw / "demo_reproduction_20260901/batch_release_phase.tsv")
    native = json.loads((raw / "tizen_native_evidence_20260904/summary.json").read_text())
    native_health = json.loads((raw / "tizen_native_evidence_20260904/health.json").read_text())
    native_b2 = json.loads((raw / "tizen_native_evidence_b2_20260904/summary.json").read_text())
    native_b2_cells = read_tsv(raw / "tizen_native_evidence_b2_20260904/cells_derived.tsv")
    estimator_validation = read_tsv(raw / "trimmable_estimator_20260905/validation.tsv")
    acceptance = json.loads((repo / "tools/reproduce/acceptance_bands.json").read_text())
    system_dir = raw / 'system_level_before_after_20260908/accepted_matrix'
    system_summary = {(r['group'], r['arm']): r for r in read_tsv(system_dir / 'summary.tsv')}
    system_cycles = read_tsv(system_dir / 'cycles.tsv')
    system_gst = json.loads((system_dir / 'gst_comparison.json').read_text())
    system_proof = json.loads((system_dir / 'composition.json').read_text())
    assert system_proof['verdict'] == 'PASS_ACCEPTED_MATRIX_WITH_DELAYED_CLEANUP'
    assert len(system_proof['completed_cells']) == 21 and len(system_cycles) == 333
    # Positive controls: these are independently derived from the accepted,
    # frozen-analyzer TSVs; a changed customer number must fail the build.
    system_expected = {
        'G1': ('13328','7904','5.296875','40.696279','-0.176128','1.458574'),
        'G2': ('13468','7364','5.960938','45.322245','5.562368','1.478167'),
        'G3': ('8880','7024','1.820312','21.009919','1.945600','0.843612'),
        'G4': ('11884','11880','0.003906','0.033659','NA','1899.209517'),
    }
    system_fields = ('rss_pre_kib_median','rss_post_kib_median','rss_drop_mib_median',
        'rss_drop_pct_median','memavailable_net_mb_median','trim_elapsed_ms_median')
    for group, expected in system_expected.items():
        row = system_summary[group, 'trim']
        assert tuple(row[k] for k in system_fields) == expected
        if group != 'G4':
            assert system_summary[group, 'none']['rss_drop_mib_median'] == '0.000000'
            assert all(float(r['rss_drop_mib']) == 0 for r in system_cycles if r['group']==group and r['arm']=='none')
    system_g4 = [r for r in system_cycles if r['group']=='G4']
    # N12 positive controls: independently recompute display scopes from rows,
    # never change the fixed analyzer or its byte-identical derived TSVs.
    # N13 positive controls: allocator profiles use both cycles across three
    # repeats; assert integer-KiB-derived ratios, not the cycle=1 summary label.
    alloc_full = {}
    for group, expected in {'G1': '41.807953', 'G2': '45.177290'}.items():
        rows = [r for r in system_cycles if r['group']==group and r['arm']=='trim']
        assert len(rows) == 6 and {r['cycle'] for r in rows} == {'1', '2'}
        drops = [100 * int(r['rss_drop_kib']) / int(r['rss_pre_kib']) for r in rows]
        alloc_full[group] = statistics.median(drops)
        assert f'{alloc_full[group]:.6f}' == expected
        first = [100 * int(r['rss_drop_kib']) / int(r['rss_pre_kib'])
                 for r in rows if r['cycle']=='1']
        assert len(first) == 3
        assert f'{statistics.median(first):.6f}' == system_summary[group, 'trim']['rss_drop_pct_median']
    g3_rows = [r for r in system_cycles if r['group']=='G3' and r['arm']=='trim']
    g3_drops = [100 * int(r['rss_drop_kib']) / int(r['rss_pre_kib']) for r in g3_rows]
    g3_full = (statistics.median(g3_drops), min(g3_drops), max(g3_drops))
    assert len(g3_rows) == 153 and len({r['cycle'] for r in g3_rows}) == 51
    assert tuple(f'{v:.6f}' for v in g3_full) == ('16.038164','13.282648','21.043165')
    g3_cycle_medians = {cycle: statistics.median([100 * int(r['rss_drop_kib']) / int(r['rss_pre_kib'])
        for r in g3_rows if r['cycle']==cycle]) for cycle in {r['cycle'] for r in g3_rows}}
    assert g3_cycle_medians['1'] == max(g3_cycle_medians.values())
    assert system_gst['primary_cycles'] == '2-51'
    system_net = {}
    for group, expected in {'G1':('-0.167969','9.394531'), 'G2':('5.304688','8.136719'),
                            'G3':('1.855469','2.816406')}.items():
        values = [int(r['memavailable_net_kib']) / 1024 for r in system_cycles
                  if r['group']==group and r['arm']=='trim' and r['cycle']=='1']
        assert len(values) == 3
        median, spread = statistics.median(values), max(values)-min(values)
        assert (f'{median:.6f}', f'{spread:.6f}') == expected
        assert abs(median) <= spread
        system_net[group] = f'{median:+.6f};range {spread:.6f};NOT-DETECTED'
    g4_rss = [int(r['rss_drop_kib']) / 1024 for r in system_g4]
    assert (f'{statistics.median(g4_rss):.6f}', f'{max(g4_rss)-min(g4_rss):.6f}') == ('0.003906','0.089844')
    assert abs(statistics.median(g4_rss)) <= max(g4_rss)-min(g4_rss)
    assert [int(r['heap_drop_kib']) for r in system_g4] == [88,0,4]
    assert all(r['capture_majflt']=='0' for r in system_cycles)
    assert all(r['next_cycle_majflt'] in ('0','NA') for r in system_cycles)
    assert [r['idle_120s_minflt'] for r in system_g4] == ['1','0','1']
    assert all(r['memavailable_net_mib']=='NA' for r in system_g4)
    assert system_gst['delta_p99_ms'] == -1.652834
    assert system_gst['none_p99_repeat_dispersion_ms'] == 11.794149
    assert system_gst['business_cost_visible'] is False
    system_links = ('<a href="../data/raw/system_level_before_after_20260908/accepted_matrix/summary.tsv">summary.tsv</a> · '
        '<a href="../data/raw/system_level_before_after_20260908/accepted_matrix/cycles.tsv"> Periodicity TSV</a> · '
        '<a href="'+guide+'#l1-system-before-after">L1 Recost </a>')
    system_table = []
    for group, label in (('G1','mixed'),('G2','medium-only'),('G3','gst Decoding loop'),('G4','enlightenment Permanent Contrast')):
        r = system_summary[group,'trim']
        net = 'NA(None none Arm.)' if group=='G4' else system_net[group]
        scope = (f';G3 is 51 Periodic load, here cycle=1;Medium reduction for full cycle {g3_full[0]:.6f}%'
                 f'（{g3_full[1]:.2f}–{g3_full[2]:.2f}%）' if group=='G3' else '')
        rss_note = ';range 0.089844 MiB;NOT-DETECTED' if group=='G4' else ''
        cost = r['trim_elapsed_ms_median'] + ('(Ham gdb/ptrace)' if group=='G4' else '(Release Point Call)')
        system_table.append(f'<tr><td>{group} {label}</td><td>{float(r["rss_pre_kib_median"])/1024:.6f} → {float(r["rss_post_kib_median"])/1024:.6f}</td>'
            f'<td>{r["rss_drop_mib_median"]} / {r["rss_drop_pct_median"]}%{scope}{rss_note}</td><td>{net}</td><td>{cost}</td><td>{system_links}</td></tr>')

    expected_docs = (
        "docs/demo_narrative_20260901.md",
        "docs/product_landing_recommendation_20260901.md",
        "docs/demo_reproduction_guide_20260901.md",
        "docs/demo_package_20260902.md",
        "docs/tizen_native_evidence_20260904.md",
        "docs/trimmable_estimator_20260905.md",
        "docs/gbs_heldout_validation_20260904.md",
    )
    for relative in expected_docs:
        if not (repo / relative).is_file():
            raise FileNotFoundError(relative)

    releases = [int(row["total_release_kb"]) for row in rounds]
    peak_valley_median = statistics.median(releases)
    service_counter = quality["target_counters"]["ServiceA"]
    zram_total = sum(
        int(row["zram_orig_peak_to_valley_bytes"])
        for row in read_tsv(raw / "cyclic_fall_mechanism_attribution_20260831/cyclic_rounds.tsv")
        if row["target"] == "ServiceA"
    )
    release_counts = {"a": 0, "b": 0, "c": 0, "N": 0}
    for row in release:
        value = row["classification"]
        if value.startswith("a-"):
            release_counts["a"] += 1
        if "+b-" in value or value.startswith("b-"):
            release_counts["b"] += 1
        if value.startswith("c-"):
            release_counts["c"] += 1
        if value.startswith("n-"):
            release_counts["N"] += 1
    plateau_counts = {"a": 0, "b": 0, "c": 0, "N": 0, "U": 0}
    for row in plateau:
        value = row["classification"]
        if value.startswith("a-"):
            plateau_counts["a"] += 1
        if "+b-" in value or value.startswith("b-"):
            plateau_counts["b"] += 1
        if value.startswith("c-"):
            plateau_counts["c"] += 1
        if value.startswith("n-"):
            plateau_counts["N"] += 1
        if value.startswith("u-"):
            plateau_counts["U"] += 1

    release_by_target = {row["target"]: row for row in release}
    plateau_by_target = {row["target"]: row for row in plateau}
    anchors = {
        profile: float(item["center_pct"])
        for profile, item in a2_decision["candidate_bands"].items()
    }
    anchor_radius = {
        profile: float(item["plus_minus_pp"])
        for profile, item in a2_decision["candidate_bands"].items()
    }
    anchor_trim_max = max(float(row["trim_elapsed_ms"]) for row in a2_cells)
    b_by_profile: dict[str, list[dict[str, str]]] = {}
    for row in b_cells:
        if row["trim_at"] == "valley":
            b_by_profile.setdefault(row["profile"], []).append(row)
    b_ratio = {
        profile: statistics.median(float(row["trim_reclaim_pct_of_released_median"]) for row in rows)
        for profile, rows in b_by_profile.items()
    }
    s4_trim_median_by_profile = {
        profile: float(statistics.median(
            Decimal(row["trim_elapsed_ms"])
            for row in b_cycles
            if row["trim_at"] == "valley" and row["profile"] == profile
        ).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP))
        for profile in ("mixed", "medium-only")
    }
    batch_single = [row for row in batch_rows if row["series"] == "single"]
    batch_scale = [row for row in batch_rows if row["series"] == "scale"]
    batch_pct = statistics.median(float(row["reclaim_pct"]) for row in batch_single)
    batch_mib = statistics.median(float(row["reclaimed_mib"]) for row in batch_single)
    next_fault = {}
    for profile in ("mixed", "medium-only"):
        valley = next(row for row in b_cells if row["profile"] == profile and row["trim_at"] == "valley" and row["rep"] == "1")
        none = next(row for row in b_cells if row["profile"] == profile and row["trim_at"] == "none")
        next_fault[profile] = int(valley["cycle1_next_minflt"]) - int(none["cycle1_next_minflt"])

    trim_cycles = [row for row in gst_cycles if row["arm"] == "trim-at-loop-release"]
    trim_times = [float(row["trim_elapsed_ms"]) for row in trim_cycles]
    first_releases = [row for row in trim_cycles if row["cycle"] == "1"]
    gst_dist = [nearest_rank(trim_times, q) for q in (0.5, 0.95, 0.99)] + [max(trim_times)]
    gst_arms = {row["arm"]: row for row in read_tsv(raw / "gst_trim_cost_20260901/arm_summary.tsv")}
    gst_p99_margin = float(gst_comparison["none_p99_repeat_dispersion_ms"]) - float(gst_comparison["delta_p99_ms"])
    gst_p99_threshold_pct = float(gst_comparison["delta_p99_ms"]) * 100 / float(gst_comparison["none_p99_repeat_dispersion_ms"])
    gst_p50_delta = float(gst_arms["trim-at-loop-release"]["business_p50_ms_median"]) - float(gst_arms["none"]["business_p50_ms_median"])
    gst_p50_dispersion = float(gst_arms["none"]["business_p50_ms_range"])
    gst_minflt_per_cycle = round(
        (int(gst_arms["trim-at-loop-release"]["primary_minflt_sum_median"]) - int(gst_arms["none"]["primary_minflt_sum_median"]))
        / int(gst_comparison["primary_samples_per_repeat"])
    )
    p99_items = [
        (f"none r{row['rep']}", float(row["business_p99_ms"]), "none")
        for row in gst_reps if row["arm"] == "none"
    ] + [
        (f"trim r{row['rep']}", float(row["business_p99_ms"]), "trim")
        for row in gst_reps if row["arm"] == "trim-at-loop-release"
    ]
    p99_origin = min(value for _, value, _ in p99_items) - 1
    p99_display = [(label, value - p99_origin, css) for label, value, css in p99_items]

    # Positive-control assertions deliberately fail the build when a public
    # evidence fixture drifts; they are not estimates or duplicated analysis.
    assert peak_valley_median == 6212
    assert Decimal(str(peak_valley_median)) / Decimal(1024) == Decimal("6.06640625")
    assert round(peak_valley_median / 1024, 2) == 6.07
    assert attribution["F3"]["valley_band_entry_delay_min_s"] == 5.223693
    assert attribution["F3"]["valley_band_entry_delay_max_s"] == 8.910626
    assert attribution["F2"]["large_step_count"] == 32
    assert attribution["F2"]["near_equal_within_50pct_count"] == 0
    assert service_counter["majflt_first"] == service_counter["majflt_last"] == 167
    assert zram_total == -262144
    assert release_counts == {"a": 1, "b": 4, "c": 1, "N": 5}
    assert plateau_counts == {"a": 1, "b": 2, "c": 1, "N": 6, "U": 1}
    assert release_by_target["ServiceD"]["classification"] == "b-retention"
    assert plateau_by_target["ServiceD"]["classification"] == "n-subthreshold"
    assert int(release_by_target["enlightenment"]["retained_height_kb"]) == 1736
    assert int(release_by_target["enlightenment"]["max_drawdown_kb"]) == 120
    assert int(plateau_by_target["ServiceH[ServiceK]"]["max_rise_kb"]) == 2360
    assert int(plateau_by_target["ServiceH[ServiceK]"]["cyclic_end_minus_start_kb"]) == 868
    assert int(release_by_target["ServiceH"]["retained_height_kb"]) == 580
    assert int(plateau_by_target["ServiceA"]["cyclic_final_round_floor_delta_kb"]) == 788
    assert round(batch_pct, 4) == 48.9451 and round(batch_mib, 6) == 1.359375
    assert len(batch_scale) == 8
    assert round(min(float(row["reclaim_pct"]) for row in batch_scale), 4) == 48.5232
    assert round(max(float(row["reclaim_pct"]) for row in batch_scale), 4) == 49.3671
    assert a2_decision["verdict"] == "H-V"
    assert anchors == {"mixed": 52.794499, "medium-only": 50.669791}
    assert anchor_radius == {"mixed": 4.304705, "medium-only": 4.918088}
    assert all(item["n"] == 8 for item in a2_decision["candidate_bands"].values())
    assert round(anchor_trim_max, 6) == 15.885352
    assert heldout_decision["verdict"] == "PASS"
    assert heldout_decision["passed_cells"] == heldout_decision["total_cells"] == 4
    assert heldout_decision["exclude_from_calibration_samples"] is True
    assert [float(row["reclaim_pct_of_pretrim"]) for row in heldout_cells] == [49.492012, 51.806724, 54.26691, 49.656064]
    assert all(item["in_band"] is True for item in heldout_decision["cells"])
    assert heldout_health["zram_original_data_size_delta"] == heldout_health["zram_compressed_data_size_delta"] == heldout_health["zram_mem_used_total_delta"] == 0
    assert heldout_health["trim_majflt_max"] == heldout_health["refault_majflt_max"] == 0
    assert heldout_health["reclaimed_4k_aligned_count"] == heldout_health["reclaimed_4k_aligned_total"] == 4
    assert heldout_health["trim_elapsed_ms_max"] == 15.04687
    assert b_ratio == {"mixed": 81.661264, "medium-only": 84.446566}
    assert min(float(row["trim_reclaim_pct_of_released"]) for row in b_cycles if row["trim_at"] == "valley") == 80.175875
    assert max(float(row["trim_reclaim_pct_of_released"]) for row in b_cycles if row["trim_at"] == "valley") == 85.453954
    assert s4_trim_median_by_profile == {"mixed": 1.233269, "medium-only": 1.218361}
    assert next_fault == {"mixed": 1351, "medium-only": 1465}
    assert gst_comparison["delta_p99_ms"] == 6.228611
    assert gst_comparison["none_p99_repeat_dispersion_ms"] == 6.784167
    assert gst_comparison["business_cost_visible"] is False
    assert round(gst_p99_margin, 6) == 0.555556
    assert round(gst_p99_threshold_pct, 1) == 91.8
    assert round(gst_p50_delta, 3) == 1.870 and round(gst_p50_dispersion, 3) == 0.174
    assert gst_minflt_per_cycle == 359
    assert len(trim_times) == 153
    assert [round(value, 6) for value in gst_dist] == [0.671556, 0.818315, 0.842185, 0.856944]
    assert min(float(row["reclaim_pct_of_pre"]) for row in first_releases) == 51.014041
    assert max(float(row["reclaim_pct_of_pre"]) for row in first_releases) == 51.406250
    assert min(int(row["glibc_pd_reclaimed_kb"]) for row in first_releases) == 1308
    assert max(int(row["glibc_pd_reclaimed_kb"]) for row in first_releases) == 1316
    assert acceptance["schema"] == "glibc-memopt-demo.acceptance.v4"
    assert acceptance["tolerance_bands"]["s4_a_anchor_reclaim_pct"]["center_pct_by_profile"] == anchors
    assert acceptance["tolerance_bands"]["s4_a_anchor_reclaim_pct"]["plus_minus_pp_by_profile"] == anchor_radius
    assert acceptance["tolerance_bands"]["s4_a_anchor_reclaim_pct"]["classification"] == "calibration band"
    assert acceptance["tolerance_bands"]["s4_a_anchor_reclaim_pct"]["independent_gbs_validation"].startswith("passed 4/4 held-out cells")
    assert native["completion"] == {
        "t1_completed": 1,
        "t1_preregistered": 5,
        "t1_stop": "pipeline EOS at 60.100233983 s before T1_2",
        "t2_baseline_completed": 3,
        "t2_baseline_preregistered": 3,
        "t2_release_phase_completed": 0,
        "t2_release_phase_preregistered": 1,
        "t2_release_phase_stop": "attach-panel-gallery was no longer running at the first terminate command",
    }
    assert native["t1"]["reclaimed_kb"] == [12]
    assert native["t2"]["reclaimed_kb"] == [272, 4, 4]
    assert native["t2"]["pre_sample_intervals_s"] == [119.80687691, 119.856460299]
    assert native["t2"]["interval_requirement_met"] is False
    assert [row.get("m7_rest_bytes") for row in native["cells"] if row["group"] == "T2"] == [6118675, 6118694, 6118706]
    assert all(row["project_reclaimed_kb"] == row["memps_reclaimed_kb"] for row in native["cells"])
    assert native_health["enlightenment"]["idle_glibc_heap_pd_min_kb"] == native_health["enlightenment"]["idle_glibc_heap_pd_max_kb"] == 3472
    assert native_health["formal_window"]["stability_monitor_new_alerts"] == 0
    assert native_health["formal_window"]["dmesg_oom_lmk_new_matches"] == 0
    assert [native_health["formal_window"][key] for key in (
        "zram_original_data_size_delta", "zram_compressed_data_size_delta", "zram_mem_used_total_delta"
    )] == [0, 0, 0]
    assert native_b2["completion"] == {
        "t1_prime_completed": 5,
        "t1_prime_fixed_contract": 5,
        "e4_app_cycles_completed": 5,
        "e4_app_cycles_fixed_contract": 5,
        "e4_prime_completed": 1,
        "e4_prime_fixed_contract": 1,
    }
    assert native_b2["t1_prime"]["reclaimed_kb"] == [8, 16, 16, 20, 16]
    assert native_b2["t1_prime"]["injection_ms_median"] == 1041.132032
    assert native_b2["t1_prime"]["interval_s"] == [
        120.137978836, 120.136903576, 120.142672892, 120.122271759,
    ]
    assert native_b2["t1_prime"]["memps_exact_match_count"] == 5
    assert native_b2["t1_prime"]["majflt_delta"] == [0, 0, 0, 0, 0]
    assert [int(row["buffers_post"]) > int(row["buffers_pre"]) for row in native_b2_cells[:5]] == [True] * 5
    assert native_b2["e4_prime"]["m7"] == {
        "arena_count": 8, "fast_bytes": 1864, "rest_bytes": 6019572, "unsorted_bytes": 11002,
    }
    assert native_b2["e4_prime"]["reclaimed_kb"] == 36
    assert native_b2["e4_prime"]["project_pre_kb"] == 3324
    assert native_b2["e4_prime"]["project_post_kb"] == 3288
    assert native_b2["e4_prime"]["memps_exact_match"] is True
    assert native_b2["e4_prime"]["injection_ms"] == 1707.005696
    assert native_b2["e4_prime"]["estimator_lower_bytes"] == 2252800
    assert native_b2["e4_prime"]["estimator_upper_bytes"] == 8167424
    assert native_b2["health"] == {
        "controller_exit_code": 0,
        "dmesg_before_after_sha256": "931473d463c408a4381a3974bb3897c489138048759ce6ac6f5538c1e33666a1",
        "dmesg_exactly_equal": True,
        "governor_final_schedutil_cores": 4,
        "stability_monitor_new_livedumps": 0,
        "zram_original_compressed_used_delta": [0, 0, 0],
    }
    paired_estimates = [row for row in estimator_validation if row["validation_status"] == "paired"]
    assert len(paired_estimates) == 15
    assert all(row["measured_within_bounds"] == "false" for row in paired_estimates)

    evidence_service = "../data/raw/cyclic_fall_attribution_20260901/serviceA_fall_recheck.tsv"
    evidence_s4_a = "../data/raw/a_anchor_replication_20260904/a_cells.tsv"
    evidence_s4_a_decision = "../data/raw/a_anchor_replication_20260904/decision.json"
    evidence_gbs_heldout = "../data/raw/gbs_heldout_validation_20260904/heldout_cells.tsv"
    evidence_gbs_heldout_decision = "../data/raw/gbs_heldout_validation_20260904/decision.json"
    evidence_s4_b = "../data/raw/s4_retention_20260901/b_cycles.tsv"
    evidence_gst = "../data/raw/gst_trim_cost_20260901/cycles.tsv"
    evidence_native_b2 = "../data/raw/tizen_native_evidence_b2_20260904/cells_derived.tsv"

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tizen glibc Door control. trim Demo Report </title>
<style>
:root{{--ink:#17212b;--muted:#576574;--paper:#f6f3ed;--card:#fff;--navy:#17324d;--teal:#087f78;--orange:#dc6b2f;--line:#d8d3ca;--soft:#e8f3f1;--warn:#fff1d6;--danger:#8a2f2f}}
*{{box-sizing:border-box}} html{{scroll-behavior:smooth}} body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.62 system-ui,-apple-system,"Segoe UI","Noto Sans CJK SC","Microsoft YaHei",sans-serif}}
a{{color:#075c75;text-underline-offset:3px}} a:hover{{color:#8b3d1c}} header{{background:var(--navy);color:white;padding:72px max(24px,calc((100vw - 1120px)/2)) 54px;border-bottom:8px solid var(--teal)}}
header p{{max-width:780px;font-size:1.16rem;color:#dce8f1}} header .eyebrow{{font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:#8edbd2}} h1{{font-size:clamp(2.35rem,6vw,4.8rem);line-height:.98;margin:.3rem 0 1.2rem;max-width:920px}} h2{{font-size:clamp(1.8rem,3vw,2.6rem);line-height:1.12;color:var(--navy);margin:0 0 1rem}} h3{{color:var(--navy);margin-top:1.8rem}}
nav{{position:sticky;top:0;z-index:5;background:#fffdf9ee;backdrop-filter:blur(8px);border-bottom:1px solid var(--line);padding:10px max(18px,calc((100vw - 1120px)/2));overflow:auto;white-space:nowrap}} nav a{{margin-right:20px;font-size:.88rem;text-decoration:none;font-weight:700}}
main{{max-width:1120px;margin:auto;padding:42px 24px 80px}} section{{padding:42px 0;border-bottom:1px solid var(--line)}} .lead{{font-size:1.18rem;max-width:850px}} .grid{{display:grid;grid-template-columns:repeat(12,1fr);gap:18px}} .card{{grid-column:span 4;background:var(--card);padding:22px;border:1px solid var(--line);border-top:5px solid var(--teal);box-shadow:0 6px 18px #17212b0d}} .card.wide{{grid-column:span 6}} .card strong.metric{{display:block;font-size:2rem;line-height:1.1;color:var(--navy);font-variant-numeric:tabular-nums;margin:.35rem 0}} .card small{{color:var(--muted)}} .contract{{border-top-color:var(--orange)}} .number{{font-variant-numeric:tabular-nums;font-weight:750}} .pill{{display:inline-block;padding:3px 9px;border-radius:99px;background:var(--soft);color:#075a56;font-size:.78rem;font-weight:800}} .pill.warn{{background:var(--warn);color:#7a4b00}} .pill.fail{{background:#f6dede;color:var(--danger)}}
figure{{margin:24px 0;background:white;border:1px solid var(--line);padding:18px}} figcaption{{color:var(--muted);font-size:.9rem;margin-top:10px}} .chart{{width:100%;height:auto;display:block}} .chart text{{font:12px system-ui,sans-serif;fill:var(--muted)}} .chart .grid{{stroke:#e7e2d9;stroke-width:1}} .chart .axis{{stroke:#82909c;stroke-width:1.2}} .chart .series{{fill:none;stroke:var(--navy);stroke-width:2.1}} .chart .peak{{fill:var(--orange)}} .chart .valley{{fill:var(--teal)}} .chart .round{{font-weight:800;fill:var(--navy)}} .chart .bar{{fill:var(--teal)}} .chart .bar.none{{fill:#9aa7b1}} .chart .bar.trim{{fill:var(--orange)}} .chart .value{{font-weight:800;fill:var(--navy)}} .chart .dot{{fill:var(--orange);opacity:.72}}
table{{width:100%;border-collapse:collapse;background:white;font-size:.92rem}} th,td{{text-align:left;vertical-align:top;padding:11px 12px;border-bottom:1px solid var(--line)}} th{{background:var(--navy);color:white}} tbody tr:nth-child(even){{background:#f7faf9}} .callout{{border-left:5px solid var(--orange);background:var(--warn);padding:16px 20px;margin:20px 0}} .flow{{font-weight:800;color:var(--navy);background:var(--soft);padding:18px;text-align:center;letter-spacing:.01em}}
code{{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.9em}} footer{{background:#101d29;color:#cbd6df;padding:30px max(24px,calc((100vw - 1120px)/2));font-size:.86rem}} footer code{{color:white}} .source-links{{font-size:.88rem;color:var(--muted)}}
@media(max-width:760px){{.card,.card.wide{{grid-column:1/-1}} main{{padding-inline:16px}} table{{display:block;overflow:auto}} header{{padding-top:48px}}}}
@media print{{nav{{display:none}} body{{background:white}} section{{break-inside:avoid}} .card,figure{{box-shadow:none}} a{{color:inherit}}}}
</style>
</head>
<body>
<header>
  <div class="eyebrow">Tizen · glibc 2.40 · ptmalloc</div>
  <h1> Only four doors are out of date. trim</h1>
  <p> Auto-return as a counter-sign. Use it first. M7 Confirm. allocator I want to stay here, and ask for the same position as the target. trim The probe actually measured the proceeds to a pre-established threshold and finally re-activated. faults, Operations p99 And the health door as the same price contract accepted.</p>
</header>
<nav aria-label="Chapter of the report"><a href="#summary"> Summary </a><a href="#system-effect"> Optimization effects </a><a href="#finding-one"> Finding 1 </a><a href="#finding-two"> Finding 2 </a><a href="#s4">S4 Effects </a><a href="#gst"> Real and simultaneous. </a><a href="#native"> Real Platform Process </a><a href="#decision-gate"> Decision-making portal </a><a href="#reproduce"> Rewind </a><a href="#boundaries"> Border </a></nav>
<main>
<section id="summary">
  <span class="pill"> Page summary </span><h2> Programme, delivery contracts and headline results </h2>
  <p class="lead"> The opportunity is not a “big process”, but rather “not an automatic decline”. + M7 Confirmed presence + Proceeds measured against the same target reach the established threshold + The release phase of the ”overpriced” is overrated. The evidence chain is excluded first. glibc Auto-return cyclical weight. trim It’s a test. retained-bin Table.</p>
  <div class="grid">
    <div class="card contract"><strong> Powerful recovery steps </strong><small>L1 Recalculation of public evidence;GBS As Default L2 Path (by way) held-out ) and then implement the identity door, Hash, matrix, pull back and restore; frozen items are optional.</small></div>
    <div class="card contract"><strong> Same plate against mirror </strong><small>S4 A v4 Calibration + GBS held-out 4/4;trim/none;gst Two arms.;Tizen Native B/B2.</small></div>
    <div class="card contract"><strong> Results show value </strong><small> Four separate houses and proceeds.;S4/gst Quantified costs,B/B2 The border of the presence of small returns is exposed..</small></div>
    <div class="card contract"><strong> Reverts the same condition as the data </strong><small>payload bytes of certainty;discretionary;validity gates All pass..</small></div>
  </div>
  <p class="source-links"> Contract Map:<a href="demo_package_20260902.md#delivery-contracts">Demo Package §0</a> · <a href="{guide}#l2-acceptance"> Revert the receipt and inspection guidelines </a></p>
  <div class="grid">
    <div class="card"><small> Release the calibration belt immediately.(frozen/GBS A strip sample.,n=8/profile)</small><strong class="metric">{anchors['mixed']:.2f}% / {anchors['medium-only']:.2f}%</strong><span>mixed ±{anchor_radius['mixed']:.6f} pp;medium-only ±{anchor_radius['medium-only']:.6f} pp;Other people who were not involved in the construction of the belt. GBS held-out 4/4 PASS</span><br><a href="{evidence_s4_a_decision}"> Calibration decision </a> · <a href="{evidence_gbs_heldout_decision}"> Independent determination </a></div>
    <div class="card"><small> Door control. trim reclaim / Released </small><strong class="metric">{min(float(r['trim_reclaim_pct_of_released']) for r in b_cycles if r['trim_at']=='valley'):.2f}%–{max(float(r['trim_reclaim_pct_of_released']) for r in b_cycles if r['trim_at']=='valley'):.2f}%</strong><span> Call Middle mixed {s4_trim_median_by_profile['mixed']:.6f} / medium-only {s4_trim_median_by_profile['medium-only']:.6f} ms;majflt 0</span><br><a href="{evidence_s4_b}"> evidence TSV</a> · <a href="{guide}#l1-s4">L1 Recost </a></div>
    <div class="card"><small>gst Operations p99 Fixed rules determination(REPORT_ONLY)</small><strong class="metric">+{gst_comparison['delta_p99_ms']:.3f} ms &lt; {gst_comparison['none_p99_repeat_dispersion_ms']:.3f} ms</strong><span class="pill"> Unchecked;margin {gst_p99_margin:.3f} ms(Threshold {gst_p99_threshold_pct:.1f}%)</span><br><a href="../data/raw/gst_trim_cost_20260901/comparison.json"> evidence JSON</a> · <a href="{guide}#l1-gst-trim-cost">L1 Recost </a></div>
  </div>
</section>

<section id="system-effect">
  <span class="pill"> Optimization effects </span><h2> What’s the actual decrease in the process memory after release??</h2>
  <p class="lead"> Test panel load process RSS It’s a clear drop, but the system background fluctuations cannot be ignored. This is a test panel synthesis./Decoding tool load level, not equal to product gain.</p>
  <p> The following table follows the contract. cycle=1, Three repeat calibres per arm: foreground, rear, drop, and then medium; the median foreground minus medium does not necessarily equal the median foreground.RSS It’s the process that’s in the memory. It’s not the same as the process. glibc Stack PD.</p>
  <p> Full-cycle caliber is G1 {alloc_full['G1']:.6f}% / G2 {alloc_full['G2']:.6f}% / G3 {g3_full[0]:.6f}%(About {alloc_full['G1']:.1f}% / {alloc_full['G2']:.1f}% / {g3_full[0]:.1f}%):G1/G2 Two cycles each. × Three repeats. 6 Points,G3 Remove 51 Cycle × Three repeats. 153 Points.G2 First cycle is 45.322245%,The full cycle is 45.177290%,I can’t be confused..{system_links}</p>
  <table><thead><tr><th> Target </th><th>RSS before → after(MiB)</th><th>RSS Decline MiB / %</th><th> Match MemAvailable Net effect(MiB)</th><th> Time-Spacing Middle(ms)</th><th> evidence / Recost </th></tr></thead><tbody>{''.join(system_table)}</tbody></table>
  <p>G1/G2/G3 Do Not Call trim The contrast arm. RSS It’s all down. 0;This. 0 Not the system. MemAvailable.Net system effects in order of same repetition, same cycle none Less, not parallel contrasts.mixed is −0.167969 MiB,Not known as net increase in systems. PD/other-anon/total PD, memps and faults See full TSV.{system_links}</p>
  <p> Checkable rules and gst p99 Use the same range/Dispersion principle: two-way equivalent only |median| &gt; I’m sorry, I’m sorry.,gst The original positive downside rule is the same. G4 RSS It’s all down. NOT-DETECTED,Not a net increase in total installed; the rule is not a statistically significant test.G3 The third round of the round of statistics duplicated 153 Point (range) 13.282648–21.043165%);Middle of first cycle 51 The top of the cycle. cycle=1,And the business costs are going to be the same. gst Analyzer primary_cycles="2-51",Excludes the first cycle; unlike the two windows, the first cycle returns cannot be considered a typical benefit for the continuing cycle.{system_links}</p>
  <p> Release Point Call As 0.843612–1.478167 ms by groups (approximately 1 January 2000) 1 ms);Back and forth sampling windows major fault is 0,End cycle next-cycle is NA,G4 ♪ Still faults Independent records.trim/none Use the same Hash product, the difference is run-time call without modification ELF,Binary size unchanged; not disk space optimization.{system_links}</p>
  <p> Current round gst Operations p99 Medium difference {system_gst['delta_p99_ms']:.6f} ms,none Repeat Disconnect {system_gst['none_p99_repeat_dispersion_ms']:.6f} ms;No visible deterioration detected by the fixed rules, direction only REPORT_ONLY,Not equal to zero..<a href="../data/raw/system_level_before_after_20260908/accepted_matrix/gst_comparison.json"> Current round p99 evidence </a> · <a href="{guide}#l1-system-before-after"> Recost </a>.Before gst The price wheel figures are still below, not the pool..</p>
  <p>G4 Permanent daemon stack PD Only drops 88/0/4 KiB,RSS Medium-range decrease 0.03%(The denominator is... RSS);1899.209517 ms ♪ Is contains ♪ gdb/ptrace The infusion cost, not the contract. 1 ms The hook cost. B/B2 Same goal enlightenment It’s... 272 KiB / 36 KiB Same: the main proceeds of these cells are mass release loads, not measured in a permanent daemon; no services are pushed.{system_links} · <a href="#native"> Historical evidence </a></p>
  <p class="source-links"><a href="system_level_before_after_20260908.md"> Full report and phased boundary </a> · <a href="../data/raw/system_level_before_after_20260908/accepted_matrix/composition.json">18+3 And the chain of evidence that’s been delayed. </a></p>
  <div class="callout"> Postponement of closing button PM Rule adopted, not equivalent to zero residuals: 4 non-empty GDB All directories are kept to be checked. python Not moving; no measured run.<a href="system_level_before_after_20260908.md"> Contents Disposals </a>.The whole plane./Product returns are still pending certification on the product board.</div>
</section>

<section id="finding-one">
  <span class="pill"> Finding 1 </span><h2>ServiceA:Auto-return is a counter-sign. </h2>
  <p> Eight rounds. glibc-heap PD The middle of the valley is <a class="number" href="{evidence_service}">{peak_valley_median:.0f} KiB({peak_valley_median / 1024:.2f} MiB)</a>,But the drop was met. total PD Down, down, down, down. zram Overall change <a class="number" href="../data/raw/cyclic_fall_mechanism_attribution_20260831/cyclic_rounds.tsv">{zram_total} B</a>, majflt <a class="number" href="../data/raw/cyclic_fall_mechanism_attribution_20260831/cyclic_quality.json">{service_counter['majflt_first']}→{service_counter['majflt_last']}</a>,and <a class="number" href="../data/raw/cyclic_fall_attribution_20260901/summary.json">{attribution['F2']['large_step_count']} The near-equivalent migration of a large step is {attribution['F2']['near_equal_within_50pct_count']}</a>.So the cycle weight has already left. Private_Dirty,It’s not a repetition. trim Proceeds.</p>
  <figure>{servicea_chart(service_rows, rounds)}<figcaption> Figure 1 · ServiceA 1 s Time series and eight-wheeled valleys..<a href="../data/raw/product_cyclic_target_probe_20260814/raw/timeseries.tsv"> Original time series </a> · <a href="{evidence_service}"> Round-by-Turn </a> · <a href="{guide}#l1-servicea"> Recalculate Command </a></figcaption></figure>
  <div class="flow">PD Down. → zram Unproductive growth → majflt Constant Zero → other-anon No mirror migration → Autoreturn counter signals </div>
  <div class="callout"> Old ”Downwards” {attribution['F3']['published_fall_edge_median_s']:.6f} s”It’s a little bit of a false ending to the bottom window. Press. 1 s Sampling above the top line, release behind the peak. {attribution['F3']['valley_band_entry_delay_min_s']:.6f}–{attribution['F3']['valley_band_entry_delay_max_s']:.6f} s Internally largely completed.<a href="../data/raw/cyclic_fall_attribution_20260901/summary.json"> evidence JSON</a> · <a href="{guide}#l1-servicea">L1 Recost </a></div>
</section>

<section id="finding-two">
  <span class="pill"> Finding 2 </span><h2> The expression is the effect. </h2>
  <h3>release-ratio Table(10 Target, double label by weight)</h3>
  <div class="grid">{''.join(f'<div class="card"><small>release-ratio Tab {key}</small><strong class="metric">{value}</strong><span> Target/Size </span></div>' for key, value in release_counts.items())}</div>
  <h3>plateau/cyclic Table(10 Target, double label by weight)</h3>
  <div class="grid">{''.join(f'<div class="card"><small>plateau/cyclic Tab {key}</small><strong class="metric">{value}</strong><span> Target/Size </span></div>' for key, value in plateau_counts.items())}</div>
  <p class="source-links"> Two sets of numbers from each of them. <a href="../data/raw/cyclic_fall_attribution_20260901/release_ratio_phenotypes.tsv">release-ratio TSV</a> and <a href="../data/raw/cyclic_fall_attribution_20260901/plateau_cyclic_crosscheck.tsv">plateau/cyclic TSV</a>,Do not merge the table.ServiceD In front of the watch b-retention, The rear watch is N-subthreshold;This is the sample window./Crises-induced cross-table conflicts, by <a href="cyclic_fall_mechanism_attribution_v2_20260901.md"> Attribution v2</a> Disclosure as it is. Full recosting is available. <a href="{guide}#l1-phenotypes">L1 Tables Re-instatement </a>.</p>
  <table><thead><tr><th> Candidates </th><th> Registered floor / Upper boundary </th><th> Door control meaning </th><th> evidence </th></tr></thead><tbody>
    <tr><td>enlightenment</td><td class="number">+{int(release_by_target['enlightenment']['retained_height_kb'])} KiB</td><td>a Periodic mass exclusion;b floor Retain, with automatic return capability warning </td><td><a href="../data/raw/cyclic_fall_attribution_20260901/release_ratio_phenotypes.tsv">TSV</a> · <a href="{guide}#l1-phenotypes"> Recost </a></td></tr>
    <tr><td>ServiceH[ServiceK]</td><td class="number">{int(plateau_by_target['ServiceH[ServiceK]']['max_rise_kb'])} KiB({int(plateau_by_target['ServiceH[ServiceK]']['max_rise_kb'])/1024:.2f} MiB)Upper boundary;+{int(plateau_by_target['ServiceH[ServiceK]']['cyclic_end_minus_start_kb'])}/+{int(release_by_target['ServiceH']['retained_height_kb'])} KiB floor</td><td>PID/Probe boundary retention; product side required M7</td><td><a href="../data/raw/cyclic_fall_attribution_20260901/plateau_cyclic_crosscheck.tsv">TSV</a> · <a href="{guide}#l1-phenotypes"> Recost </a></td></tr>
    <tr><td>ServiceA</td><td class="number">+{int(plateau_by_target['ServiceA']['cyclic_final_round_floor_delta_kb'])} KiB The bottom of the valley. </td><td> Periodic weight excluded; residues live/bin Unsold </td><td><a href="../data/raw/cyclic_fall_attribution_20260901/plateau_cyclic_crosscheck.tsv">TSV</a> · <a href="{guide}#l1-phenotypes"> Recost </a></td></tr>
    <tr><td> Batch Release Phase Class </td><td class="number">{batch_pct:.1f}% / {batch_mib:.2f} MiB × {len(batch_scale)} Process </td><td> From &lt;TEST_IMAGE_B&gt;/glibc-2.40-2.8 Compatibility contrast, non-freezing matrix </td><td><a href="../data/raw/demo_reproduction_20260901/batch_release_phase.tsv">TSV</a> · <a href="{guide}#l1-batch-release"> Recost </a></td></tr>
  </tbody></table>
</section>

<section id="s4">
  <span class="pill"> Effects </span><h2>S4:M7 Positive,valley trim Recovery Presence Page </h2>
  <div class="flow"> Counter-sign excluded. → M7 rest/unsorted Presence confirmation → measured trim Proofs reach pre-fixed threshold → faults / Time / Health Gate </div>
  <div class="grid">
    <div class="card wide"><h3> Release the calibration belt immediately.(n=8/profile)</h3>{bar_chart([('mixed', anchors['mixed'], 'trim'), ('medium-only', anchors['medium-only'], 'trim')], title='S4 A Group frozen/GBS H-V Calibration centre', unit='reclaim / pre-trim heap (%)', ceiling=60)}<p>mixed {anchors['mixed']:.6f}% ±{anchor_radius['mixed']:.6f} pp;medium-only {anchors['medium-only']:.6f}% ±{anchor_radius['medium-only']:.6f} pp.GBS The observation of the building of the belt, so it’s not evidence of its independent passage..<a href="{evidence_s4_a}">12 Evidence of the same thing. </a> · <a href="{evidence_s4_a_decision}">H-V award </a> · <a href="{guide}#l1-a-anchor-replication"> Recost </a></p></div>
    <div class="card wide"><h3>B Group 3 repeats the median </h3>{bar_chart([('mixed trim', b_ratio['mixed'], 'trim'), ('mixed none', 0.0, 'none'), ('medium trim', b_ratio['medium-only'], 'trim'), ('medium none', 0.0, 'none')], title='S4 B Group trim/none Recycled Released payload', unit='reclaim / released (%)', ceiling=100)}<p><a href="../data/raw/s4_retention_20260901/b_cells.tsv"> The evidence of the hierarchy. </a> · <a href="{guide}#l2-acceptance"> Middle acceptance rule </a></p></div>
  </div>
  <h3>GBS-only held-out:No refilling tape sample.,4/4 Drop the belt. </h3>
  <table><thead><tr><th>profile / rep</th><th> Measure recovery / pre-trim</th><th>v4 Closed </th><th> Decision </th></tr></thead><tbody>
    {''.join(f'<tr><td>{row["profile"]} / rep{row["rep"]}</td><td class="number">{float(row["reclaim_pct_of_pretrim"]):.6f}%</td><td>{float(heldout_decision["cells"][index]["lower_pct"]):.6f}%–{float(heldout_decision["cells"][index]["upper_pct"]):.6f}%</td><td>PASS</td></tr>' for index, row in enumerate(heldout_cells))}
  </tbody></table>
  <p class="source-links"> Prior contracts are historically light tag <code>gbs-heldout-contract-20260904</code> Fixed; all four are in the vicinity of the belt, with health doors and site passovers.GBS As Default L2 path(alloc_bench The long run. held-out Could not close temporary folder: %s.<strong>held-out Four to cover only alloc_bench.</strong> GBS gst_loop_decode and reclaim_probe It’s... ELF The identity chain is consistent, and the behavior on the board is from before. 9 Month 3 Day rebaseline retry2;The old wheel. gst The hard copy is now available, not in the held-out.<a href="gbs_heldout_validation_20260904.md"> Scope and completeness report </a> · <a href="../data/raw/gbs_rebaseline_20260903/gst_retry2/README.md">retry2 Existing evidence and reconstruction </a> · <a href="{evidence_gbs_heldout}"> Four. TSV</a> · <a href="{evidence_gbs_heldout_decision}"> Decision JSON</a></p>
  <table><thead><tr><th>profile</th><th> reclaim / Released (triple-over))</th><th>trim Time-Spacing Middle </th><th> Additional in next cycle minflt</th><th>majflt</th></tr></thead><tbody>
    <tr><td>mixed</td><td class="number">{b_ratio['mixed']:.2f}%</td><td class="number">{s4_trim_median_by_profile['mixed']:.6f} ms</td><td class="number">+{next_fault['mixed']}</td><td class="number">0</td></tr>
    <tr><td>medium-only</td><td class="number">{b_ratio['medium-only']:.2f}%</td><td class="number">{s4_trim_median_by_profile['medium-only']:.6f} ms</td><td class="number">+{next_fault['medium-only']}</td><td class="number">0</td></tr>
  </tbody></table>
  <p class="source-links"><a href="../data/raw/s4_retention_20260901/b_cells.tsv"> Evidence of cost. TSV</a> · <a href="../data/raw/s4_retention_20260901/health.json"> Health evidence JSON</a> · <a href="{guide}#l1-s4">L1 Recost </a>.zram Three. Δ={s4_health['zram_original_data_size_delta']}/{s4_health['zram_compressed_data_size_delta']}/{s4_health['zram_mem_used_total_delta']},OOM/LMK={len(s4_health['oom_lmk_matches'])}.</p>
  <p class="source-links"> Time-lapse separate explanation:B Group Release Point trim Single &lt;{acceptance['tolerance_bands']['release_point_trim_single_call_ms']['max_exclusive_ms']:g} ms;A2 Maximum anchor measured {anchor_trim_max:.6f} ms,Here. &lt;{acceptance['tolerance_bands']['s4_a_anchor_trim_single_call_ms']['max_exclusive_ms']:g} ms And not for hooks..<a href="{evidence_s4_a}">A2 evidence </a> · <a href="../tools/reproduce/acceptance_bands.json"> Machine Rules </a></p>
</section>

<section id="gst">
  <span class="pill"> Real and simultaneous. </span><h2>gst:Direction reporting only; business as per fixed lines in this instalment p99 Rules not checked out </h2>
  <p>trim Arm. repeat-median p99 Relative none Increase <a class="number" href="../data/raw/gst_trim_cost_20260901/comparison.json">{gst_comparison['delta_p99_ms']:.6f} ms</a>,Less than none Repeat the separated band. <a class="number" href="../data/raw/gst_trim_cost_20260901/comparison.json">{gst_comparison['none_p99_repeat_dispersion_ms']:.6f} ms</a>,margin is <strong>{gst_p99_margin:.3f} ms</strong>,Those that meet the threshold <strong>{gst_p99_threshold_pct:.1f}%</strong>.The same rule is used for p50 Time is visible.:<strong>+{gst_p50_delta:.3f} ms</strong> Yeah. <strong>{gst_p50_dispersion:.3f} ms</strong>.trim Add a new arm. <strong>+{gst_minflt_per_cycle} minflt/Loop </strong>.p99 Direction: <code>REPORT_ONLY</code>,Verify Only nearest-rank With the discrete zone count, cannot write ”0 cost””.</p>
  <div class="callout"> If you’re on the board, p99 Declared ” Visible”, retains original three repetitions and recalculation of rules, tagging <code>REPORT_ONLY: visible</code>,Quantified delta, none Separated & margin,and reported as an batch difference; do not change it to workflow Hard failure, and do not modify freezing parameters accordingly.</div>
  <figure>{bar_chart(p99_display, title='gst Double-arm business. p99(Less common baseline for showing variances)', unit=f'p99 − {p99_origin:.6f} ms')}<figcaption> Figure 4 · column height minus common display baseline without change in arm differential; original ms <a href="../data/raw/gst_trim_cost_20260901/repetitions.tsv">repetitions.tsv</a>,I’ll see you at the trial. <a href="../data/raw/gst_trim_cost_20260901/comparison.json">comparison.json</a>,I’ll see you around. <a href="{guide}#l1-gst-trim-cost">L1 gst</a>.</figcaption></figure>
  <figure>{dot_chart(trim_times)}<figcaption> Figure 5 · All {len(trim_times)} Number of times release-point trim.p50/p95/p99/max = <span class="number">{gst_dist[0]:.6f}/{gst_dist[1]:.6f}/{gst_dist[2]:.6f}/{gst_dist[3]:.6f} ms</span>.<a href="{evidence_gst}"> evidence TSV</a> · <a href="{guide}#l1-gst-trim-cost"> Recost </a></figcaption></figure>
  <table><thead><tr><th>trim repeat </th><th> First time release Recovery rate </th><th> First Recovery </th></tr></thead><tbody>{''.join(f'<tr><td>rep{row["rep"]}</td><td class="number">{float(row["reclaim_pct_of_pre"]):.6f}%</td><td class="number">{int(row["glibc_pd_reclaimed_kb"])/1024:.6f} MiB</td></tr>' for row in first_releases)}</tbody></table>
  <p class="source-links"><a href="{evidence_gst}"> First recovery of evidence TSV</a> · <a href="{guide}#l1-gst-trim-cost"> Public replay & With Expected Output </a></p>
</section>

<section id="native">
  <span class="pill"> Evidence of the real platform process </span><h2>Tizen Cross-witnesses with self-standing processes and tools </h2>
  <p> Original Threes enlightenment In observation,glibc <code>malloc_info</code> Show every cell 8 individual arena, About 5.84 MiB rest;Three more times. <code>malloc_trim(0)</code> The main stack readings dropped separately <strong>272 / 4 / 4 KiB</strong>,Tizen Take your own <code>memps</code> It’s the same. <code>[heap]</code> Give exactly the same back and forth values by rank.</p>
  <table><thead><tr><th> Grill </th><th>M7 rest (B)</th><th> Item heap PD (KiB)</th><th>memps [heap] (KiB)</th><th> reclaim </th><th> Ham ptrace ..time delay for injection </th></tr></thead><tbody>
    {''.join(f'<tr><td>{row["cell"]}</td><td class="number">{row["m7_rest_bytes"]}</td><td>{row["project_pre_kb"]} → {row["project_post_kb"]}</td><td>{row["memps_pre_heap_kb"]} → {row["memps_post_heap_kb"]}</td><td class="number">{row["project_reclaimed_kb"]} KiB</td><td>{row["injection_ms"]:.6f} ms</td></tr>' for row in native["cells"] if row["group"] == "T2")}
  </tbody></table>
  <h3>B2 Backup: Official GST 5/5 And the truth. UI Activity </h3>
  <p> Use of fixed contracts 5 Order Tizen <code>gst-launch-1.0</code> Process; all five are continuously decoded and naturally exit,buffer From the appointment 902/903 Increase to 997;Item heap and <code>memps</code> And I saw it. <strong>8 / 16 / 16 / 20 / 16 KiB</strong> Recycle. Four injections start at intervals <strong>120.122271759–120.142672892 s</strong>,All Satisfied ≥120.000 s.</p>
  <table><thead><tr><th> Grill </th><th> Item/memps heap PD (KiB)</th><th> reclaim </th><th>buffer</th><th> Ham ptrace ..time delay for injection </th></tr></thead><tbody>
    {''.join(f'<tr><td>{row["cell"]}</td><td>{row["project_pre_kb"]} → {row["project_post_kb"]}</td><td class="number">{row["reclaimed_kb"]} KiB</td><td>{row["buffers_pre"]} → {row["buffers_post"]}</td><td>{float(row["injection_ms"]):.6f} ms</td></tr>' for row in native_b2_cells if row["group"] == "T1")}
  </tbody></table>
  <p> Freezing of original application complete 5/5 Start-up—30 Seconds and process survival - normal termination”. E4′ It’s... M7 is 8 arena, rest <strong>6019572 B</strong>,Item heap and <code>memps</code> Both. <strong>3324 → 3288 KiB</strong>,Recycle <strong>36 KiB</strong>;PID/starttime Unchanged.<code>&lt;size&gt;</code> The estimater gave it to me. <strong>2200–7976 KiB</strong>,Even Benguell can’t cover the measurements, with the authentication collection. <strong>15/15</strong> Failed, so cannot be a quantitative enabler.</p>
  <div class="callout"><strong> History and borders coexist.:</strong> Old T1 1/5, UI 0/1 and E1–E3 It’s... 119.806876910/119.856460299 s Not to be rewrited.;B2 Number of fixed contracts re-established and E4 Overwrite and verify the new timer. All gdb Time Organisation ptrace,Not hook costs; recovery does not push product returns.</div>
  <p class="source-links"><a href="tizen_native_evidence_20260904.md">B2 Full report </a> · <a href="{evidence_native_b2}">B2 The evidence of the hierarchy. </a> · <a href="../data/raw/tizen_native_evidence_b2_20260904/summary.json">B2 Completion and Health </a> · <a href="trimmable_estimator_20260905.md"> Estimator award </a> · <a href="{guide}#l1-tizen-native-b2">L1 Recost </a> · <a href="{guide}#l2-tizen-native-evidence-b2">L2 B2 Rewind </a></p>
</section>

<section id="decision-gate">
  <span class="pill"> Decision-making portal </span><h2> The product must be activated through four hard doors in a row. </h2>
  <div class="flow"> Counter-sign excluded. → M7 Presence confirmation → Same goal/Same-specified gain ≥ Prior fixed threshold → Cost budget </div>
  <div class="grid">
    <div class="card"><strong>① Counter-sign </strong><small>PD Automatically dropped weights do not repeat trim.</small></div>
    <div class="card"><strong>② M7 resident </strong><small> Qualitative confirmation only allocator Free presence;smaps floor Not enough to cross the door..</small></div>
    <div class="card"><strong>③ Measured proceeds </strong><small> Same target, same position probe./A-B The threshold for registration before results must be met; estimates do not replace measurements.</small></div>
    <div class="card"><strong>④ Cost budget </strong><small> Call, refault, Business time extension/Any undetermined or over-budget suspension that can be consumed and locked in is closed.</small></div>
  </div>
  <p> This new test door is directly bound by the counter-censorship.:enlightenment History E1 reclaim <strong>272 KiB</strong>,Real UI After the event E4′reclaim <strong>36 KiB</strong>,Tizen Official GST Five of them. <strong>8–20 KiB</strong>;M7/The histograms don’t predict these amounts..</p>
  <p class="source-links"><a href="product_landing_recommendation_20260901.md"> Four finals and old-calibre chasers. </a> · <a href="tizen_native_evidence_20260904.md">B/B2 evidence </a> · <a href="trimmable_estimator_20260905.md"> Estimator award </a></p>
</section>

<section id="reproduce">
  <span class="pill"> Rewind the entrance. </span><h2> Three ways. Same source. </h2>
  <div class="grid">
    <div class="card"><strong>① Offline Read </strong><small> Ben. HTML It’s a single-document-based product; all charts are generated by public evidence.</small></div>
    <div class="card"><strong>② Host verify · Minute </strong><small><code>bash tools/reproduce/reproduce.sh</code> Execute All L1 and cmp.</small></div>
    <div class="card"><strong>③ Board · Hour </strong><small><code>reproduce.sh board --ip &lt;addr&gt;</code> Use Default GBS L2 Path (by way) held-out 4/4 Organisation S4/gst harness;Freezing for <code>--artifact-source frozen</code>.</small></div>
  </div>
  <p><a href="../tools/reproduce/README.md">Workflow Let’s do it. </a> · <a href="{guide}#workflow-fast-path"> Fast Passage </a> · <a href="{guide}#l2-run"> Manual L2</a>.Paragraph of certainty, validity gates And the difference in the seat belt. <a href="../tools/reproduce/acceptance_bands.json">acceptance_bands.json</a>.“The same data” means payload Uncertainty bytes by values, tolerance and validity gates Pass..</p>
</section>

<section id="boundaries">
  <span class="pill warn"> Border </span><h2> This evidence is not promising anything. </h2>
  <ul>
    <li> System back-to-back control only means test plate load;mixed Matches MemAvailable The net effect is negative. No push-up is allowed..G4 Stack PD decrease 88/0/4 KiB,The time count of the injection gdb/ptrace;Four non-empty. GDB Contents Press PM Rules to be retained for examination.<a href="#system-effect"> Absolute values and limits of the same calibre </a></li>
    <li> Synthetic agents still have no candidate for the product. M7 live/bin Disaggregation, product business time lag, and direct complete distribution of the real and distributed lines-arena Lock pause.</li>
    <li>gst trim Yes. PLAYING→NULL release ; it’s got the next loop wall clock, but it’s not. trim Put it in the hot zone..</li>
    <li><strong>“p99 Unchecked is not equal to ”0 Cost””</strong>:The conclusions are strictly repeated., {gst_comparison['primary_samples_per_repeat']} Main samples bound to fixed discrete doors.<a href="../data/raw/gst_trim_cost_20260901/comparison.json"> Evidence of determination </a></li>
    <li><strong> Same seed No, no, no, no. arena Assign </strong>:It’s just a double test. <a href="../data/raw/demo_rehearsal_20260902/s4_medium_only_rep2_reclaim.tsv">68.169197%</a>(About 1 MiB step of the page; recycling bytes not part of certainty,S4 B Separate anchor release value {b_ratio['mixed']:.6f}% / {b_ratio['medium-only']:.6f}% And repeat the median by three steps per tranche. ±{acceptance['tolerance_bands']['s4_b_reclaim_pct_repeat_median']['plus_minus_pp']:g} pp Acceptance and inspection.n=3 The middle ground tolerates at most one entanglement..<a href="../tools/reproduce/acceptance_bands.json"> Machine Rules </a></li>
    <li><strong>known-alert waiver Not proof of innocence. </strong>:S4 A Most {acceptance['stability_monitor']['expected_alerts'][0]['max_count_total']} A match. <code>alloc_bench cpu.relative</code> It’s... livedump;The trigger reason and the window can be repeated without proof of cause. <code>EXPECTED</code>,Unobserved Only <code>REGISTERED/NOT-EVALUATED</code>;Other attributables still fail..<a href="../tools/reproduce/health_gate_template.md"> Health Gate Template </a></li>
    <li>Tizen Native B2 Official completed GST 5/5 and UI After the event E4′ Observe, but old E1–E3 The distance is still about short. 0.2 s;The new grid only proves the current volume, and no extrapolation of the product’s earnings..M7/Histogram presence cannot be directly converted to recoverable.</li>
    <li><strong> The benefits of the decorative presence of the dæmon are small. </strong>:enlightenment About 5.84 MiB rest The history three grids are only recycled. 272/4/4 KiB,Real UI After the event E4′Recycle Only 36 KiB;Just these cells, not other démarches..</li>
    <li><strong> Estimator not used as a enabler </strong>:<code>&lt;size&gt;</code> The entire page is being strictly paired. 15/15 No measurements covered; it can only be diagnosed and cannot replace the same target trim Probe or set product threshold.<a href="trimmable_estimator_20260905.md"> Estimator report </a></li>
  </ul>
  <p> The side operation must still be excluded by counter-sign., M7 Four hard doors for presence recognition, realistic measurement of gains to meet pre-fixed thresholds and cost budgets:<a href="product_landing_recommendation_20260901.md"> Recommendations for the Droppoint </a>.</p>
</section>
</main>
<footer> Build Source commit:<code>{esc(source_commit)}</code> · This document is a product that can be produced by <code>python3 tools/report/build_demo_report.py</code> Rebuild. All charts are in the warehouse. TSV/JSON Generate, None CDN, No external pictures.</footer>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--source-commit")
    parser.add_argument("--record-source-commit", action="store_true", help="record git HEAD before rebuilding the checked-in derivative")
    parser.add_argument("--marker-output", type=Path, help="override the source marker path (mainly for tests)")
    args = parser.parse_args()
    repo = args.repo_root.resolve()
    output = args.output or repo / "docs/demo_report.html"
    marker = args.marker_output or repo / "tools/report/source_commit.txt"
    if args.record_source_commit:
        if args.source_commit:
            parser.error("--record-source-commit and --source-commit are mutually exclusive")
        source_commit = subprocess.run(
            ["git", "-C", str(repo), "rev-parse", "HEAD"],
            text=True,
            capture_output=True,
            check=True,
        ).stdout.strip()
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.write_text(source_commit + "\n", encoding="utf-8")
    else:
        source_commit = args.source_commit or (marker.read_text(encoding="utf-8").strip() if marker.is_file() else "WORKTREE")
    document = build(repo, source_commit)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(document, encoding="utf-8", newline="\n")
    print(f"built {output} ({len(document.encode('utf-8'))} bytes) source={source_commit}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
