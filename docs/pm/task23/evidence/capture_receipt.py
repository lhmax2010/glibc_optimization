"""Publish only verified workload conditions and cleanup checks from the private log."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = Path("temp/private/task23/board")


def load(name):
    return json.loads((RAW / name).read_text())


def main():
    state = load("receipt.json")
    calls = [json.loads(line) for line in (RAW / "commands.jsonl").open()]
    requests = [v["args"] for v in calls if "args" in v and v["args"][2:3] == ["shell"]]
    maximum = max(len(args[-1].encode()) + 6 for args in requests)
    boots = {}
    for name in (
        "long-idle",
        "initial-multi-app",
        "intermediate-restoration",
        "multi-app",
        "multi-app-repeat",
        "post-playback",
        "restoration",
    ):
        if name not in state["boots"]:
            continue
        row = state["boots"][name]
        new = row.get("new_boot")
        boots[name] = dict(
            changed=bool(new and new != row.get("previous_boot")),
            reconnect_seconds=row.get("reconnect_seconds"),
            polls=row.get("polls"),
        )
    attempts = load("app-attempts.json") if (RAW / "app-attempts.json").exists() else []
    apps = [
        dict(
            alias=f"A{i:02}",
            category=r["family"],
            launch_uptime_s=r.get("uptime"),
            interval_from_previous_s=round(
                r["host_launch"] - attempts[i - 2]["host_launch"], 2
            )
            if i > 1
            else None,
            outcome=r.get("outcome", "pending"),
            closed=r.get("closed"),
        )
        for i, r in enumerate(attempts, 1)
    ]
    start = state["start"]
    verified_configs = state.get("configuration_verified", False)
    verified_configs = verified_configs and load("config-before.json") == load(
        "config-after.json"
    )
    capture = state["captures"]

    def elapsed(phase, anchor):
        if phase in capture and anchor in state:
            return round(capture[phase]["uptime_s"] - state[anchor], 2)

    result = dict(
        device="TV-C",
        verified_connections=sum(bool(v.get("identity_verified")) for v in calls),
        hardware_identifiers=2,
        shell_request_limit=448,
        max_shell_request_bytes=maximum,
        boots=boots,
        durations=dict(
            idle_after_services_s=elapsed("long-idle", "idle_start"),
            video_streamon_to_eos_s=state.get("play_duration"),
            capture_after_player_close_s=elapsed("post-playback", "closed_uptime"),
        ),
        decoder=state.get("decoder"),
        matched_media_pid=state.get("pid_matched", False),
        video_digest_matched=state.get("clip_verified", False),
        app_attempts=apps,
        concurrent_apps=state.get("observed_apps"),
        app_condition_issue=state.get("multi_app_issue"),
        earlier_app_capture_discarded=(RAW / "discarded-multi-app.json").is_file(),
        acquired=list(capture),
        healthy=state.get("services_healthy", False),
        config_hashes_equal=verified_configs,
        config_units=len(load("config-before.json")) if verified_configs else 0,
        clip_removed=state.get("clip_removed", False),
        verified_uid=state.get("uid"),
        targeted_disconnect=state.get("disconnected", False),
        session_seconds=round(state["end"] - start, 2) if state.get("end") else None,
    )
    if "multi-app" in capture and not state.get("multi_app_issue"):
        from domains import metadata

        residents = metadata(RAW / "multi-app")
        selected = [
            v for v in attempts if v.get("outcome") == "running" and v.get("closed")
        ]
        stable = sum(
            residents.get(str(v["pid"]), {}).get("start") == v["start"]
            for v in selected
        )
        result["verified_app_pids_across_sweep"] = stable
        result["four_normal_closes"] = (
            len(selected) == len({v["pid"] for v in selected}) == stable == 4
        )
        result["app_settle_after_launch_reply_s"] = round(
            capture["multi-app"]["uptime_s"] - max(v["uptime"] for v in selected), 2
        )
    if (RAW / "discarded-multi-app.json").exists():
        discarded = load("discarded-multi-app.json")
        result["discarded_four_app_capture"] = dict(
            reason=discarded["reason"],
            attempts=[
                dict(
                    category=v["family"],
                    outcome=v.get("outcome"),
                    closed=v.get("closed"),
                )
                for v in discarded["attempts"]
            ],
            counted=False,
        )
    first_attempts = RAW / "initial-app-attempts.json"
    if first_attempts.exists():
        previous = load(first_attempts.name)
        first = load("initial-session.json")
        next_connection = next(
            v["time"]
            for v in calls
            if v["time"] >= first["end"] and v.get("args", [None])[0] == "connect"
        )
        spans = [first["end"] - first["start"], state["end"] - next_connection]
        result["session_spans_s"] = [round(span, 2) for span in spans]
        result["elapsed_including_gap_s"] = result["session_seconds"]
        result["session_seconds"] = round(sum(spans), 2)
        result["discarded_app_protocol"] = dict(
            reason="Foreground focus was an extra condition. The accepted protocol uses the launcher's successful PID and verifies its continued residence.",
            attempts=len(previous),
            outcomes=[
                dict(category=v["family"], outcome=v.get("outcome", "pending"))
                for v in previous
            ],
            snapshots_scored=0,
            first_release_uid=first["uid"],
            first_disconnect=first["disconnected"],
            first_release_config_verified=first["configuration_verified"],
        )
    if maximum > 448:
        raise ValueError("request limit exceeded")
    if not (result["targeted_disconnect"] and result["verified_uid"] == 5001):
        raise ValueError("cleanup evidence incomplete")
    (HERE / "capture.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
