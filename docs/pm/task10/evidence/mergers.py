"""Select the highest Jaccard cohorts first. Report one proposal per identical process set."""

from math import ceil
from itertools import combinations
from inventory import *
from model import family_index


def main():
    summary = load(work / "summary.json")
    measure = load(work / "measures.json")
    fam = family_index(summary)
    groups = defaultdict(list)
    for k, v in summary.items():
        ps = frozenset(measure.get(k, {}))
        if len(ps) >= 10:
            groups[ps].append(k)
    perfect = [
        (ps, sorted(g, key=lambda k: (-summary[k]["dirty"], k))[:6])
        for ps, g in groups.items()
        if len(g) >= 2
    ]
    assert len(perfect) >= 10
    perfect.sort(key=lambda row: (-len(row[0]), row[1]))
    results = []
    for ps, g in perfect[:10]:
        images = {k: cached(k) for k in g}
        defined = {
            k: {
                s[0]
                for s in e["syms"]
                if s[5] and s[4] in (0, 3) and s[3] >> 4 in (1, 2, 10) and s[3] & 15 not in (6, 10)
            }
            for k, e in images.items()
        }
        internal = got_hits = got_touched = exclusive = 0
        for k, e in images.items():
            peers = [h for h in g if h != k and images[h]["soname"] in e["needed"]]
            accepted = set()
            got_pages = set()
            for a, t, i in e["locations"]:
                if t not in (2, 21, 22) or not i:
                    continue
                name, _, _, _, _, sh = e["syms"][i]
                if sh or sum(name in defined[h] for h in peers) != 1:
                    continue
                internal += 1
                if any(lo <= a < hi for lo, hi in e["got"]):
                    got_pages.add(a // PAGE)
                    got_hits += 1
                    if t in (21, 22):
                        accepted.add(a)
            got_touched += len(got_pages)
            exclusive += sum(
                all(a in accepted for a, t, i in rs)
                for p, rs in write_pages(e).items()
                if p in got_pages
            )
        payload = [e["used"] for e in images.values()]
        padding_pages = sum(
            sum(ceil(sz / PAGE) for sz in col) - ceil(sum(col) / PAGE) for col in zip(*payload)
        )

        def paired(pair):
            return sum(min(sum(measure[k][p]) for k in pair) for p in ps)

        pair = max(combinations(g, 2), key=paired)

        # Enforce an independent PD cap on each contributing member. Saving a packing
        # page must draw on some member's resident bytes in that protection class.
        def pack(p):
            return sum(
                min(
                    4 * (sum(ceil(z / PAGE) for z in col) - ceil(sum(col) / PAGE)),
                    sum(min(measure[k][p][i], 4 * ceil(z / PAGE)) for k, z in zip(g, col)),
                )
                for i, col in enumerate(zip(*payload))
            )

        names = {e["soname"] for e in images.values()}
        users = [h for h, v in summary.items() if h not in g and names.intersection(v["needed"])]
        results.append(
            dict(
                group=g,
                n=len(ps),
                jaccard=1,
                payload=payload,
                padding_pages=padding_pages,
                packing_raw=4 * len(ps) * padding_pages,
                packing_cap=sum(pack(p) for p in ps),
                internal=internal,
                got_slots=got_hits,
                got_touched=got_touched,
                only_internal_pages=exclusive,
                pair=pair,
                pair_kib=paired(pair),
                external_consumers=len(users),
                cpp_members=sum(summary[k]["cpp"] for k in g),
                known_source_families=len({fam[k][0] for k in g if len(fam[k]) == 1}),
                unknown_families=sum(len(fam[k]) != 1 for k in g),
                member_external_needed={
                    k: sum(images[k]["soname"] in v["needed"] for h, v in summary.items() if h not in g)
                    for k in g
                },
            )
        )
    save(out / "mergers.json", results)


if __name__ == "__main__":
    main()
