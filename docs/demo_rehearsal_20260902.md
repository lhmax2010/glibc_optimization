> Public archive note: application/process names are aliases. Host-side paths are
> sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is
> intentionally public for reproducibility.

# Demo Rehearsal and Demonstration Board Health Audit

- Date: 2026-09-02
- Presentation board: `<TEST_BOARD_IP>:26101` (SDB)
- Presentation portal: [`demo_package_20260902.md`](demo_package_20260902.md)
- Baseline: [`board_baseline_llvm_image_20260831.md`](board_baseline_llvm_image_20260831.md)
- Executable Audit: [`tools/runners/demo_rehearsal_20260902/`](../tools/runners/demo_rehearsal_20260902/)
- Rounded boundary: L 1 for initial rehearsal and health audit read-only; accurate residual clean-up added after PM award
  S 4 / gst full volume L 2 repeats. All writing is limited to specified work catalogues and assignable archives, unloaded packages, not restarted.

## 1.

1. ** Group 4 L 1 demonstrates all on-site implementation after the current document has been amended.** Standard Output and Recurrence Guide for A, C and D
   Freezing original text by character; two `cmp` and D three `cmp` were silently successful. Found and directly corrected
   Two documents do not deal with specification or conclusion figures: for " last two lines" read "last three lines" for "A"; and "C" to reproduce
   The guide already requires matching two rows of output with 4 kB.
2. ** The Board ID and the environment portal are passed.** The core contains `rpi4`, with a strict structure of `armv7l`, `BUILD_ID`, glibc
   And `MemTotal` is consistent with 2026-08-31 baseline.
3. ** Residual clean-up decision has been executed and closed.** Two S 4 livedump first pulls back to local and validate SHA
   and internal metadata, which are then deleted by precise path; empty `/opt/usr/glibc_memopt` is deleted by `rmdir`.
   None of the last three targets was deleted, and the status-monitor archive count was changed from `2` to `0`.
4. **L 2 "Fake HQ" complete.** In `HEAD=1ebbf03` 's brand-new cline, only repeat
   Guides and links to execute S 4 10 and gst 6 complete matrix; both complete validation,
   JSON parsing, cleaning and restoring.
5. ** numeric acceptances and health checks must be separated.** The anchor of S 4, group B, three, repeat medium, payload,
   Page alignment, defaults, zram and OOM/LMK; additional bytes audit only `10/12`
   The cycle is the same as the release, confirming that it is the same as ted that does not guarantee that the volume will be repeated by word. Two more are clearly attributable to the current cycle
   `alloc_bench`  stability-monitor Call the police, so... S 4  The new health door is a hard failure.. gst
   The stability-monitor is `0`, the door passes.
6. **stability-monitor v 1 The current round rules have been frozen.** Pre- and post-record warning counts per round are added as a result;
   Under the current wheel v 1, only the new PDID/binary police, which can be attributed to our side, constitute a hard failure, and the others are reported as they are.
7. **Trim time extension specification has closed down.** Release point trim (group B and gst) single times
   `<5 ms`; A group anchor trim is a separate column of `<20 ms` and is not a hook cost figure.
8. **stability-monitor v 1/ v 2.** When the round pre-recorded conclusion of v 1 is still
   `HARD FAIL`, do not write back; v 2 matches the reasons, windows, and homeer to the upper quantitative S4A group
   `cpu.relative` livedump Application of known-alert waiter, filed and cleared, passed `EXPECTED`;
   Only the reason for the trigger and the window are confirmed and not proven by the root cause.

## 2. Host L 1 Full rehearsal

### 2.1 Clean code condition

Create a new non-working area line from `origin`, confirm `HEAD=3e9cbd3` and `git status --short` is empty; all
Recalculate output to a temporary directory outside of the cline. The table is time-consuming only for presentation organization and does not enter any performance or mechanism conclusion.

|Group|Results executed by document|Standard output verification|`cmp` Verify|View Wall clocks|award|
|---|---|---|---|---:|---|
|A. ServiceA. Correlation chain|Both orders `RC=0`|Consistent with full output-by-characterization of the frozen guide|Not applicable| `0.087 s` |Adopted; last two rows of text amended to read last three rows|
|B. Census|Analyzer `RC=0`|Document unfreeze analyser stdout, do not use byte door|2/2 Silent, `RC=0`| `0.080 s` |It's through.|
|C. S 4 Door-controlled evidence|Original command `RC=0`, but only the output 6 line; the current amended command `RC=0` and the output of 8 line|Amended to match the original text-by-characterization of the guide|Not applicable|old `0.024 s`; amended `0.024 s`|Original blockage closed|
| D · gst cycle replay |Analyzer `RC=0`|Aligns to the two rows of the guide frozen by character|3/3 Silent, `RC=0`| `0.041 s` |It's through.|

