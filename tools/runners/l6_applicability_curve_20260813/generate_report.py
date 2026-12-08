#!/usr/bin/env python3
import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "board_results/l6_applicability_curve_20260813"
RUNS = list(csv.DictReader((RAW / "summary/runs.tsv").open(), delimiter="\t"))
CELLS = list(csv.DictReader((RAW / "summary/cells_median.tsv").open(), delimiter="\t"))
ORDER = [
    "pct25", "baseline", "pct75", "pct90", "size_small", "size_medium",
    "live1024", "live16384", "order_interleave", "x_medium90_large",
    "x_small90_large_interleave", "x_mixed75_large_interleave",
]
RUNS.sort(key=lambda r: (ORDER.index(r["cell"]), int(r["rep"])))
CELLS.sort(key=lambda r: ORDER.index(r["cell"]))
BY_CELL = {r["cell"]: r for r in CELLS}


def i(row, key):
    return int(float(row[key]))


def f(row, key, digits=2):
    return f"{float(row[key]):.{digits}f}"


def median_row(row):
    return (
        f"| {row['cell']} | {row['profile']} | {row['release_pct']}% / "
        f"{row['live_set']} / {row['release_order']} | "
        f"{f(row, 'released_payload_kb', 1)} / {f(row, 'theoretical_release_kb', 1)} | "
        f"{i(row, 'glibc_pd_pretrim_kb')} -> {i(row, 'glibc_pd_posttrim_kb')} | "
        f"{i(row, 'a_ceiling_kb')} | {f(row, 'reclaim_pct_of_pretrim')} / "
        f"{f(row, 'return_pct_of_payload')} | {f(row, 'theoretical_to_reclaimed_ratio', 3)} | "
        f"{i(row, 'mi_release_rest_delta_b')} / {i(row, 'mi_release_unsorted_delta_b')} | "
        f"{i(row, 'throughput_ops_s')} | {i(row, 'p99_ns')} | "
        f"{f(row, 'trim_elapsed_ms', 3)} | {i(row, 'posttrim_minflt')} / "
        f"{i(row, 'posttrim_majflt')} |"
    )


def curve_row(label, row):
    return (
        f"| {label} | {i(row, 'a_ceiling_kb')} | "
        f"{f(row, 'reclaim_pct_of_pretrim')} | {f(row, 'return_pct_of_payload')} | "
        f"{f(row, 'trim_elapsed_ms', 3)} | {i(row, 'posttrim_minflt')} / "
        f"{i(row, 'posttrim_majflt')} |"
    )


lines = []
add = lines.append
add("# L6 Quantitative profiling of conditions of action (controlled scanning))")
add("")
add("Status:**Freezing matrix completed,36/36 Effective secondary operation**")
add("")
add("Date recorded:2026-08-13;Board time is KST(`+0900`).")
add("")
add("Original evidence root:`board_results/l6_applicability_curve_20260813/`.This report records only facts and derivatives and does not make any online decisions.")
add("")
add("## 1. Identity gate and co-variant")
add("")
add("Three-way identity door.:")
add("")
add("```text")
add("IDENTITY_OK")
add("Linux localhost 6.12.80-arm-rpi4-v7l ... armv7l GNU/Linux")
add('PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"')
add("BUILD_ID=<TEST_IMAGE_B>")
add("glibc-2.40-2.8.armv7l")
add("```")
add("")
add("| Concord Variables | measured |")
add("|---|---|")
add("| MemTotal / Initial MemAvailable | 3,976,480 / 3,398,912 kB |")
add("| CPU | `0-3` online,Quints governor Both. `performance` |")
add("| zram/swap | `/dev/zram0` 1,590,588 kB,Initial Used=0 |")
add("| overcommit / THP | `vm.overcommit_memory=0`;THP Path does not exist |")
add("| Graphical Environment | display-manager PID 2600,active/running,`NRestarts=3050`;`/run/wayland-0` Existence |")
add("| UI Health anchor. | AppUIB PID 21210;AppUIA PID 23862 |")
add("")
add("Matrix Start/End of period MemAvailable is 3,372,708 / 3,387,184 kB;36 Minimum value before run-off is "
    f"{min(i(r, 'memavailable_pre_kb') for r in RUNS):,} kB。")
