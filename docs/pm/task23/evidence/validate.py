"""Check published grouping totals, ceilings, alignment controls and capture conditions."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE / f"{name}.json").read_text())


def main():
    domain = read("domains")
    coverage = read("coverage")
    trial = read("capture")
    expected = {"idle", "playback"} | set(coverage)
    assert set(domain) == expected
    assert trial["max_shell_request_bytes"] <= 448
    assert trial["targeted_disconnect"] and trial["verified_uid"] == 5001
    assert trial["session_seconds"] <= 4 * 3600
    assert all(v["changed"] for v in trial["boots"].values())
    assert trial["config_hashes_equal"] and trial["healthy"]
    for s, data in domain.items():
        images = data["images"]
        assert data["totals"] == [
            sum(v["bounds"][i] for v in images.values()) for i in range(4)
        ]
        root = data["root_groups"]
        assert len({g["group"] for g in root}) == len(root)
        for g in root:
            assert g["mappers"] <= g["processes"] == sum(g["categories"].values())
        assert sum(g["ceiling"] for g in root) <= data["totals"][2]
        for v in images.values():
            d1, d2, mask, d3 = v["bounds"]
            assert 0 <= d1 <= mask <= d2 <= d3 <= v["relro_dirty"]
            assert d3 <= 4 * v["self_pages"] * max(0, v["mappers"] - 1)
        if s in coverage:
            c = coverage[s]
            assert data["stable"] == c["stable"] <= c["attempted"]
            assert c["matched_library_paths"] <= c["observed_library_paths"]
    if "long-idle" in coverage:
        assert trial["durations"]["idle_after_services_s"] >= 3600
    if "multi-app" in coverage:
        assert trial["concurrent_apps"] == trial["verified_app_pids_across_sweep"] == 4
        assert trial["four_normal_closes"]
        assert not trial["app_condition_issue"]
    if "post-playback" in coverage:
        assert trial["durations"]["capture_after_player_close_s"] >= 120
        assert trial["decoder"] == "MFC" and trial["matched_media_pid"]
        assert abs(trial["durations"]["video_streamon_to_eos_s"] - 630.3) <= 2
        assert trial["clip_removed"] and trial["video_digest_matched"]
    layout = read("alignment")
    for state, rows in layout["states"].items():
        assert {r["alias"] for r in rows} == set(layout["images"])
        for r in rows:
            assert 0 <= r["upper_kib"] <= max(0, r["change_pages"]) * 4 * r["n"]
            assert r["upper_kib"] <= domain[state]["images"].get(r["alias"], {}).get(
                "relro_dirty", 0
            )
    ctrl = layout["control"]
    assert (
        ctrl["c0"]["aligned"]
        == ctrl["separate load segments"]["old"]
        == ctrl["4K separate load segments"]["old"]
    )
    series = read("series")
    assert len(series["patches"]) == 9 and series["stock_tunable_definitions"]


if __name__ == "__main__":
    main()
