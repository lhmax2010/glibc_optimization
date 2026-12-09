"""Intersect verified source guards with the TV relocation-write ledger."""
import json
import sys
from pathlib import Path

def estimate(pages, guard_sets):
    results = {}
    for lib, receipt in guard_sets.items():
        rows = {}
        for group, definitions in receipt["guards"].items():
            matched = set(pages[lib]["categories"]) & definitions.keys()
            covered = [int(index) for index, p in pages[lib]["pages"].items()
                       if p["writes"] and not p["unassigned"] and p["writes"].keys() <= matched]
            rows[group] = dict(pages=covered, objects=sorted(matched), source=definitions)
        results[lib] = rows
    return results

if __name__ == "__main__":
    pages, guards = (json.loads(Path(path).read_text()) for path in sys.argv[1:3])
    Path(sys.argv[3]).write_text(json.dumps(estimate(pages,guards),indent=1)+"\n")
