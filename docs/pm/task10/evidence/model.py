"""Calculate snapshot bounds. Sets are protected TV image pages, never reference pages."""

from bisect import bisect_right
from inventory import *


def family_index(summary):
    providers = defaultdict(set)
    for pkg in load(work / "packages.json"):
        for n in pkg["provides"]:
            providers[n].add(pkg["src"])
    return {k: sorted(providers[v["soname"]]) for k, v in summary.items()}


def main():
    summary = load(work / "summary.json")
    measure = load(work / "measures.json")
    refs = load(out / "matches.json")
    ranges = load(work / "vt-ranges.json")
    j = load("temp/task4/joined.private.json")
    rank = sorted(summary, key=lambda k: (-summary[k]["dirty"], k))
    cpp = [k for k in rank if summary[k]["cpp"]][:30]
    assert set(refs) == set(cpp)
    families = family_index(summary)
    exports = {}
    all_abi = set()
    for k in cpp:
        exports[k] = {
            s[0]
            for s in cached(k)["syms"]
            if s[0].startswith(("_ZTV", "_ZTI")) and s[5] and s[4] in (0, 3) and s[3] >> 4 in (1, 2, 10)
        }
        all_abi.update(exports[k])
    builds = load(out / "builds.json")
    thor = next(k for k, v in summary.items() if v["soname"].startswith("libthorvg.so"))
    te = cached(thor)
    thor_exports = {s[0] for s in te["syms"] if s[5] and s[0].startswith(("_ZTV", "_ZTI"))} | set(
        builds["c0"]["exports"]
    )
    all_abi.update(thor_exports)
    symin = defaultdict(set)
    clients = {}
    b = {}
    f = {}
    ledger = {}
    tab = load("docs/pm/task9/evidence/pages.json")
    eligible = load("temp/private/task8/b-summary.json")
    table_sets = {}
    for k, v in tab.items():
        allowed = {obj for obj, c in v["categories"].items() if c in eligible[k]["kinds"]}
        table_sets[k] = {
            int(p)
            for p, q in v["pages"].items()
            if q["writes"] and not q["unassigned"] and set(q["writes"]) <= allowed
        }
        assert len(table_sets[k]) == v["all_clear"]
    for k in rank:
        e = cached(k)
        sym = e["syms"]
        imports = {s[0] for s in sym if not s[5]}
        for n in imports & all_abi:
            symin[n].add(k)
        if (
            k != thor
            and (e["soname"] != te["soname"])
            and (te["soname"] in e["needed"] or imports & thor_exports)
        ):
            # RTTI-to-base pointer inside a defined derived typeinfo is direct positive evidence.
            rtti = [(s[1], s[1] + s[2]) for s in sym if s[5] and s[0].startswith("_ZTI") and s[2]]
            inherits = sum(
                i
                and sym[i][0] in thor_exports
                and sym[i][0].startswith("_ZTI")
                and any(lo <= a < hi for lo, hi in rtti)
                for a, t, i in e["locations"]
            )
            clients[k] = dict(
                abi_names=sorted(imports & thor_exports),
                cpp_imports=sum(n.startswith("_Z") and "3tvg" in n for n in imports),
                c_imports=sum(n.startswith("tvg_") for n in imports),
                inheritance_edges=inherits,
            )
        pages = {p: r for p, r in write_pages(e).items() if e["begin"] <= p * PAGE < e["end"]}
        self_set = {p for p, rs in pages.items() if all(t == 23 and not i for a, t, i in rs)}
        external = {p for p, rs in pages.items() if any(i and not sym[i][5] for a, t, i in rs)}
        group = {
            p
            for p, rs in pages.items()
            if all(
                (t == 23 and not i) or (t in (2, 21, 22) and i and sym[i][3] & 15 not in (6, 10))
                for a, t, i in rs
            )
        }
        n = summary[k]["mapped"]
        ms = measure.get(k, {})

        def bound(pg):
            return min(sum(min(v[0], 4 * len(pg)) for v in ms.values()), 4 * len(pg) * max(0, n - 1))

        def union(pg, tab):
            return min(
                sum(min(v[0], 4 * len(pg | tab)) for v in ms.values()),
                4 * len(pg | tab) * n - 4 * len(pg - tab) if n else 0,
            )

        ts = {p + e["image"] for p in table_sets.get(k, set())}
        assert ts <= pages.keys()
        f[k] = dict(
            PD=summary[k]["dirty"],
            n=n,
            protected=(e["end"] - e["begin"]) // PAGE,
            writes=len(pages),
            self=len(self_set),
            external=len(external),
            other=len(set(pages) - external - self_set),
            group=len(group),
            raw=4 * len(self_set) * max(0, n - 1),
            cap=bound(self_set),
            group_cap=bound(group),
            table=len(ts),
            overlap=len(self_set & ts),
            union=union(self_set, ts),
            group_union=union(group, ts),
        )
        if k in cpp:
            extents = set(map(tuple, ranges.get(k, [])))
            extents.update((s[1], s[2]) for s in sym if s[5] and s[0].startswith("_ZTV") and s[2])
            # Merge overlapping aliases and require every byte of each pointer slot to fit.
            merged = []
            for a, size in sorted(extents):
                if merged and a <= merged[-1][1]:
                    merged[-1][1] = max(merged[-1][1], a + size)
                else:
                    merged.append([a, a + size])
            starts = [x for x, y in merged]

            def owned(a, t, symbol):
                i = bisect_right(starts, a) - 1
                width = sym[symbol][2] if t == 20 else 8 if t == 13 else 4
                return i >= 0 and width > 0 and a + width <= merged[i][1]

            owned_writes = {p: sum(owned(*r) for r in rs) for p, rs in pages.items()}
            pure = [p for p, rs in pages.items() if owned_writes[p] == len(rs)]
            b[k] = dict(
                n=n,
                PD=summary[k]["dirty"],
                pure=len(pure),
                pages=[p - e["image"] for p in pure],
                raw=4 * len(pure) * n,
                cap=sum(min(v[0], 4 * len(pure)) for v in ms.values()),
                exported=len(exports[k]),
                vt_writes=sum(owned_writes.values()),
                all_writes=sum(map(len, pages.values())),
                mixed=sum(0 < owned_writes[p] < len(rs) for p, rs in pages.items()),
            )
        if k in rank[:30] or k in cpp:
            ledger[k] = {j["pid_alias"][pid]: v for pid, v in ms.items()}
    for k, v in b.items():
        users = set().union(*(symin[n] for n in exports[k])) - {k} if exports[k] else set()
        fam = families[k]
        same = bool(len(fam) == 1 and all(families[u] == fam for u in users))
        v.update(
            users=sorted(users),
            abi="S" if not users else "G" if same else "E",
            family_known=len(fam) == 1,
            unresolved_users=sum(len(families[u]) != 1 for u in users),
        )
    save(out / "vtables.json", b)
    save(out / "sharing.json", f)
    save(out / "dirty-ledger.json", ledger)
    save(out / "thorvg-clients.json", dict(archive=len(summary), image=thor, clients=clients))
    info = load("temp/private/task7/a.json")
    unresolved = {p for p, role, *_ in info["observed"] if role == "Unresolved application"}
    totals = {}
    for variant in ("common", "hw"):
        gain = 0
        for path in info[variant]:
            if path not in j["alias"]:
                continue
            k = j["alias"][path]
            if k not in f:
                continue
            row = f[k]
            budget = 4 * (row["self"] + row["table"] - row["overlap"])
            amounts = {j["pid_alias"][p]: v[0] for p, v in measure.get(k, {}).items()}
            cohort = {p: v for p, v in amounts.items() if p in unresolved}
            if not cohort:
                continue
            keep = max(cohort, key=lambda p: (cohort[p], p))
            # Full-image fork sharing covers every candidate on each removed copy.
            # Upper bound from partition, intersected with the two independent budgets.
            combined = sum(
                (v if p in cohort and p != keep else min(v, budget)) for p, v in amounts.items()
            )
            hyd = sum(cohort.values()) - cohort[keep]
            gain += min(combined, row["union"] + hyd) - row["union"]
        totals[variant] = sum(v["union"] for v in f.values()) + gain
    save(out / "cohorts.json", dict(top=rank[:30], cpp=cpp, hypothetical=totals))


if __name__ == "__main__":
    main()