There was one time before the official timer that the outer capture script was not re-declared in the new shell `OUT` and the analyser was not activated; this is a rehearsal
Encapsulation error, not a warehouse command, failed. The presentation day check places the initialization of a line, `cd` and `OUT` in the same shell.

### 2.2 Approximate Original by Group

A complete setout:

```text
ServiceA
R1 P-V=9796kB zorig=0B zused=0kB minflt_rise=10652 majflt_fall=0
R2 P-V=6244kB zorig=0B zused=0kB minflt_rise=9436 majflt_fall=0
R3 P-V=8620kB zorig=0B zused=0kB minflt_rise=1238 majflt_fall=0
R4 P-V=6676kB zorig=0B zused=0kB minflt_rise=959 majflt_fall=0
R5 P-V=4032kB zorig=0B zused=0kB minflt_rise=1082 majflt_fall=0
R6 P-V=6180kB zorig=-262144B zused=-256kB minflt_rise=857 majflt_fall=0
R7 P-V=4332kB zorig=0B zused=0kB minflt_rise=9615 majflt_fall=0
R8 P-V=5792kB zorig=0B zused=0kB minflt_rise=5477 majflt_fall=0
median_P-V_kB 6212.0
zram_total -262144 -256
missing_rows 0 pid_changes {'ChannelLoader': 0, 'ServiceA': 0, 'ServiceB': 0, 'WebRuntime': 0}
ServiceA majflt=167->167 delta=0
```

B group analyser print an additional row summary; the line is not a freezer, and the official door is still two public derived TSVs
`cmp` silent success:

```text
{"cyclic_min_over_tail": true, "plateau_min_over_tail": false, "plateau_targets": 10, "release_ratio_min_over_tail": false, "release_targets": 10}
```

complete of C group revisions stdout:

```text
A anchors: mixed=51.074077% medium-only=50.387886%
B reclaim/released range=80.175875-85.453954%
mixed trim_ms_median=1.233269 next_minflt_extra=+1351
medium-only trim_ms_median=1.218361 next_minflt_extra=+1465
released_payload_bytes: mixed=5742256,6566672 medium-only=6288384,6293504
reclaimed_4k_aligned=12/12
majflt_all_zero=true
zram_deltas=0,0,0 dmesg_increment=0 oom_lmk=0
```

D complete stdout:

```text
replayed cells=6 cycles=306 primary=300
delta_p99_ms=6.228611 none_dispersion_ms=6.784167 visible=false
```

