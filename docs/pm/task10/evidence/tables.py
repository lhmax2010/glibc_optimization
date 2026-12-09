"""Render all Task 10 tables from sanitized JSON, without target binaries or a toolchain."""

import json
from pathlib import Path

here = Path(__file__).resolve().parent


def load(name):
    return json.loads((here / (name + ".json")).read_text())


def table(header, rows):
    def line(row):
        return "| " + " | ".join(map(str, row)) + " |"

    return "\n".join([line(header), line(["---"] * len(header)), *(line(row) for row in rows)])


def fill(path, key, body):
    p = here.parent / path
    text = p.read_text()
    start = "<!-- BEGIN " + key + " -->"
    end = "<!-- END " + key + " -->"
    left, rest = text.split(start)
    _, right = rest.split(end)
    p.write_text(left + start + "\n\n" + body + "\n\n" + end + right)


def main():
    builds = load("builds")
    b = load("vtables")
    f = load("sharing")
    refs = load("matches")
    co = load("cohorts")
    abi = load("abi-source")
    clients = load("thorvg-clients")
    ci = load("lookup-inputs")
    d = load("mergers")
    doc = "llvm_levers.md"
    design = "shared_relro_design.md"

    def emit(k, text):
        fill(doc, k, text)

    def total(keys, field):
        return sum(f[k][field] for k in keys)

    order = co["top"]
    cpp = co["cpp"]
    rows = []
    for k, v in builds.items():
        rows.append(
            [
                k,
                v["relro"],
                v["protected"],
                v[".data.rel.ro"],
                v[".got"],
                v[".text"],
                v["ro"],
                v["rw"],
                *[v["types"].get(t, 0) for t in ("23", "2", "21", "22", "17")],
            ]
        )
    emit(
        "A",
        table(
            [
                "Build",
                "RELRO B",
                "RELRO pages",
                ".data.rel.ro B",
                ".got B",
                ".text B",
                "RO write pages",
                "RW write pages",
                "RELATIVE",
                "ABS32",
                "GLOB_DAT",
                "JUMP_SLOT",
                "TLS_DTPMOD32",
            ],
            rows,
        ),
    )
    emit(
        "ABI",
        f"""Across {clients["archive"]:,} archived TV ELFs, four images directly need thorvg. None imports a listed _ZTV/_ZTI or has an observed RTTI-to-base edge. L1303 imports 80 thorvg C++ symbols, and L1477 imports 66 C API names. Public reference sources include 39 files with thorvg mentions for L1303 and one for L1477. The two apparent subclass hits at source line 44 derive from their consumer's own gradient wrapper. Neither source scan establishes inheritance from a thorvg class. L1299 and L1302 lack an exact catalog provider. The ordinary public c0 exports 17 vtables and zero typeinfo objects. The archived thorvg exports 15 vtables. Its RELRO bytes, .data.rel.ro bytes and relocation count are {abi["tv"]}, versus {abi["c0"]} for c0. The count difference exceeds 10%, so c0's one-page improvement has no validated TV-page equivalent. The TV .dynsym identifies {abi["tv_identified_pure"]} pure pages. [Comparable extents and source-file fingerprints](evidence/abi-source.json)""",
    )
    rows = []
    for k in cpp:
        v = b[k]
        r = refs[k]
        rows.append(
            [
                k,
                v["PD"],
                v["n"],
                r["status"],
                r["mapped"],
                v["exported"],
                len(v["users"]),
                v["abi"],
                f"{v['vt_writes']}/{v['all_writes']}",
                v["mixed"],
                v["pure"],
                v["raw"],
                v["cap"],
            ]
        )
    byclass = [
        (
            t,
            sum(v["abi"] == t for v in b.values()),
            sum(v["raw"] for v in b.values() if v["abi"] == t),
            sum(v["cap"] for v in b.values() if v["abi"] == t),
        )
        for t in "SGE"
    ]
    emit(
        "B",
        table(
            [
                "TV alias",
                "Dirty KiB",
                "Mapped",
                "Public comparison",
                "B0 vtables",
                "ABI exports",
                "Importers",
                "Class",
                "Vtable writes / RELRO writes",
                "Mixed pages",
                "Pure pages",
                "Raw KiB",
                "Cap KiB",
            ],
            rows,
        )
        + "\n\n"
        + table(
            ["ABI class", "Libraries", "Raw ceiling KiB", "Capped ceiling KiB"],
            [
                *byclass,
                ("Union", len(b), sum(v["raw"] for v in b.values()), sum(v["cap"] for v in b.values())),
            ],
        )
        + "\n\nAll rows are lower bounds on the **inventory of identifiable pure pages**. The corresponding KiB ceilings apply only to those identified pages. "
        + f"{sum(r['status'] == 'Matched reference' for r in refs.values())} references passed the gate and {sum(r['mapped'] for r in refs.values())} distinct per-image vtable extents aligned.",
    )
    receipt = load("receipt")
    emit(
        "C1",
        table(
            [
                "Target, -O2 -fPIC",
                "Probe",
                "llvm.load.relative calls",
                "Dynamic relocations",
                "RELATIVE",
            ],
            [
                [
                    v["arch"],
                    v["case"].lower(),
                    v["relative_IR_calls"],
                    v["all_relocations"],
                    v["relative_relocations"],
                ]
                for v in receipt["probes"]
            ],
        ),
    )
    emit(
        "C3",
        table(
            [
                "TV alias",
                "RELRO B",
                "Adjacent candidate slots",
                "Screened candidate slots",
                "Source-confirmed local slots mapped by B0",
                "Converted on stock ARM32",
            ],
            [
                [
                    k,
                    v["relro"],
                    v["adjacent"],
                    v["plausible_slots"],
                    v["ir_mapped"] if "source_ir_slots" in v else "unverified",
                    0,
                ]
                for k, v in sorted(ci.items(), key=lambda pair: -pair[1]["relro"])
            ],
        ),
    )
    rows = []
    for g in d:
        rows.append(
            [
                ", ".join(g["group"]),
                g["n"],
                4 * g["padding_pages"],
                g["packing_raw"],
                g["packing_cap"],
                g["internal"],
                g["internal"] * g["n"],
                g["got_slots"],
                g["got_touched"],
                g["got_touched"] * g["n"],
                g["only_internal_pages"],
                g["pair_kib"],
            ]
        )
    emit(
        "D",
        table(
            [
                "Group",
                "Mapped",
                "Packing KiB/process",
                "Raw KiB",
                "Capped KiB",
                "Internal relocs/process",
                "Relocs × processes",
                "GOT slots/process",
                "GOT pages touched/process",
                "GOT pages × processes",
                "Whole pages freed/process ceiling",
                "Best pair KiB",
            ],
            rows,
        ),
    )
    notes = [
        "The first member is the ELF interpreter. Preserve its executable entry path and bootstrap ordering, and version all existing libc/runtime ABI entry points.",
        "C++ runtime ABI, exception propagation and symbol version lookup cross the new ownership boundary. Retain version-compatible SONAME interfaces.",
        "Several members expose client-facing symbols. Prove that the grouped clients can share one version and coordinate ownership for the unresolved packages.",
    ]
    emit(
        "BLOCKERS",
        table(
            [
                "Group",
                "Outside NEEDED consumers",
                "Source-RPM families known / members unresolved",
                "Release obstacle",
            ],
            [
                [
                    ", ".join(g["group"]),
                    g["external_consumers"],
                    f"{g['known_source_families']} / {g['unknown_families']}",
                    msg,
                ]
                for g, msg in zip(d, notes)
            ],
        )
        + "\n\nExisting SONAME references require coordinated relinking or compatibility DSOs. The outside consumer counts are distinct archived images. Runtime discovery and future installation can add consumers. [Per-member NEEDED counts and family coverage](evidence/mergers.json)",
    )
    fill(
        design,
        "F",
        table(
            [
                "TV alias",
                "RELRO PD KiB",
                "Maps",
                "Protected",
                "Written",
                "Self",
                "External",
                "Other",
                "Self/written",
                "Self raw KiB",
                "Self cap KiB",
                "Group pages",
                "Group cap KiB",
            ],
            [
                [
                    k,
                    v["PD"],
                    v["n"],
                    v["protected"],
                    v["writes"],
                    v["self"],
                    v["external"],
                    v["other"],
                    f"{100 * v['self'] / v['writes']:.1f}%" if v["writes"] else "—",
                    v["raw"],
                    v["cap"],
                    v["group"],
                    v["group_cap"],
                ]
                for k in order
                for v in [f[k]]
            ],
        ),
    )
    fill(
        design,
        "UNION",
        table(
            [
                "Population",
                "Self raw KiB",
                "Self capped KiB",
                "Dependency group capped KiB",
                "Self ∪ aligned tables ∪ verified native hydra KiB",
                "Group ∪ aligned tables ∪ verified native hydra KiB",
            ],
            [
                [name, *[total(keys, i) for i in ("raw", "cap", "group_cap", "union", "group_union")]]
                for name, keys in [("Top 30", order), ("All archived images", f)]
            ],
        )
        + f"\n\nUnder the earlier hypothetical native common and hardware cohorts, the all-image self/table/fork union is {co['hypothetical']['common']:,} and {co['hypothetical']['hw']:,} KiB respectively. The two totals are alternative scenarios.",
    )
    emit(
        "LEVERS",
        table(
            [
                "Lever",
                "GCC available",
                "LLVM available",
                "Measured or estimated saving at TV addresses",
                "ABI or packaging cost",
                "Next verification",
            ],
            [
                [
                    "Relative C++ vtables",
                    "No equivalent in tested GCC 14",
                    "Yes, experimental",
                    f"{sum(v['cap'] for v in b.values())} KiB identified pure-page ceiling across the top 30 C++ images. Public thorvg saves one RELRO write page.",
                    "Coordinate all consumers of affected virtual interfaces",
                    "Rebuild the C++ client and repeat pixel, dispatch and dirty-page measurements",
                ],
                [
                    "Relative lookup tables",
                    "No equivalent automatic pass tested",
                    "Yes on AArch64, gated off on armv7",
                    "0 KiB from the stock pass on this target",
                    "Local tables avoid a public ABI change",
                    "Test an ARM32 backend change on exact IR use chains",
                ],
                [
                    "LTO consolidation",
                    "Yes",
                    "Yes",
                    f"{d[0]['packing_cap']:,} KiB estimated for the most widely co-mapped group",
                    "SONAMEs, symbol preemption, package ownership",
                    "Trial-link one compatible group and inspect the remaining writes",
                ],
                [
                    "Shared pre-relocated RELRO",
                    "Compiler independent",
                    "Compiler independent",
                    f"{total(f, 'cap'):,} KiB self-only upper bound across the archive",
                    "Loader, immutable backing, address-space and trust-domain policy",
                    "Review address diversity and measure whole-page equality and reservation hit rate",
                ],
            ],
        ),
    )


if __name__ == "__main__":
    main()
