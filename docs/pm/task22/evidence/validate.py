"""Consistency checks for the public Task 22 evidence."""

import json
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent


def data(name):
    return json.loads((root / f"{name}.json").read_text())


def check():
    crypto = data("crypto")
    for r in crypto["importers"]:
        assert r["count"] == sum(r["categories"].values())
    owners = data("ownership")
    assert owners["requested"] == len(crypto["importers"])
    assert owners["verified"] == sum(r["package_verified"] for r in crypto["importers"])
    assert all(
        r["importer_verified"] and bool(r["package_alias"]) == r["package_verified"]
        for r in crypto["importers"]
    )
    assert len({r["alias"] for r in crypto["importers"]}) == len(crypto["importers"])
    assert crypto["dynamic_elf"] >= crypto["executables"]
    rows = data("rpm_comparison")
    assert [r["alias"] for r in rows] == json.loads(
        (root.parents[1] / "task10/evidence/cohorts.json").read_text()
    )["top"]
    for r in rows:
        if r.get("proxy"):
            trial = next(t for t in r["trials"] if t["sha256"] == r["rpm_sha256"])
            assert trial["status"] in ("GCC producer", "GCC marker")
            assert r["match"] != "same" or r["tv_version"] == r["proxy_version"]
    a = data("layout")
    base = a["c0"]
    for k, r in a.items():
        if k != "g0":
            assert (
                r["relocations"] == base["relocations"]
                and r["exports"] == base["exports"]
            )
    for group in data("merged"):
        assert group["lost_unversioned_exports"] == 0
        for k, v in group["aggregate"].items():
            assert v == sum(z[k] for z in group["separate"].values())
    domains = data("domains")
    loader = data("loader_types")
    for phase, r in domains.items():
        rows = r["rows"]
        current = data("current_comparison")
        rank = current["ranks"][phase]
        assert rank == sorted(rows, key=lambda k: (-rows[k]["dirty_kib"][0], k))[:30]
        assert all(k in current["images"] for k in rank)
        for v in rows.values():
            c = v["ceilings_kib"]
            assert 0 <= c[0] <= c[3] <= c[1] <= c[2] <= v["dirty_kib"][0]
            assert c[2] <= max(0, v["mappers"] - 1) * 4 * v["self_pages"]
        assert r["total_kib"] == [
            sum(v["ceilings_kib"][i] for v in rows.values()) for i in range(4)
        ]
        assert (
            r["without_effective_capabilities"] + r["with_effective_capabilities"]
            == r["credential_records"]
        )
        assert r["credential_records"] <= r["stable"] <= r["attempted"]
        assert r["readable_nonempty"] <= r["stable"]
        b = loader[phase]
        assert Counter(x["kind"] for x in b["children"]) == b["types"]
    assert abs(domains["playback"]["seconds_after_streamon"] - 300) <= 3


if __name__ == "__main__":
    check()
