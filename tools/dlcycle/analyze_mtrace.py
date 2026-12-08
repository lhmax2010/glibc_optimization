"""Group surviving dlcycle mtrace requests by caller and measured cycle."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import subprocess

record = re.compile(
    r"^(?:@ (?P<where>.*?)\[(?P<pc>0x[0-9a-fA-F]+)\] )?"
    r"(?P<op>[+<>!\-]) (?P<ptr>0x[0-9a-fA-F]+|\(nil\))"
    r"(?: (?P<size>0x[0-9a-fA-F]+|0))?$"
)
phase_names = {249: "open/close", 250: "residency probes", 251: "sampler"}

def trace(path, warmup, cycles):
    live = {}
    pending = None
    markers = []
    marker_addrs = set()
    cycle = warmup
    phase = "start"
    unmatched = 0
    temporal_counts = []
    with path.open() as lines:
        assert next(lines).strip() == "= Start", path
        for line in lines:
            if line.rstrip("\n") == "= End":
                break
            match = record.fullmatch(line.rstrip("\n"))
            if not match:
                raise ValueError(f"unexpected trace event in {path}: {line!r}")
            where, pc, op, ptr, amount = match.groups()
            size = int(amount, 16) if amount else 0
            module = Path((where or "").partition(":")[0]).name or "unresolved module"
            address = int(pc, 16) if pc else None
            marker = module == "dlcycle-mtrace" and op == "+" and size in phase_names
            if marker:
                marker_addrs.add(address)
                markers.append(size)
                if size == 249:
                    if cycle > warmup:
                        temporal_counts.append(Counter(item[:3] for item in live.values()))
                    cycle += 1
                phase = phase_names[size]
            if op == "<":
                assert pending is None
                pending = ptr
            elif op == ">":
                assert pending is not None
                if pending not in live:
                    unmatched += 1
                live.pop(pending, None)
                pending = None
                if ptr != "(nil)":
                    live[ptr] = (module, address, phase, size, cycle, marker)
            elif op == "-" and ptr != "(nil)":
                if ptr not in live:
                    unmatched += 1
                live.pop(ptr, None)
            elif op == "+" and ptr != "(nil)":
                assert ptr not in live, (path, cycle, ptr)
                live[ptr] = (module, address, phase, size, cycle, marker)
        else:
            raise ValueError(f"incomplete trace {path}")
        assert not lines.read().strip()
    assert markers == [249, 250, 251] * (cycles - warmup) and pending is None, (path, Counter(markers))
    assert not any(item[-1] for item in live.values())
    temporal_counts.append(Counter(item[:3] for item in live.values()))
    grouped = defaultdict(Counter)
    count = Counter()
    for module, address, phase, size, cycle, marker in live.values():
        grouped[module, address, phase][cycle] += size
        count[module, address, phase] += 1
    rows = []
    for key, cycles in grouped.items():
        module, address, phase = key
        rows.append(dict(module=module, address=address, phase=phase,
                         sites_active_at_cycle_end=[c[key] for c in temporal_counts],
                         requests=count[key], cycle_B=dict(sorted(cycles.items())),
                         surviving_B=sum(cycles.values())))
    return {"sites": sorted(rows, key=lambda r: -r["surviving_B"]),
            "trace_before_window_unmatched_frees": unmatched, "marker_addresses": sorted(marker_addrs)}

def identity(path):
    notes = subprocess.check_output(["readelf", "-n", path], text=True, stderr=subprocess.DEVNULL)
    return re.search(r"Build ID: ([\da-f]+)", notes)[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("-n", "--cycles", type=int, default=100)
    parser.add_argument("-w", "--warmup", type=int, default=5)
    parser.add_argument("--symbols", action="append", nargs=3, metavar=("MODULE", "ELF", "DEBUG"), default=[])
    args = parser.parse_args()
    if not 0 <= args.warmup < args.cycles:
        parser.error("the trace requires at least one measured cycle")
    symbols = {}
    for module, elf, debuginfo in args.symbols:
        if module in symbols or identity(elf) != identity(debuginfo):
            parser.error(f"duplicate module or mismatched build ID for {module}")
        symbols[module] = debuginfo
    try:
        report = trace(args.trace, args.warmup, args.cycles)
    except (AssertionError, ValueError) as error:
        parser.error(f"incomplete or malformed trace: {error}")
    for site in report["sites"]:
        debug = symbols.get(site["module"])
        address = site["address"]
        if debug and address:
            pc = hex((address & ~1) - 1)
            frames = subprocess.check_output(
                ["addr2line", "-f", "-i", "-e", debug, pc], text=True
            ).splitlines()
            site["source"] = list(zip(frames[::2], frames[1::2]))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
