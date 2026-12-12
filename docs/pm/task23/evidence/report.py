"""Render the Task 23 tables from the disclosure-safe ledgers."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORT = HERE.parent
NAMES = {
    "idle": "Idle (Task 22)",
    "playback": "Playback +300 s (Task 22)",
    "long-idle": "Long idle",
    "multi-app": "Four applications",
    "post-playback": "After playback",
}


def load(name):
    return json.loads((HERE / (name + ".json")).read_text())


def table(head, rows):
    def line(values):
        return "| " + " | ".join(str(v) for v in values) + " |"

    return "\n".join(
        [line(head), line(["---"] * len(head)), *(line(row) for row in rows)]
    )


def domain_report(data):
    totals = [v["totals"] for v in data.values()]
    txt = [
        "# Same-domain RELRO ceilings with an exact capability mask",
        "At idle, adding an exact effective-capability match to D2 changes the ceiling from "
        f"{data['idle']['totals'][1]:,} to **{data['idle']['totals'][2]:,} KiB**. During playback it changes "
        f"from {data['playback']['totals'][1]:,} to **{data['playback']['totals'][2]:,} KiB**. "
        "The Task 22 idle references of 15,260 and 30,640 KiB correspond to two different eligibility rules, D1 and D2. "
        "Playback has its own D2 reference. [Task 22 reference](../task22/tv_domain_coverage.md) · [State and image ledger](evidence/domains.json)",
        table(
            [
                "State",
                "Stable PIDs",
                "Complete credentials",
                "D1 KiB",
                "D2 KiB",
                "D2 + mask KiB",
                "D3 KiB",
                "Change from D2 KiB",
                "Above D1 KiB",
            ],
            (
                [
                    NAMES[s],
                    v["stable"],
                    v["credentials"],
                    *v["totals"],
                    v["totals"][2] - v["totals"][1],
                    v["totals"][2] - v["totals"][0],
                ]
                for s, v in data.items()
            ),
        ),
        table(
            [
                "Grouping",
                f"Minimum across {len(data)} observed states (KiB)",
                f"Maximum across {len(data)} observed states (KiB)",
            ],
            (
                [name, min(v[i] for v in totals), max(v[i] for v in totals)]
                for i, name in enumerate(["D1", "D2", "D2 + mask", "D3"])
            ),
        ),
        "D1 uses non-root, capability-free processes with matching effective UID and Smack label. D2 uses that identity pair for all processes, including root. D2 + mask also requires the exact effective capability bitmap to match. D3 groups all mapped processes. The masks come from a single observation per process. Root-group aliases are consistent across the states in this report. A process can have additional permitted or inheritable capabilities. The port has stricter admission requirements. [Admission rules](product_port_plan.md)",
        "For an image with S protected 4 KiB pages whose writes are exclusively self-relative, let B = 4 × S KiB. For each eligible group of N mappers the estimate is the smaller of B × (N − 1) and the sum of min(B, observed RELRO Private_Dirty) over its members. The retained copy is counted once per domain and image. RW Private_Dirty is measured separately. The estimates do not establish which individual dirty pages held equal bytes. [Reducer](evidence/domains.py) · [ELF and smaps join](evidence/attribute.py)",
        "## Root groups by label and effective capability mask",
        "Each state lists up to ten observed groups in descending KiB. The process count includes stable kernel threads with credentials. The mapper count includes processes with at least one attributed image. Category counts cover every process. I denotes the system manager, K a kernel thread, and P an otherwise unclassified direct child of the system manager. U denotes an unresolved role. S01–S08 identify the known playback roles by exact process-name matching. MEDIA, NET, DEV, LOG, APP, IPC and TIME identify unambiguous subsystem words in a running unit’s description, joined through its main process name. A cross-boot name match is a role proxy. Parentage gives a supervision category only. The ledger retains every observed group. [Reducer and category definitions](evidence/domains.py) · [Playback roles](../task21/dedicated_tv_allocator_ab.md)",
        table(
            [
                "State",
                "Root group",
                "Processes",
                "Mappers",
                "Ceiling KiB",
                "Category × processes",
            ],
            (
                [
                    NAMES[s],
                    g["group"],
                    g["processes"],
                    g["mappers"],
                    g["ceiling"],
                    ", ".join(f"{k} × {v}" for k, v in g["categories"].items()),
                ]
                for s, phase in data.items()
                for g in phase["root_groups"][:10]
            ),
        ),
        "All totals use the hash-matched accounting population. Missing, ambiguous and non-attributable mappings remain outside the estimate. The capture report gives coverage for the new states. Task 22 recorded four unresolved library paths per state with zero additional read-only private dirty allowance in those sweeps. The observations describe one device and one capture per state. These opportunities overlap layout changes and other page-sharing estimates. [Capture coverage](tv_multistate_capture.md) · [Prior coverage](../task22/evidence/domains.json)",
    ]
    (REPORT / "domain_capmask_bounds.md").write_text("\n\n".join(txt) + "\n")


def layout_report():
    d = load("alignment")
    images = d["images"]
    ranks = {s: {r["alias"]: r for r in v} for s, v in d["states"].items()}
    idle, play = ranks["idle"], ranks["playback"]

    def rank(k):
        return (
            -max(idle[k]["upper_kib"], play[k]["upper_kib"]),
            -max(idle[k]["n"], play[k]["n"]),
            k,
        )

    order = sorted(images, key=rank)[:20]
    total = lambda state: sum(row["upper_kib"] for row in ranks[state].values())
    aligned = sum(v["offset"] == 0 for v in images.values())
    no_relro = sum(v["offset"] is None for v in images.values())
    unresolved = sum(v["aligned"] is None for v in images.values())
    ctrl = d["control"]
    c0 = ctrl["c0"]
    txt = [
        "# RELRO start alignment across the archived TV shared libraries",
        f"At TV addresses, the estimated saving is **{total('idle'):,} KiB at idle and {total('playback'):,} KiB during playback**. "
        f"The archive has {len(images):,} shared-library identities ({d['distinct_digests']:,} distinct ELF byte sequences). "
        f"{aligned:,} have a 4 KiB-aligned RELRO start, {len(images) - aligned - no_relro:,} have a nonzero offset, and {no_relro} have no RELRO header. "
        f"{unresolved} layouts have writes in the protected prefix and therefore have no translated estimate. "
        "H-prefixed aliases designate distinct historical ELF bytes for an alias with a newer local image. Historical images receive no current-process credit. [Full image and mapper ledger](evidence/alignment.json)",
        "The model keeps the relative offsets of all existing relocation writes in the loader-protected pages and moves the payload start to the next page boundary. The end can be padded to preserve protection. It counts distinct destination pages at 4 KiB, including writes crossing a page boundary, packed relative relocations and the ARM TLS descriptor's second word. An image with a write before the nominal start cannot be translated from the payload alone. Page-level savings are capped independently at each process's observed RELRO Private_Dirty. Mixed or unattributed VMAs receive no credit. These figures estimate the reduction from selecting beneficial layouts, with unchanged mapping populations. They are not observations of a rebuilt TV. [ELF model and process cap](evidence/alignment.py)",
        "## Top 20 images",
        "Ranking uses the larger state-specific ceiling, then the larger mapper count, then the alias. Zero rows are ties. Each pair of mapper counts and estimates is ordered idle / playback.",
        table(
            [
                "Image",
                "Start offset B",
                "Written RELRO pages before / aligned",
                "Mappers",
                "Estimated saving KiB",
                "Leading pad B",
            ],
            (
                [
                    k,
                    images[k]["offset"] if images[k]["offset"] is not None else "—",
                    f"{images[k]['old']} / {images[k]['aligned'] if images[k]['aligned'] is not None else 'unavailable'}",
                    f"{idle[k]['n']} / {play[k]['n']}",
                    f"{idle[k]['upper_kib']} / {play[k]['upper_kib']}",
                    images[k]["front_padding"],
                ]
                for k in order
            ),
        ),
        "## File size and virtual address span",
        f"Padding only the initial boundary would require 0–4,095 bytes per image, adding {sum(v['front_padding'] for v in images.values()):,} bytes across the listed identities before any existing gap is consumed. This is the sum of local padding requests. Actual file bytes and PT_LOAD span depend on the other segment starts, maximum page size and end padding. A target-wide LLD option can affect several segments. File length and mapped span therefore need separate measurements.",
        table(
            [
                "Public thorvg link",
                "Start offset B",
                "Written RELRO pages",
                "ELF file B",
                "File change B",
                "PT_LOAD span KiB",
                "Span change KiB",
            ],
            (
                [
                    k,
                    r["offset"],
                    r["old"],
                    r["file_bytes"],
                    r["file_bytes"] - c0["file_bytes"],
                    4 * r["span_pages"],
                    4 * (r["span_pages"] - c0["span_pages"]),
                ]
                for k, r in ctrl.items()
            ),
        ),
        f"The baseline translation predicts {c0['aligned']} protected pages with relocation writes for the control, matching both actual separated-segment links. PT_LOAD span includes virtual holes between the first and last loadable pages. Its change is not RSS. "
        f"Across current mappings the adverse destination-page count before any dirty cap is {sum(x['adverse_write_pages'] for x in idle.values())} at idle and {sum(x['adverse_write_pages'] for x in play.values())} during playback. "
        "A product relink is still needed to measure file offsets, the final relocation stream and memory use for a candidate. [Public same-object link procedure](../task22/evidence/layout_trials.py) · [Original control](../task22/llvm_vs_gcc_relro.md)",
    ]
    (REPORT / "lld_relro_alignment.md").write_text("\n\n".join(txt) + "\n")


def capture_report():
    r = load("capture")
    cov = load("coverage")
    data = load("domains")
    boots = r["boots"]
    dur = r["durations"]
    text = [
        "# Dedicated TV multi-state captures",
        f"TV-C completed {len(cov)} new workload sweeps. Each state used a fresh boot. The controller verified both registered device identifiers after connecting and held the device lock through cleanup. A sweep reads each PID's credentials, access-control label, effective capabilities and smaps, with a start-time check on both sides. Task 22 provides the two earlier observations. [Session receipt](evidence/capture.json) · [Coverage](evidence/coverage.json) · [Task 22 methodology](../task22/tv_domain_coverage.md)",
        table(
            [
                "State",
                "PIDs attempted / stable",
                "Nonempty smaps",
                "Verified / observed library paths",
                "Sweep s",
                "RELRO Private_Dirty KiB",
                "RW Private_Dirty KiB",
                "Unmatched read-only private dirty KiB",
            ],
            (
                [
                    NAMES[s],
                    f"{v['attempted']} / {v['stable']}",
                    v["scanner"].get("readable_nonempty_smaps", 0),
                    f"{v['matched_library_paths']} / {v['observed_library_paths']}",
                    v["sweep_seconds"],
                    sum(x["relro_dirty"] for x in data[s]["images"].values()),
                    sum(x["rw_dirty"] for x in data[s]["images"].values()),
                    v["unmatched_readonly_dirty_kib"],
                ]
                for s, v in cov.items()
            ),
        ),
        "The ELF join accepts the SHA-256 of the current mapped-library pathname against retained local bytes. A second pathname can use the same SHA-matched image when its device and inode match an unambiguous mapped object in the same sweep. The coverage ledger counts these joins. Unresolved paths are excluded. A match establishes the contents of the named file when hashed. The sweep and subsequent pathname scan are sequential. The final column counts read-only file VMA dirtiness for unmatched library paths and can include data outside RELRO. Attribution also excludes ambiguous VMAs. [Scanner and identity checks](evidence/attribute.py) · [Per-image per-state measurements](evidence/domains.json)",
        "## Workload checks",
        f"The long-idle sweep began {dur['idle_after_services_s']} s after the post-boot resident-service check. "
        f"The application run observed {r['concurrent_apps']} simultaneously resident candidates. The sweep began {r.get('app_settle_after_launch_reply_s')} s after the last selected launcher reply. The snapshot start-time checks verified {r.get('verified_app_pids_across_sweep')} selected processes across the sweep. Each attempted application and its outcome is listed below. "
        f"For playback the controller checked the video file against the host digest, required {r['decoder']} STREAMON from the media process and checked foreground focus. The sink EOS followed STREAMON by {dur['video_streamon_to_eos_s']:.3f} s. The final sweep began {dur['capture_after_player_close_s']} s after confirmed player and media-process closure. [Workload receipt](evidence/capture.json)",
        table(
            [
                "App attempt",
                "Category",
                "Launch uptime s",
                "Interval s",
                "Observation",
                "Normal close verified",
            ],
            (
                [
                    v["alias"],
                    v["category"],
                    v.get("launch_uptime_s"),
                    v["interval_from_previous_s"]
                    if v.get("interval_from_previous_s") is not None
                    else "—",
                    v["outcome"],
                    v["closed"] if v["closed"] is not None else "—",
                ]
                for v in r["app_attempts"]
            ),
        ),
        "## Reboot and release checks",
        table(
            ["Boot", "Changed ID", "Reconnect s", "Polls"],
            (
                [k, v["changed"], v["reconnect_seconds"], v["polls"]]
                for k, v in boots.items()
            ),
        ),
        f"The private log covers {r['verified_connections']} verified connections. The longest shell request was {r['max_shell_request_bytes']} bytes, including the command prefix. "
        f"After the final reboot the resident services were healthy. The configuration hashes matched for {r['config_units']} service roles, and their experimental overrides were absent. "
        f"The controller removed the video, verified its absence, confirmed ordinary UID {r['verified_uid']} and verified targeted disconnect. The two sessions occupied {r['session_seconds'] / 60:.1f} minutes in total. [Capture receipt](evidence/capture.json)",
    ]
    if all(
        v["unmatched_dirty_in_multimapper_objects_kib"] == 0
        and v["unmatched_objects_also_verified"] == 0
        for v in cov.values()
    ):
        text.insert(
            4,
            "Across the three sweeps, every unmatched object with read-only private dirty bytes was seen in just one process, using device and inode as the file identity. These objects contribute zero additional interprocess sharing to the measured population. [Object-level coverage checks](evidence/coverage.json)",
        )
    if discarded := r.get("discarded_four_app_capture"):
        failures = ", ".join(
            v["category"] for v in discarded["attempts"] if v["closed"] is False
        )
        text.insert(
            4,
            f"A four-app sweep was discarded because normal closure of the {failures} application could not be verified. The controller excluded that application and repeated the workload from a fresh boot. The discarded sweep contributes no pages to the bounds. [Discarded workload record](evidence/capture.json)",
        )
    if prior := r.get("discarded_app_protocol"):
        text.insert(
            4,
            f"The initial application attempt made {prior['attempts']} launch requests. The controller discarded that attempt before sampling because a foreground-focus check excluded successful launches. It closed the active applications, rebooted, verified the original service configuration and UID {prior['first_release_uid']}, and disconnected. A fresh boot used the PID returned by the launcher and checked each process across the sweep. The completed long-idle capture was retained. [Attempt record](evidence/capture.json)",
        )
    if r["app_condition_issue"]:
        text.insert(
            6,
            "**Application workload qualification** — "
            + r["app_condition_issue"].replace("_", " ")
            + ". The range uses only the qualified snapshots listed in the table.",
        )
    (REPORT / "tv_multistate_capture.md").write_text("\n\n".join(text) + "\n")


if __name__ == "__main__":
    domain_report(load("domains"))
    layout_report()
    capture_report()
