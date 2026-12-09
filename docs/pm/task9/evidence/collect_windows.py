"""Convert private device output into an ordered, numeric-only trial ledger."""
import argparse
import json
import re
from pathlib import Path

from summarize_windows import summarize

SCALARS = (
    "elapsed_s", "ops", "user_us", "sys_us", "minflt", "total_user_us",
    "total_sys_us", "total_minflt", "total_ops", "free_samples", "rss_mean_kib",
    "valleys", "trim_us", "trim_released",
)


def numeric(value):
    if type(value) not in (int, float):
        raise ValueError("invalid numeric measurement")
    return value


def counters(pattern, text):
    match = re.search(pattern, text)
    if not match:
        raise ValueError("counter record missing")
    return tuple(map(int, match.groups()))


def collect_trial(folder, target, order, trial_id, rc):
    load, group, rep = trial_id.split("-")
    row = dict(order=int(order), load=load, group=group, rep=int(rep),
               exit=int(rc), status="failed")
    if row["exit"]:
        return row
    try:
        data = json.loads((folder / (trial_id + ".json")).read_text())
        for key in SCALARS:
            row[key] = numeric(data[key])
        for key in ("valley_kib", "free_ns"):
            if len(data[key]) != 3:
                raise ValueError("incomplete measurement vector")
            row[key] = [numeric(v) for v in data[key]]
        if target == "reference" and group != "uncounted":
            stderr = (folder / (trial_id + ".err")).read_text()
            _, total_bytes, total_walks, stop = counters(
                r"EAGER calls=(\d+) bytes=(\d+) walks=(\d+) stopped=(\d+)", stderr)
            calls, pages, walks, window_stop = counters(
                r"WINDOW calls=(\d+) pages=(\d+) walks=(\d+) stopped=(\d+)", stderr)
            row.update(advice_calls=calls, advised_bytes=pages * 4096, walks=walks,
                       stopped=max(stop, window_stop), total_walks=total_walks,
                       total_advised_bytes=total_bytes)
            if row["stopped"]:
                return row
        row["status"] = "ok"
    except (ValueError, TypeError, OSError, KeyError):
        row["status"] = "failed"
    return row


def collect_bitmaps(folder):
    result = {}
    for path in sorted([*folder.glob("bitmap-*.err"), *folder.glob("control-*.err")]):
        kind, mode, name = path.stem.split("-")
        key = f"{mode}/{name}" + (" (pressure control)" if kind == "control" else "")
        marked, resident, invalid = counters(
            r"MINCORE marked=(\d+) resident=(\d+) invalid=(\d+)", path.read_text())
        result[key] = dict(marked=marked, resident=resident, invalid=invalid)
        if name == "arenas":
            result[key]["arenas"] = path.with_suffix(".xml").read_text().count("<heap nr=")
    return result


def write(path, value):
    path.write_text(json.dumps(value, indent=1) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=("reference", "product"))
    parser.add_argument("results", type=Path, help="directory containing order.tsv")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = [collect_trial(args.results, args.target, *line.split())
            for line in (args.results / "order.tsv").read_text().splitlines()]
    write(args.output / f"{args.target}-trials.json", rows)
    write(args.output / f"{args.target}-summary.json", summarize(rows))
    if args.target == "reference":
        write(args.output / "bitmap.json", collect_bitmaps(args.results))
    print(f"{len(rows)} trials, {sum(r['status'] == 'ok' for r in rows)} valid")