The above figures are from established public inputs; the source of the recalculation and the command are still used
[`HQ Recurring guidelines L1`](demo_reproduction_guide_20260901.md#l1-servicea) is the standard.

## 3. Standard identity and environmental portal

All commands are shown from a remote angle by `RC=0` and the corresponding `DONE_*`. Original text:

```text
$ sdb -s <TEST_BOARD_IP>:26101 shell 'uname -r; ...'
6.12.80-arm-rpi4-v7l
RC=0
DONE_UNAME_R

$ sdb -s <TEST_BOARD_IP>:26101 shell 'uname -m; ...'
armv7l
RC=0
DONE_UNAME_M

$ sdb -s <TEST_BOARD_IP>:26101 shell 'cat /etc/os-release; ...'
NAME=Tizen
VERSION="11.0.0 (Tizen11.0/Unified)"
ID=tizen
VERSION_ID=11.0.0
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
ANSI_COLOR="0;36"
CPE_NAME="cpe:/o:tizen:tizen:11.0.0"
BUILD_ID=tizen-unified-toolchain_20260814.092727_tizen-headed-armv7l
RC=0
DONE_OS_RELEASE

$ sdb -s <TEST_BOARD_IP>:26101 shell 'rpm -q glibc; ...'
glibc-2.40-1.6.armv7l
RC=0
DONE_GLIBC

$ sdb -s <TEST_BOARD_IP>:26101 shell 'grep "^MemTotal:" /proc/meminfo; ...'
MemTotal:        8117408 kB
RC=0
DONE_MEMTOTAL
```

Five passed with [New LLVM Mirror baseline](board_baseline_llvm_image_20260831.md)
Consistently, access to health-only audits is allowed.

## 4. Health audit

### 4.1 Verify

|Verify Entry|Current original language/summary of evidence|Comparison with baseline or no residue standards|Decision|
|---|---|---|---|
|Project Work Directory|`/opt/usr/glibc_memopt` exists, `drwxrwxrwx`, no entry in directory|Each round of reports requests the deletion of a specific cycle directory; the fixed parent directory is still in place|There's still a copy of our empty catalogue.|
|Top floor and candidate Hash.|`/tmp`, `/home`, `/opt/usr` top floor and project directory scanned without our file by toolname, media/TSV/JSON/XML/hist/script; `RC=0/DONE_CANDIDATE_HASH_AUDIT`|No round binary, media, result or script|It's through.|
|Process|No `alloc_bench`, `gst_loop_decode`, sampler or round runner in complete `ps -ef`|No test process|It's through.|
| governor |cpu 0 – cpu 3 are both `schedutil`|Consistency with S 4 /gst withdrawal from discipline|It's through.|
| zram / swap | `mm_stat = 4096 74 4096 0 4096 0 0 0 0`. `/dev/zram0` Used `0` |Consistency with [08-31 baseline](board_baseline_llvm_image_20260831.md)|It's through.|
|Memory Still|`MemAvailable: 6897324 kB`, zram not used|There's no pressure for exchange, and it's in a reasonable still space.|It's through.|
|Change of package|`rpm -qa --last` The latest batch is still 2026-08-15 mirror installation|No new package after 08-31, matching the round zero installation declaration|It's through.|
|Disk|`/` is available for `1832374272 B` (`1.8G`); `/opt/usr` is available for `118190792704 B` (`111G`)|Root partition by bytes equals [gst Capacity door](gst_trim_cost_20260901.md), mount occupancy level in line with baseline|It's through.|
| crash/coredump |General dump/temp/coredump Directory is empty. livedump Yes.  2  individual S 4   `alloc_bench`  Quickshot|Not sufficient for “no cycling product”|There's something on our side.|
|Current kernel incident|Event level grep: `EVENT_MATCH_RC=1`; no test hit|No OOM/LMK/segfault; system development text only|It's through.|

The key is to read only the original language:

```text
WORK_ROOT=/opt/usr/glibc_memopt
drwxrwxrwx 2 0 0 3488 Sep  1 23:57 /opt/usr/glibc_memopt
RC=0
DONE_WORK_ROOT_AUDIT

/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor=schedutil
/sys/devices/system/cpu/cpu1/cpufreq/scaling_governor=schedutil
/sys/devices/system/cpu/cpu2/cpufreq/scaling_governor=schedutil
/sys/devices/system/cpu/cpu3/cpufreq/scaling_governor=schedutil
RC=0
DONE_GOVERNOR_AUDIT

4096 74 4096 0 4096 0 0 0 0
RC=0
DONE_ZRAM_MM_STAT_AUDIT

Filename      Type       Size     Used Priority
/dev/zram0    partition  3246960  0    0
RC=0
DONE_SWAPS_AUDIT

DMESG_RC=0
EVENT_MATCH_RC=1
RC=0
DONE_DMESG_EVENT_AUDIT
```

### 4.2 List of our Residual Disposals

|Accurate target|Evidence of attribution|Recommended disposal|Status of current cycle|
|---|---|---|---|
| `/opt/usr/glibc_memopt` |Fixed project working root; inside empty; mtime at gst after completion|After two livedump disposals, delete with the exact `rmdir`|`RC=0/DONE_ADJUDICATED_RESIDUAL_CLEANUP`; no second review|
| `/opt/usr/share/crash/livedump/alloc_bench.armv7l_31200_20260901172715.zip` |`info.json` 's executeable path points to S 4 work directory; size `359978 B`; SHA-256 `0a5a8780c0edb2427795330123fe6715b5157933c738a32b0ebe09168799cfa0`|Archiving first, then deleting by precise filename.|host archive SHA matches; does not exist after deletion|
| `/opt/usr/share/crash/livedump/alloc_bench.armv7l_31971_20260901172754.zip` |Ibid.; size `361579 B`; SHA-256 `fd7a56db8385f4066e7181f0970bf5d100c125d6145e42f08a959ca51bb0661e`|Archiving first, then deleting by precise filename.|host archive SHA matches; does not exist after deletion|

`dump_reason` of two compressed packages reports `cpu.relative` real values `3.8203134021870864` and
`3.8165405446011791` exceeding allowed value `3.7999999999999998`; calling in
`usleep` / `nanosleep`. These are live snapshots generated by status-monitor, not still alive;
However, it should be removed as a round. The following precise ranges were actually implemented after PM approval and no wildcards were used:

```sh
export SDB_SERIAL='<TEST_BOARD_IP>:26101'
sdb -s "$SDB_SERIAL" shell '
f1=/opt/usr/share/crash/livedump/alloc_bench.armv7l_31200_20260901172715.zip
f2=/opt/usr/share/crash/livedump/alloc_bench.armv7l_31971_20260901172754.zip
test "$(sha256sum "$f1" | awk "{print \$1}")" = 0a5a8780c0edb2427795330123fe6715b5157933c738a32b0ebe09168799cfa0 &&
test "$(sha256sum "$f2" | awk "{print \$1}")" = fd7a56db8385f4066e7181f0970bf5d100c125d6145e42f08a959ca51bb0661e &&
rm -f "$f1" "$f2"
rc=$?
echo RC=$rc
if [ $rc -eq 0 ]; then echo DONE_APPROVED_LIVEDUMP_CLEANUP; else echo FAIL_APPROVED_LIVEDUMP_CLEANUP; fi'
sdb -s "$SDB_SERIAL" shell '
rmdir /opt/usr/glibc_memopt
rc=$?
echo RC=$rc
if [ $rc -eq 0 ]; then echo DONE_APPROVED_WORKROOT_CLEANUP; else echo FAIL_APPROVED_WORKROOT_CLEANUP; fi'
sdb -s "$SDB_SERIAL" shell '
test ! -e /opt/usr/glibc_memopt &&
test ! -e /opt/usr/share/crash/livedump/alloc_bench.armv7l_31200_20260901172715.zip &&
test ! -e /opt/usr/share/crash/livedump/alloc_bench.armv7l_31971_20260901172754.zip
rc=$?
echo RC=$rc
if [ $rc -eq 0 ]; then echo DONE_APPROVED_CLEANUP_RECHECK; else echo FAIL_APPROVED_CLEANUP_RECHECK; fi'
```

The second review, which was originally intended as a three-pronged review, was `ABSENT`, `STABILITY_MONITOR_FILE_COUNT=0`,
`RC=0/DONE_POST_CLEANUP_VERIFY`. Complete ZIP, `dump_reason`, `info.json` and Raback Hash
Local `board_results/demo_rehearsal_20260902/residual_cleanup_20260902/`.

#### Compare with S 4 official cell timeline

- PD `31200` filing name time `17:27:15`, mtime `17:27:20.179999635 +0900`, landed
  `A/mixed/rep1`'s `17:27:07.575874569–17:27:48.610417285 +0900` official window.
- PD `31971` filing name time `17:27:54`, mtime `17:27:59.839999612 +0900`, landed
  `A/medium-only/rep1`'s `17:27:48.648846785–17:28:29.684120242 +0900` official window.
- Both `info.json`'s executeable path points to the official S 4 binary, and PID is matched to the equivalent
  XML file names are identical; therefore, both " fall into the formal grid window " and " attributable to our load " are established.

Both bench/sampler exit `0`, each retain `41` sample 1 s, JSON/XML resolution and controller
`DONE_A_*` was successful and there is no evidence that Livedump rewrites the stack or results in missing data.
snapshot remains external interference in the official window and the available evidence does not prove "absolute" against movement control and system loads
Zero impact. Therefore, the recovery rate for group A has been released as a deconstructable, internally communicable anchor, with attachments
Status-monitor jamming alarm; it is not described as “provenly unaffected”.

### 4.3 non-our observations list

|Observation|Basis of attribution|Processing|
|---|---|---|
| `/tmp/505_stack`, `/tmp/505_status`, `/tmp/505_wchan` |uid/gid, PID corresponds to system copositor; neither name nor SHA match any published tools or assets|Not on our side, just report, don't move.|
| `/var/crash/minicoredumper`, `/var/lib/systemd/coredump` |Mirror System Directory, currently empty, earlier than a round of experiments|Not on our side, just report, don't move.|
|`oom_control is deprecated`, `oom_adj is deprecated` of dmesg|Discard hints for interfaces only; strict event mode zero hits|Non-OOM events, only reported, no movement|

Unidentified documents have not been deleted because they appear to be suspicious; only file names, Hashi or internal executable path
This item is not on our list until it is closed.

## 5. Blockage and disposal

|Item|Type|Disposal|Current Status|
|---|---|---|---|
|Group description for last two rows, actually three summary lines|Document pen error|Replace the last three lines with the following:|Closed|
|Group C command less printing payload pairs with 4 kB, which does not match the 8 line of the guide frozen|Missing items in document, not data/specifications|Reuse guide complete with the existing calculator entered and run again in a clean line|Closed|
|Two S 4 livedump and empty root are still on board.|Detachment on the demonstration panel.|Archiving, checking, then removing from the exact list and auditing it again.|** Closed**|
|Status-monitor included in the health portal|Decision-making on new specifications|Freezing as " Count Back and Back + Add As " ; only our PID/ binary new alarm failed|** Closed**|
|Unable to retrieve ARM ELF/media from the public warehouse in a brand-new line|External prefix|This time the SHA archive has been tested locally as the minimum assumption for "internal product delivery " ; the guidance has specified the need for PM/deliverer to pre-send the product package or sysroot|** External dependence, documented**|
|`<5 ms` does not specify the applicable group, which literally causes a major release anchor in group A.|Specification related to acceptance and inspection|PM award is release point trim (group B + gst) single time `<5 ms`; group A anchor line `<20 ms` is not a hook price|** Closed**|
|L 2 will leave empty working roots after removing the subdirectories by rotation|Guidance to clear leaks|S 4 /gst cleanup section is completed by `rmdir /opt/usr/glibc_memopt` and no review exists|** Closed**|

## 6. Presentation Day Order Checklist

The total estimated time is about ** 10 – 15 minute**, depending mainly on the recovery of SDB after the controlled restart; four groups of L 1 are of a sept level.
§ The historical residues of 4.2 have been cleared and reviewed in accordance with the PM decision.
If the review is not approved on that day, it will be done only by host L 1, and will not be marked as “sanitary approved”.

### 6.1 Host and version door

```sh
export REPO=/path/to/glibc_optimization
cd "$REPO"
git fetch origin main
git checkout main
git pull --ff-only origin main
git status --short
git rev-parse HEAD
python3 --version
export OUT
OUT=$(mktemp -d /tmp/glibc-memopt-demo.XXXXXX)
```

: `git status --short` silent; `HEAD` is a plain of PM specified presentations submitted or subsequently approved.

### 6.2 Controlled restart and re-constructed

```sh
export SDB_SERIAL='<TEST_BOARD_IP>:26101'
sdb connect '<TEST_BOARD_IP>'
sdb -s "$SDB_SERIAL" shell 'date; uptime; rc=$?; echo RC=$rc; if [ $rc -eq 0 ]; then echo DONE_PRE_REBOOT; else echo FAIL_PRE_REBOOT; fi'
sdb -s "$SDB_SERIAL" shell 'reboot'
while ! sdb connect '<TEST_BOARD_IP>' 2>&1 | tee /tmp/demo-board-connect.txt | grep -Eq 'connected|already'; do
  sleep 2
done
sdb devices
```

Restart will cause a short break to the SDB, which is the expected behaviour. If the device sequence does not match the scheduled presentation board, stop, no IP
Instead of the identity door.

### 6.3 Identity Gate and Core Health Review

```sh
mkdir -p board_results/demo_rehearsal_20260902/demo_day
sh tools/runners/demo_rehearsal_20260902/read_only_board_audit.sh \
  board_results/demo_rehearsal_20260902/demo_day
grep -Fx IDENTITY_AND_ENV_GATE_PASS \
  board_results/demo_rehearsal_20260902/demo_day/gate_verdict.txt
grep -Fx READ_ONLY_HYGIENE_AUDIT_DONE \
  board_results/demo_rehearsal_20260902/demo_day/audit_verdict.txt
grep -F '=schedutil' \
  board_results/demo_rehearsal_20260902/demo_day/governor_audit.txt
grep -E 'alloc_bench|gst_loop_decode|sample_smaps|reclaim_probe|run_s4|run_gst_trim|cyclic_s2' \
  board_results/demo_rehearsal_20260902/demo_day/process_audit.txt || true
```

Manual acceptance: four codetaliners were all `schedutil`; the project did not exist; the last `grep` was not hit;
`df` is still at baseline level; no other file available for Crash/ coredump; strict dmesg event pattern
`EVENT_MATCH_RC=1`. The script completion means only a successful collection and does not carry out the attribution judgement manually.

### 6.4 Connect and Asset Hashimen

The current official presentation package is host-only, so the panel asset contract is `N/A` and no documents should be temporarily pushed. L 1
Evidence assets are verified by Git objects and five silent `cmp`. If PM temporarily joins L 2, you must press first
[`HQ Recurring guidelines L2`](demo_reproduction_guide_20260901.md#l2-prerequisites) List of assets frozen and
SHA-256, executed separately; no improvisation of documents or parameters on site.

```sh
git diff --exit-code
git diff --cached --exit-code
git fsck --no-dangling
sdb -s "$SDB_SERIAL" shell 'date; rc=$?; echo RC=$rc; if [ $rc -eq 0 ]; then echo DONE_BOARD_CONNECTIVITY; else echo FAIL_BOARD_CONNECTIVITY; fi'
```

### 6.5, four teams, L 1

Copy the A, B, C, D of [`Demo Package §2`](demo_package_20260902.md) in turn.
code blocks;no input, calibration or original expectation may be changed. Each group records `RC=0` and checks:

1. A corresponds to the full stdout and reproduction guide for C by character;
2. B Two.  `cmp`  Silence..
3. Two rows of D stdout are consistent, three `cmp` silent;
4. The demonstration ends with `git status --short`, and must remain silent; only the host temporary directory is then deleted.

```sh
git status --short
rm -rf -- "$OUT"
```

`OUT` Created and clearly held by this checklist under `/tmp/glibc-memopt-demo.XXXXXX`, to be deleted only
A single temporary directory; no demonstration assets or work catalogues need to be cleaned at the end of the plate.

## 7. Reproduction and acceptance

### 7.1 Harness and Freezing Conditions

Read-only audit
[`read_only_board_audit.sh`](../tools/runners/demo_rehearsal_20260902/read_only_board_audit.sh),
Use the same directory [`README.md`](../tools/runners/demo_rehearsal_20260902/README.md). Freezing identity and
Environmental conditions are: kernels containing `rpi4`, `armv7l`, designated `BUILD_ID`,
`glibc-2.40-1.6.armv7l`, `MemTotal: 8117408 kB`. L 1 Freezing command and desired output by
[`Demo Package §2`](demo_package_20260902.md) gave.

### 7.2 for certainty

- The identity and environment five are passed by value by value and each remote command contains `RC=0/DONE_*`;
- Four cores, four cores, all `schedutil`;
- No project work catalogue, our documents and testing process;
- No package installation after 08-31 mirror time;
- No OOM/LMK/segfault;
- List and count of alerts prior to and after each panel; v 2 actually observed and registered under fixed contract
  Matching, archiving/exact clean-up/review before recording `EXPECTED`, unobserved
  `REGISTERED/NOT-EVALUATED`; not registered to inform the police of `FAIL`, not ours or belonging to
  Unknown alarm `REPORT_ONLY`, report still; see template
  [`health_gate_template.md`](../tools/reproduce/health_gate_template.md).
- A/C/D stdout is consistent by character, and B/D has five `cmp` silently.

### 7.3 Discrepancies and manual determinations

- `MemAvailable`, uptime/load and filesystem used values will fluctuate with restart and system service; by zram/swap
  No continuous pressure, available space is still at the baseline level of acceptance and no equivalent value by value is required;
- (a) Crash, `/tmp` and process lists must be manually determined by the attribution discipline and cannot be deleted from the batch of non-other objects;
- Rehearsal time is used only to demonstrate the schedule, and switch and batch is not required to repeat or enter Demo's conclusions.

<a id="l2-hq-rehearsal"></a>
## 8. L 2 Full-course "Fake HQ" rehearsal

### 8.1 Independence, front and timing

New temporary directory to make a whole new line from `origin/main`, confirm `HEAD=1ebbf03` and track files
No change. Only [`HQ Recurring guidelines L2`](demo_reproduction_guide_20260901.md#l2-run) is read during execution
Runner/report with direct links. Open line does not contain ARM ELF and media; this is a local round
SHA archive has been tested as the minimum assumption for "internal product delivery". This is an external advance, not an open one.
Self-contained capacity of the warehouse; the guidance has added that the deliverer must provide the product package or sysroot in advance.

|Front door.|Freezing value|This HQ rehearsal|Decision|
|---|---|---|---|
|Identity/environment|Kernel with `rpi4`; `armv7l`; freeze `BUILD_ID`; `glibc-2.40-1.6.armv7l`; `MemTotal≈8117408 kB`|Repeated pass before cleanup, before S 4 and before gst, with remote `RC=0/DONE_*`| PASS |
| S4 bench / hist SHA-256 | `dca27ec8a027356c3eea2962d936d06e688351499ce56a7c66aa69cd1ea761fd` / `2082e156db133f4e6e900aec7c202e44a453d2f23b60225c40251de08a27960b` |host is the same as the end of the sheet; the product has not been rebuilt because it has been frozen| PASS |
| gst bench / probe / media SHA-256 | `204d64f5d66419025d2d4c4af40c86a9fb5301bd6e7cde2d8cf9e5df5caf62e6` / `3b0703fd96dfde95a3287129208784f19f74b4929774fbde644b542e16e441e7` / `3df34a234c69d51d543aed8d379aa0e18fe01839e20ac213a1b3061acb67f72d` |host is the same as the end of the sheet; the product has not been rebuilt because it has been frozen| PASS |
| governor |Initial/final 4 core `schedutil`, operational state `performance`|S 4, gst all performed in this status machine and reviewed after withdrawal| PASS |

|Phase|View Wall clocks|Annotations|
|---|---:|---|
|Clean. Clear.| `1.70 s` |Rehearsal only, not Demo performance conclusion|
|S 4 Front door| `0.72 s` |Identity/environment portal per se|
| S4 controller | `851.44 s` |2 A + 8 B|
|S 4 pulls/ analyses| `10.61 / 0.05 s` |Checksum of JSON/XML parsing included|
|gst identity door/ capability door| `0.72 / 2.85 s` |No packages installed|
| gst controller | `6511.50 s` |6 grid x 51|
|gst pull back/ analyse| `85.99 / 0.18 s` |`1922` file, zero skip|

The above timing is used only to demonstrate the HQ implementation costs and arrangements window, without entering into effects or business cost conclusions.

<a id="s4-acceptance"></a>
### 8.2 S 4

|Indicators|published value|The current HQ rehearsal value|Freezing belts/rules|Decision|
|---|---:|---:|---|---|
|A release recovery rate in an instant| `51.074077%` | `51.997998%` | `49% ±4 pp` | PASS |
|A medium-only instant release recovery rate| `50.387886%` | `49.278061%` | `49% ±4 pp` | PASS |
|B mixed 3-System recovery/released| `81.661264%` | `81.661264%` |anchor published value `81.661264% ±5 pp`| PASS |
|B medium-only three-time medium recovery/released| `84.446566%` | `84.446566%` |anchor published value `84.446566% ±5 pp`|PASS; but rep 2 medium of `68.169197%` without a single cell instead of the three-fold medium rule for fixed contracts|
|B mixed trim timed|Medium `1.233269 ms`|Medium `1.309306 ms`, Max `1.575833 ms`|Release point trim single `<5 ms`| PASS |
|B medium-only trim time|Medium `1.218361 ms`|Medium `1.239269 ms`, Max `1.261981 ms`|Release point trim single `<5 ms`| PASS |
|Group A trim time-consuming| `13.331907/12.723240 ms` | `13.737370/12.438482 ms` |anchor trim single time `<20 ms`; non hook cost|PASS; specification closed|
|Mixed Minflt increment for next cycle| `+1351` | `+1351` |Same level as the number of pages recovered| PASS |
|Minflt increment for next cycle| `+1465` | `+1465` |Same level as the number of pages recovered| PASS |

Individual acceptance of the determinative item:

|Item|published value|The current HQ rehearsal value|Freezing rules|Decision|
|---|---|---|---|---|
|Group B|mixed `5742256/6566672 B`; medium-only `6288384/6293504 B`, same|`16/16` cycle equals bytes|Same value-by-value| PASS |
|Group B trim recovery (additional audit)|CTV values for 12 trim cycles|`10/12` is the same; two cycles of 2 have been changed from `5246976/5378048 B` to `4222976/4354048 B`, each less `1024000 B`|Discrepancies are expressly excluded from the certainty entry; the median of three repeat slots is anchored to `81.661264% / 84.446566% ±5 pp`|**Byte values are not hard; and seed isna-assigned**|
|Recovery 4 KiB Alignment| `12/12` | `12/12` |Each trim recovery is double `4096 B`| PASS |
|Next cycle majflt|`16/16` is `0`|`16/16` is `0`|It must be `0`.| PASS |
| zram `orig/compressed/mem_used_total` | `Δ=0/0/0` | `Δ=0/0/0` |The three must be `0`| PASS |
| dmesg OOM/LMK |Incremental `0`, hit `0`|Incremental `0`, hit `0`|OOM/LMK Zero hits| PASS |
| bench/sampler/controller |10 both completed|10 Average `RC=0/DONE_*`|Remote exit code and DONE double door| PASS |
|Status-monitor v 1 (History)|Not listed as a health door at the time of publication; two were found to belong to the police after the incident|`0 → 2`; all new pieces point to the current round S 4 bench|Add and attribute to current cycle or hard failure|**HARD FAIL (Reservations, No Rewriting)**|
|Status-monitor v 2 (2026-09-02 follow-up)|Idem; both `cpu.relative` for Group A `alloc_bench`, in the full window of mixed/media-only|`0 → 2`; equal to registration upper bounds, filed, accurately deleted and reviewed as `0`|Known-alert waiter: Reason + window + own + quantitative match entry; trigger/window recapable without root proof|** EXPECTED; health portal passed**|

The two new alarms fell on this `A/mixed` and `A/medium-only`, respectively, for the reason that they were triggered.
`cpu.relative` is slightly above the threshold. ZIP has been pulled back and verified, and the plate has been deleted after it has been confirmed twice with precision.
v 1  Down S 4  The value analysis is available but the overall health door is not passed; this historical conclusion is retained. v 2  Rule,
Two alerts match the first registration and have been filed/cleaned, and are therefore adopted for `EXPECTED`. The two sets of conclusions are different.
Rule version, not to overwhelm each other.

### 8.3 gst checksum

|Indicators|published value|The current HQ rehearsal value|Freezing belts/rules|Decision|
|---|---:|---:|---|---|
|Trim medium difference with p99 for none| `+6.228611 ms` | `+2.343963 ms` |Enforcement of hard-check rules; direction reporting only|`REPORT_ONLY`; still `false`|
|No one p 99 repeats separation| `6.784167 ms` | `5.903519 ms` |Comparative fixed-term contracts|Used for top line determination|
|153 trip p 50 / p 95 / p 99 / max| `0.671556/0.818315/0.842185/0.856944 ms` | `0.666944/0.842963/0.910444/0.932537 ms` |complete report;single `<5 ms`| PASS |
|3 sets for first time| `51.014041–51.406250%` / `1.277344–1.285156 MiB` | `51.250000–51.486698%` / `1.281250–1.285156 MiB` |No new percentage of hard belts compared to approximately half of the existing `1.3 MiB` scale|Compatibility|

gst certainty entry:

|Item|published value|The current HQ rehearsal value|Freezing rules|Decision|
|---|---|---|---|---|
|Assets SHA|Three freezes SHA|Three host/board-by-word alignment|It has to be word for word.| PASS |
|Grid/cycle/main sample| `6×51=306` / `300` | `6×51=306` / `300` |Number of grids, cycles, repeats each  50  All the master samples.| PASS |
| JSON/PID |`306` for parsing, gnene PID constant|`306` for parsing, gnene PID constant|Full pass.| PASS |
|Trim/none contract|`153` Called / `153` Uncalled Sentinels| `153` / `153` |Number-by-number| PASS |
| majflt |The 1 s sequence is both inside and outside of the target `0`; the old capture-meta is known to be `S0`|The target, Capture-meta, external 1 s series are values `0`|Capture-meta of release editions must no longer be `S0`; the rest must be `0`| PASS |
|Zram three.| `Δ=0/0/0` | `Δ=0/0/0` |It must be `0`.| PASS |
| dmesg OOM/LMK |Incremental `0`, hit `0`|Incremental `0`, hit `0`|Zero hits.| PASS |
| stability-monitor |History gst no attributable residue found| `0 → 0` |Can be attributed to new items of this cycle as hard failure| PASS |
|Exit/cleaning|All exit 0, restorer, round directory deleted|Full exit from 0; root of project deleted; governor Quadrant `schedutil`|RC/DONE, directory, process and governor all closed| PASS |

This capture-meta has been set to a full batch of `0`, and no more old `S0` field defects have occurred in the release of the batch.

### 8.4 Guide Breakpoint, Direct Amendment and Final Site

|Found|Whether extra-document knowledge is needed|Disposal|
|---|---|---|
|Open line without ARM ELF/media, and the guide is unlikely to disclose the coordinates of the internal repository|Yes.|Continue with a minimal assumption of proven local archive; the guide identifies it as an external precursor that PM/render must pre-supplied|
|S 4 `<5 ms` is not defined literally, and conflicts with the published group A approximation `13 ms`|No, self-evidence by link evidence of the Guide|PM has ruled: B Group/gst `<5 ms`, A Group `<20 ms` without hook cost; guide is synchronized with machine configuration|
|The cleanup section only deletes the cycle subdirectories and leaves empty the root of the item|Yes|S 4 /gst adds precision `rmdir` and review|
|The guide does not contain the counts and attributions of status-monitor|No, PM Freezing Rules|Writing L 2 Health Gate and Follow-up Board Reporting Template|

Final review: `/opt/usr/glibc_memopt` does not exist, no `alloc_bench` / `gst_loop_decode`/
The sampler process, four cores, `schedutil`, status-monitor archive count, `0`,
`RC=0/DONE_FINAL_BOARD_HYGIENE`.

## 9. Original and open borders

Complete command log, full `ps`, package list, directory list and original output with real connection identifiers kept locally
`board_results/demo_rehearsal_20260902/`, do not push the warehouse open. This report only supports the tightness of the decision,
Sensitization extracts. L 2 rehearsal values are used only for the reproduction of this report and do not replace the public Demo headline figures;
The rehearsal count does not enter into mechanisms, effects or business cost conclusions.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/demo_rehearsal_20260902.md)