add("")
add("## 2. Tools, smoke & Freezing Matrix")
add("")
add("`alloc_bench.armv7l` SHA-256 is `b33d727b1550924d623522f3eeb4c2d188ab3548edd5d593086b434663cb98f6`;")
add("Extension host Authentication remains selftest `PASS=12 FAIL=0`.Extensions `--release-order`, Phase four. malloc_info, ")
add("trim before and after glibc-heap PD, trim Time-consuming with post-trim fault Count;schema Still `alloc_bench_v1_1`.")
add("")
add("On the plate. smoke Command is used `mixed`, 4 Thread, duration 5 s, idle 5 s, release 50%, high, trim.Result:")
add("")
add("```text")
add("EXIT=0; schema=alloc_bench_v1_1; idle_trim_ret=1")
add("glibc_heap_pd_kb_pretrim/posttrim/postrefault=108168/58260/59312")
add("released_bytes=44496896; trim_elapsed_ms=11.159797")
add("throughput_ops_per_s=2033431.917; p99_ns=1235")
add("```")
add("")
add("Freeze uniform parameters unchanged:")
add("")
add("```text")
add("--threads 4 --seed 20260813 --warmup 5 --duration 20 --idle 15")
add("--idle-trim --post-trim-ops-per-thread 4096")
add("```")
add("")
add("Matrix as 12 Grill x 3 wheel;no down live-set, No running, no order. 5 s.")
add("")
add("## 3. 36 Summary of the secondary operations")
add("")
add("`pre/post PD`, `A`, MemAvailable, payload Both. KiB;rest/unsorted delta is byte.")
add("Recovery rate=`A/pretrim glibc PD`;Rate of restitution=`A/Actual release payload`.The rate of restitution can be exceeded 100%,Because... PD The drop still includes")
add("chunk/Page Alignment, allocator Metadata and intra- and inter-classical payload ..of the dirty pages, which are not the same as the applied pages. payload Stay with me..")
add("")
add("| Grill | rep | MemAvail pre | payload | pre/post PD | A | Recovery rate% | Rate of restitution% | rest delta | unsorted delta | ops/s | p99 ns | trim ms | min/maj faults |")
add("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for r in RUNS:
    add(
        f"| {r['cell']} | {r['rep']} | {i(r, 'memavailable_pre_kb')} | "
        f"{f(r, 'released_payload_kb', 1)} | {i(r, 'glibc_pd_pretrim_kb')}/{i(r, 'glibc_pd_posttrim_kb')} | "
        f"{i(r, 'a_ceiling_kb')} | {f(r, 'reclaim_pct_of_pretrim')} | "
        f"{f(r, 'return_pct_of_payload')} | {i(r, 'mi_release_rest_delta_b')} | "
        f"{i(r, 'mi_release_unsorted_delta_b')} | {i(r, 'throughput_ops_s')} | "
        f"{i(r, 'p99_ns')} | {f(r, 'trim_elapsed_ms', 3)} | "
        f"{i(r, 'posttrim_minflt')}/{i(r, 'posttrim_majflt')} |"
    )
add("")
add("## 4. Median and M7")
add("")
add("`payload/theory` For practical/Theory Releases KiB;` Theory/A` For theory. payload Divide by Actual PD reclaimed bytes.")
add("")
add("| Grill | profile | release/live/order | payload/theory | pre->post PD | A | reclaim/Restitution% | Theory/A | rest/unsorted delta B | ops/s | p99 | trim ms | min/maj |")
add("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for r in CELLS:
    add(median_row(r))
add("")
add("Phase four. malloc_info Middle as below, with the unit `fast/rest/unsorted` byte;arena is `measure/release/posttrim/idle`:")
add("")
add("| Grill | measure F/R/U | release F/R/U | posttrim F/R/U | idle F/R/U | arenas |")
add("|---|---:|---:|---:|---:|---:|")
for r in CELLS:
    tri = lambda phase: "/".join(str(i(r, f"mi_{phase}_{x}_b")) for x in ("fast", "rest", "unsorted"))
    arenas = "/".join(str(i(r, f"arena_{x}")) for x in ("measure", "release", "posttrim", "idle"))
    add(f"| {r['cell']} | {tri('measure')} | {tri('release')} | {tri('posttrim')} | {tri('idle')} | {arenas} |")
add("")
add("12/12 - Yeah. release rest and unsorted Both positive growth and 12/12 It’s... `trim_ret=1`;Each arena The median is in four stages. 5.")
add("")
add("## 5. Four Curves")
add("")
add("Here’s all of them. n=3 median. Except for the table header variable, the remaining condition is fixed to baseline.")
add("")
add("### 5.1 Release rate")
add("")
add("| release | A KiB | Recovery rate% | Rate of restitution% | trim ms | min/maj |")
add("|---:|---:|---:|---:|---:|---:|")
for name, label in (("pct25", "25%"), ("baseline", "50%"), ("pct75", "75%"), ("pct90", "90%")):
    add(curve_row(label, BY_CELL[name]))
add("")
add("### 5.2 Size Distribution")
add("")
add("| Dimensions | A KiB | Recovery rate% | Rate of restitution% | trim ms | min/maj |")
add("|---|---:|---:|---:|---:|---:|")
for name, label in (("size_small", "small 16-256 B"), ("baseline", "mixed 16 B-64 KiB"), ("size_medium", "medium 1-16 KiB")):
    add(curve_row(label, BY_CELL[name]))
add("")
add("### 5.3 live-set")
add("")
add("| Object/Thread | A KiB | Recovery rate% | Rate of restitution% | trim ms | min/maj |")
add("|---:|---:|---:|---:|---:|---:|")
for name, label in (("live1024", "1024"), ("baseline", "4096"), ("live16384", "16384")):
    add(curve_row(label, BY_CELL[name]))
add("")
add("### 5.4 Order of release")
add("")
add("| order | A KiB | Recovery rate% | Rate of restitution% | trim ms | min/maj |")
add("|---|---:|---:|---:|---:|---:|")
for name, label in (("baseline", "high"), ("order_interleave", "interleave")):
    add(curve_row(label, BY_CELL[name]))
add("")
add("## 6. Tested and real target location")
add("")
add("This is the right watch. 12 Checklist of a live site, not plugged in to an undetected combination, and not pushed to any application.")
add("")
add("| Distribute Images | Stack/live Size | Release rate/Order | Recovery rate range | Repossession rate ranges |")
add("|---|---|---|---:|---:|")
add("| small 16-256 B | 4096/Thread | 50% high | 27.91% | 60.88% |")
add("| small 16-256 B | 16384/Thread | 90% interleave | 67.59% | 66.61% |")
add("| mixed | 4096/Thread | 25-90% high | 29.77-88.47% | 110.82-133.65% |")
add("| mixed | 1024-16384/Thread | 50% high | 40.88-52.30% | 100.50-143.12% |")
add("| mixed | 4096/Thread | 50% high/interleave | 40.58-53.55% | 89.84-115.97% |")
add("| mixed | 16384/Thread | 75% interleave | 74.87% | 86.51% |")
add("| medium 1-16 KiB | 4096/Thread | 50% high | 50.60% | 109.01% |")
add("| medium 1-16 KiB | 16384/Thread | 90% high | 89.06% | 102.40% |")
add("")
add("Media decoded release phase history as 48.52-49.37%(8 Total roads 10.902 MiB).The nearest single factor point for the value in this curve is")
add("medium-only / 4096 / 50% / high It’s... 50.60%,Difference 1.23-2.08 Percentage;baseline mixed is 53.55%.")
add("This is a numerical location, and it doesn’t prove that the media decoded is equally large..AppUIB/AppUIA No historical action has been confirmed in three rounds. M7,")
add("Corresponds to ”no confirmed batch release” on this scanning axis, no 25% grid; therefore this curve does not give them nominal recovery rates.")
add("")
add("## 7. Failure, restriction and recovery")
add("")
add("1. 36/36 Exit code is 0,stderr Full empty; no failure, back-up, downscale or parameter deviation.")
add("2. Matrixs and Back dmesg Total 654 Line by line, same, incremental. 0;No, I’m not. LMK/OOM/fatal Events.")
add("3. fault yes post-trim Fixed 4096 ops/cumulative increment of the process after the thread; all majflt=0.It’s not a single request for delay..")
add("4. profile It’s synthetic distribution. Curves cover frozen. 12 dots;crossing grids are not sufficient to fit complete multivariant models.")
add("5. Final cleanup confirmed. `/root/l6_curve` and related `/tmp` File does not exist, no alloc_bench Residues;display-manager PID 2600, ")
add("   `NRestarts=3050`,AppUIB/AppUIA PID 21210/23862 Keep All Runs.")
add("")
add("## 8. Historical blocking record (retain))")
add("")
add("When implemented earlier on the same day, `.26` Yeah. ICMP, SSH, sdb None available;online `.25` Measured Raspberry Pi 5/aarch64,")
add("As the architecture door was not used as an alternative target, it was completed at the time 0/36,Freeze matrix only and keep host selftest.Restore Board to armv7l RPI4 after,")
add("The identity door is being re-enforced in the present report, smoke And all of it. 36 wheel;no reuse aarch64 or host Data. Historical channel evidence is still in place `stage0/`.")
add("")
add("## 9. Original list of documents")
add("")
add("- Identity and Concordant Variables:`board_results/l6_applicability_curve_20260813/stage1/shared_environment.txt`")
add("- Freeze Input:`matrix.tsv`, `medium_1k_16k.hist`")
add("- smoke:`smoke/` And pull back the copy. `runs/smoke/`")
add("- 36 Original wheel JSON/XML/Command/Memory/zram/dmesg:`runs/matrix/<cell>/rep<N>/`")
add("- Summary:`summary/runs.tsv`, `summary/cells_median.tsv`")
add("- Internal evidence of the matrix and pre- and post-matrix:`runs/matrix/dmesg_before.txt`, `dmesg_after.txt`, `dmesg_delta.txt`")
add("- Final cleanup:`final/l6_combined_cleanup_evidence.txt`, `final/l6_final_verify_exact.txt`")
add("- History has blocked and host Authentication:`stage0/`, `host_validation/`")

(ROOT / "docs/l6_applicability_curve.md").write_text("\n".join(lines) + "\n")
