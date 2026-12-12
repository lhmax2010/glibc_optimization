"""Render the Task 21 tables from the aliased JSON receipt."""
import json
from pathlib import Path
from statistics import mean


ROLES = [f"S{i:02d}" for i in range(1, 8)] + ["APP"]


def number(value):
    if value is None:
        return "—"
    rounded = round(value, 2)
    return f"{rounded:,.2f}".rstrip("0").rstrip(".") if rounded else "0"


def by_state(runs, metric):
    groups = {"stock": [], "off": [], "restored": []}
    for run in runs:
        if run.get("scored"):
            value = metric(run)
            if value is not None:
                groups[run["phase"]].append(value)
    return groups


def summary(values):
    if not values:
        return "—"
    return f"{number(mean(values))} [{number(min(values))}, {number(max(values))}] ({len(values)})"


def difference(a, b):
    if not a or not b:
        return None
    return mean(a) - mean(b)


def table_row(label, groups):
    stock, off, restored = (groups[k] for k in ("stock", "off", "restored"))
    cells = [label, summary(stock), summary(off), number(difference(off, stock)),
             number(restored[0]) if restored else "—", number(difference(restored, stock))]
    return "| " + " | ".join(cells) + " |"


def table(label):
    return [f"| {label} | Stock mean [min, max] (n) | Disabled mean [min, max] (n) | Disabled − stock | Restored | Restored − stock |",
            "| --- | ---: | ---: | ---: | ---: | ---: |"]


def render(receipt):
    runs = receipt["runs"]
    lines = []
    for offset in ("idle", "60", "300", "600"):
        heading = "Idle at 480 seconds of uptime" if offset == "idle" else f"STREAMON +{offset} seconds"
        lines.extend([f"### {heading}", "", *table("Memory (KiB)")])
        for key, label in (("mem_available_kib", "MemAvailable"), ("system_pss_kib", "System Pss")):
            groups = by_state(runs, lambda r: r["samples"][offset].get(key))
            lines.append(table_row(label, groups))
        for role in ROLES:
            for key, label in (("pss_kib", "Pss"), ("private_dirty_kib", "Private_Dirty")):
                groups = by_state(runs, lambda r: r["samples"][offset]["roles"].get(role, {}).get(key))
                lines.append(table_row(f"{role} {label}", groups))
        lines.append("")
    lines.extend(["### Playback CPU and faults", "", *table("Counter")])
    for key, label in (("busy_cpu_seconds", "System busy CPU (s)"),
                       ("total_cpu_seconds", "System total CPU (s)"),
                       ("system_faults_per_s", "System faults/s"),
                       ("system_major_faults_per_s", "System major faults/s")):
        groups = by_state(runs, lambda r: r.get("playback_counters", {}).get(key))
        lines.append(table_row(label, groups))
    for role in ROLES:
        for key, label in (("cpu_seconds", "CPU (s)"), ("minor_faults", "minor faults")):
            groups = by_state(runs, lambda r: r.get("playback_counters", {}).get("roles", {}).get(role, {}).get(key))
            lines.append(table_row(f"{role} {label}", groups))
    return "\n".join(lines)


if __name__ == "__main__":
    print(render(json.loads(Path(__file__).with_name("scored_playback.json").read_text())))
