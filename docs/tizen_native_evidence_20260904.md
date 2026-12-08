# Tizen Process and Toolgate Trim Evidence (2026-09-04)

> § 2 of this report is written before the formal implementation of T 1 / T 2 / T 3. The baseline for implementation is `main`
> `840b9572ac8ce75b9615141fbdf46b098cd035d4`;not adjust loads, intervals,
> The address of the board is recorded in the contents of the repository as the following:
> `<TEST_BOARD_IP>`.

## 1. Capability reconnaissance

The reconnaissance only determines whether the hard prefix is satisfied and does not produce T 1/T 2.

```text
6.12.80-arm-rpi4-v7l
RC=0
DONE_UNAME_R
armv7l
RC=0
DONE_UNAME_M
NAME=Tizen
VERSION="11.0.0 (Tizen11.0/Unified)"
ID=tizen
VERSION_ID=11.0.0
PRETTY_NAME="Tizen 11.0.0 (Tizen11.0/Unified)"
BUILD_ID=tizen-unified-toolchain_20260814.092727_tizen-headed-armv7l
RC=0
DONE_OS_RELEASE
glibc-2.40-1.6.armv7l
RC=0
DONE_GLIBC_RPM
MemTotal:        8117408 kB
RC=0
DONE_MEMTOTAL
0
RC=0
DONE_ROOT_UID
```

### 1.1 enlightenment and `memps`

`/usr/bin/enlightenment` is running, reconnaissance PID is `505` and was collected for about 6.9 days.
Still 60 s gets 60 parsable samples, PID constant, glibc head PD for item classification
`3472 KiB`. At the same time, Tizen took `memps 505` with his original key line:

```text
 S(CODE)  S(DATA)  P(CODE)  P(DATA)      PSS     SWAP ADDR(start-end)   OBJECT NAME
       0        0        0     3472     3472        0 018d6000-02296000 [heap]
RC=0
DONE_MEMPS_PID
```

`memps -a` and `memps <pid>` are returned to `RC=0`; the latter gives `P(DATA)` by mamapping and is independent
Read the main reactor Private_Dirty.
[`execution_excerpt.txt`](../data/raw/tizen_native_evidence_20260904/execution_excerpt.txt) and
[`health.json`](../data/raw/tizen_native_evidence_20260904/health.json). Full original left locally
`board_results`, available on request.

### 1.2 gdb source, space budget and injection self-measurement

The mirror initially did not install `gdb`. Fixed Base Toolchain snapshot
`tizen-base-toolchain_20260813.050338` repodata review is `1786696327`; of which
`gdb-16.3-1.1.armv7l` RPM for `2,759,221 B`, Installed Volume `6,686,215 B`, SHA-256
`95d713691a0628ed0cc7fdf61cbe896f439135e4bb0b8c5690c2ef5010530165`. The full dependencies are:

|Package|& Bulk installation|
|---|---:|
| `gdb-16.3-1.1.armv7l` | 6,686,215 |
| `python3-3.14.2-1.5.armv7l` | 3,480,703 |
| `python3-base-3.14.2-1.6.armv7l` | 39,102,845 |
| `libpython3_141_0-3.14.2-1.6.armv7l` | 3,512,680 |
| `libgmp-4.2.1-1.6.armv7l` | 188,360 |
| `gdbm-1.8.3-1.7.armv7l` | 39,876 |

Total `53,010,679 B`. The root partition can be installed with `1,832,374,272 B`, service pre-check passed, installed
Available `1,774,624,768 B`, still above the `1.2 GiB` hard door. RPM 's `%post/%postun` runs
Prints two "Cannot lstat... Permission denied" warnings when `ldconfig`; actual `gdb --version`
For `GNU gdb 16.3`, both dynamic relying checks and injection self-measures were passed.

[`trim_via_gdb.sh`](../tools/reclaim_probe/trim_via_gdb.sh) Obsolete `unified-dev`
String door fixes to freeze  BUILD_ID  +  `armv7l`  +  `rpi4`  Three. Self-study.  `alloc_bench`  In process,
`malloc_trim(0)` returns `1` and the Delta process is still alive; it is also validated by `$stream` not an ARM repository
`malloc_info` XML can be parsed. Hard front through.

### 1.3 Original GST and UI capabilities

`gst-launch-1.0 1.24.11` is enforceable; `multifilesrc`, `filesrc`, `decodebin`,
`avdec_mpeg4`, `fakesink` and `identity` are provided by the `/usr/lib/gstreamer-1.0/` plugin on board.
`app_launcher -l` lists multiple original UI applications; fixed contract selection `attach-panel-gallery`. Capability exists only
The command/plugin can be deconstructed without prejudging the life cycle of its continuous operation.

## 2. Fixed contract specifications

### 2.1 No variables, identity and health

- Identity gate: `uname -r`, including `rpi4`, `uname -m` is strictly `armv7l`, BUILD_ID
  `tizen-unified-toolchain_20260814.092727_tizen-headed-armv7l`.
- Environmental gate: `glibc-2.40-1.6.armv7l`, Memtotal approximately `8117408 kB`, root identity;
  4 nuclear governor writeable, work directory fixed to
  `/opt/usr/glibc_memopt/tizen_native_evidence_20260904/`.
- All plate steps output remote `RC=...` and `DONE_*/FAIL_*`; host only recognize these signs and
  Can parsify the product. Before the formal grid starts, cut 4 to `performance` and restore all exit paths
  `schedutil` and review.
- Record dmesg, zram `mm_stat`, `/proc/swaps`, process PID/ startup time and
  This is not the time to register an exemption.
  Zero OOM/LMK, Tizen target process
  No crash, no restart.
- `gdb` installed at the current official warehouse and dependent on reverse unloading at the end of the round; subsequent review of package missing, root area space,
  The work catalogue is gone and our process is zero.

### 2.2 T 1: Tizen Official Tool as Load

Media assets fixed to `small_320x240.mp4`, SHA-256
`3df34a234c69d51d543aed8d379aa0e18fe01839e20ac213a1b3061acb67f72d`. The command is frozen word for word:

```sh
gst-launch-1.0 -v \
  multifilesrc location=/opt/usr/glibc_memopt/tizen_native_evidence_20260904/small_320x240.mp4 start-index=0 stop-index=0 loop=true \
  ! decodebin ! identity name=counter silent=false \
  ! fakesink sync=true
```

The pipe is activated and runs in a steady state 30 s; then at least the fixed rhythm of 60 s is separated from the beginning of each injection.
Called by `gdb -p` `malloc_trim(0)` for 5 times. Each record: pre- and post-injection project is available
glibc heap PD class value, `memps <pid>` original, remote monotonous/wall clock hour, trim return value,
The whole gdb injection is time-consuming. The time-consuming is attach, ptrace pause, symbol resolution, call and detach.
As an injection programme observation only, not as a number of hook costs within the process.

Before and after each injection, PID is requested to survive and to record the cumulative number of Buffer messages from `identity` in the log; after 5
Reconfirms that the number increases, the process survives, and the log does not have `ERROR`. Finally only send TERM to start PID for this round.
Wait to exit and record the status.

### 2.3 T 2: Evidence of the daemon of the Tizen platform

Target is `/usr/bin/enlightenment` in operation at the time of reconnaissance, recodify PID before formal execution, not using IP
Or old. PID The panel..E 1 /E 2 /E 3  The three-step injections begin at least at the same time as each other.  120  s. Fixed order per cell:

1. Record PID, `/proc/<pid>/stat` start-up time, PD and `memps <pid>`;
2. gdb Injecting `malloc_info(0, fp)`, XML writes in the work directory of this round; XML must be parsed and registered successfully
   arena and `fast/rest/unsorted` bytes (M 7);
3. (b) The immediate injection of `malloc_trim(0)` to record the return value and the total injection with ptrace;
4. Take the item classification PD and `memps` immediately again; require the same PID to survive and to start at the same time.

Reconnaissance has detected original UI application `attach-panel-gallery`, thus implementing E 4 "after release phase trim"
Strictly repeat 5 times `app_launcher -s attach-panel-gallery`, waiting for 5,
`app_launcher -t attach-panel-gallery`, waiting for 5 s; every start/termination order is successful and has
RC/DONE logo. Then the M 7 and Trim observations are taken in the same order as E 1-E 3. E 4 is not integrated into 120 s
Repeat the statistics, only in a separate column.

### 2.4 T 3: `memps` Cross witness and claim boundary

T 2 Saves Tizen with `memps <pid>` original and project classification both before and after each cell injection.
`memps`  `[heap]`  Private/Data main stack of readings and items classified;if additional  1 MiB  Alignment Anonymous
arena, The difference between the two definitions must be separate and not imposed. KiB, M 7  Staying evidence,
Whether the process crashes/restarts, and `memps` independently sees changes in the same direction; no product gains claimed, no conversions
Operational indicators, specific systrim/ heap_trim/munmap path is not extrapolated from the polymer XML.

Full machine readable freeze entry.
[`fixed_contract.json`](../tools/runners/tizen_native_evidence_20260904/fixed_contract.json).
This file is recorded before the official grid starts at `2026-09-04T13:30:49,620002416+08:00`, SHA-256 is
`9de3cdda433be68239add7f20da2ee4ace3fbeba8092288f2d34e8599afd1dfb`; original registration summary entered in
[`execution_excerpt.txt`](../data/raw/tizen_native_evidence_20260904/execution_excerpt.txt).

## 3. Implementation results

### 3.1 workflow Impairment and Data Use Rules

Two natural defects before and after the official load, which are triggered before the corresponding trim data is generated: the first T 1
Control factor POSIX shell Function Sharing  `label`  Variables and  T1_1  pre-observation stop; first
T 2 tried to be assigned to `malloc_info` value because ARM 's `$fp` is a frame pointer repository
Stop, XML is 0 byte. Both times the process is closed by track, the process is restored to governor, and the alarm is increased by 0.
Fixes the function variable plus field prefix, and replaces the function variable with `$stream`; no
Change § 2 load, time, number or calibre. Two zeros try not to enter the result sheet.

T 1 formally retested T1_1, freezing pipe lines at media time `60.100233983 s` normal EOS, earlier than T1_2;
So only T1_1 is used, clearly marked as `1/5`, which does not allow five duplicates to be drawn. Then, only T 1, which has failed, is skipped.
The T 2 was executed independently with the original specifications. T 2 E 1 – E 3 was completed; E 4 had its first Gallery startup command returned successfully, but 5 s
Then you can apply the frozen terminate command to return "App isn't running", so E 4 is `0/1`,
No trim data, no `-k` or a replacement application to run.

Another protocol deviation: the controller uses the integer-second boundary to achieve "at least 120 s", with two intervals at the pre-sampling time
`119.806876910 s / 119.856460299 s`, short `0.193123090 s / 0.143539701 s`.
E 1 – E 3 is therefore three complete, deconstructable observations, but cannot be marked as strict compliance duplication with 120 s.
Equivalent in [`summary.json`](../data/raw/tizen_native_evidence_20260904/summary.json).

### 3.2  T 1 :On the plate.  `gst-launch-1.0`

|Grills|Heap PD project calibre (KiB)| `memps [heap]` (KiB) |Recovery (KiB)|gdb injection (ms)|Buffer Count| min/majflt Δ |Status|
|---|---:|---:|---:|---:|---:|---:|---|
| T1_1 | 1372 → 1360 | 1372 → 1360 | 12 | 1154.652672 | 903 → 941 | +4 / 0 |Completed|
| T1_2–T1_5 | — | — | — | — | — | — |Pipeline before T1_2 EOS|

`malloc_trim(0)` of T1_1 returns `1`; PID/ Start in the injection window remains unchanged, decoder still from
`903` to `941`, the log does not have ERRO. The `1154.652672 ms` contains gdb/ptrace full path, cannot
Compares with the duration of the hook in the process. The main stack of projects and `memps` see `12 KiB` drop; but only one complete cell is available.
There are no claims to stability on five occasions. See field by field
[`cells_derived.tsv`](../data/raw/tizen_native_evidence_20260904/cells_derived.tsv).

### 3.3 T 2 /T 3: cross-witnesses M 7, Trim and `memps`

PIDs for all three cells are `505`, `starttime_ticks=1468`; process survives after each detach and eventually
`/proc/505/exe` is still `/usr/bin/enlightenment`.

|Grills| M7 arena / fast / rest / unsorted (B) |Project heap PD (KiB)| `memps [heap]` (KiB) |Recovery (KiB)|gdb injection (ms)| min/majflt Δ |
|---|---:|---:|---:|---:|---:|---:|
| E1 | 8 / 1448 / 6118675 / 0 | 3472 → 3200 | 3472 → 3200 | **272** | 1697.762304 | 0 / 0 |
| E2 | 8 / 1312 / 6118694 / 0 | 3204 → 3200 | 3204 → 3200 | **4** | 1771.618048 | 0 / 0 |
| E3 | 8 / 1048 / 6118706 / 0 | 3204 → 3200 | 3204 → 3200 | **4** | 1732.586752 | 0 / 0 |

Pre-trim `malloc_info` for each cell, 8 top level of `rest` about 5.84 MiB to prove the moment
Allocator statistics have a free-chunk presence; it does not amount to all the bytes that can be returned, nor does it distinguish between final departures
Systrim, heap_trim or munmap. Three `malloc_trim(0)` returns `1`. The first observation of the main reactor is down
`272 KiB`, the last two `4 KiB` and Tizen `memps` are fully calibrated to the project 's main stack, and therefore, the project 's main stack is in line with each other.
The recovery direction and values are not only observed by self-research smaps solvers. See the original/specific cell tables, respectively.
[`cells_raw.tsv`](../data/raw/tizen_native_evidence_20260904/cells_raw.tsv) and
[`cells_derived.tsv`](../data/raw/tizen_native_evidence_20260904/cells_derived.tsv).

### 3.4 Health, alarm and clean-up

|Item|Observations|Decision|
|---|---:|---|
|Status-monitor Add Livedump| 0 | PASS |
|dmesg before and after standardization|588 line by word|PASS, zero new OOM/LMK/segfault|
| zram original/compressed/used Δ | 0 / 0 / 0 | PASS |
|_BAR_enlightment PID/start time|505 / 1468 Persistence| PASS |
|Eventually, governor| 4/4 `schedutil` | PASS |
|Current round of directories/processes/example applications| ABSENT / 0 / not running | PASS |
|Residues of packages during current cycle| 0/6 | PASS |

Full panel file generated before deletion; pull back 61 file, size/ SHA-256
`missing=0, bad=0`. 6 packs the following commands to unload pre-check and actually unload:

```sh
rpm -e --test gdb python3 python3-base libpython3_141_0 libgmp gdbm
rpm -e        gdb python3 python3-base libpython3_141_0 libgmp gdbm
```

The root partition is cleared using `1,832,058,880 B` and the wheel directory is deleted by precise path; health facts are found
[`health.json`](../data/raw/tizen_native_evidence_20260904/health.json).

## 4. Conclusions and borders

1. ** Raw cross-witnesses were formed, but the matrix was not complete.** Tizen daemon enlightenment, Tizen self-band
   `memps`, official warehouse `gdb` and glibc itself `malloc_info` form a more than self-study basis
   A chain of evidence for load/observer. In the three completed cells, `memps` is paired with the project 's main stack calibre
   `272/4/4 KiB` recovery values are the same and the process is not restarted/crashed; this is only a description of this measurement.
2. **M 7 has a presence that is not equal to equivalent recoverable.** All three cells are about 5.84 MiB `rest`, first trim visible
   `272 KiB` Main stack drops, followed by only the particle size of the page `4 KiB`; polymeric XML cannot determine the specific recovery path, and
   The rest total cannot be considered as the recovery ceiling directly.
3. **T 1 is not closed to the release phase.** The original command line is only `1/5`, and Galery is `0/1`;
   The interval is below 120 s or about 0.2 s. Therefore, the current round cannot claim that “the original GST continues five times.
   These three are the next gaps that must be amended before submitting a pre-contract/tag under the new rules.
   This round of data cannot be supplemented.
4. ** Claiming that the boundary remains unchanged.** This report does not demonstrate the return on the product's memory, does not convert operational indicators, does not include ptrace
   1.15 – 1.77 s is injected at hook cost without changing the existing product access door.

## 5.

This round is located at
[`tools/runners/tizen_native_evidence_20260904/`](../tools/runners/tizen_native_evidence_20260904/).
The machine contract is [`fixed_contract.json`](../tools/runners/tizen_native_evidence_20260904/fixed_contract.json),
Freezing command § 2. Full command, official gdb acquisition/ unmounting and current known stop point
[`README.md`](../tools/runners/tizen_native_evidence_20260904/README.md); see Demo L 2 manual entrance
[`Recurring guidelines`](demo_reproduction_guide_20260901.md#l2-tizen-native-evidence).

```sh
python3 tools/runners/tizen_native_evidence_20260904/analyze_native_evidence.py \
  --t1-pull <T1-board-pull> --pull <T2-board-pull> --output <derived-dir>
```

There are two types of acceptance:

- **Performance/validity item:** Identity and precision BUILD_ID / glibc/ Media SHA pass; completed JSON/TSV/XML
  Parsable; PID + starttime is the same; `memps [heap]` is the same as the `[heap]` item;
  majflt increment, zram three increments, dmesg OOM/LMK, new status alerts are 0; final package, directory,
  Process and governor clear the door through.
- **Consistency/observation item: ** This round of fixed contracts does not set a recovery volume for the native resident process or gdb to inject time-consuming tolerance bands; these values
  Dependence on running-time state, reporting only to original values, not as a PASS condition. Rerun cannot be carried with S4 's synthetic load belt
  Apply enlightenment. Freezing T 1/ T 2 completion times and  ⁇  120 s are not satisfied and should be reproduced as public
  `INCOMPLETE/PROTOCOL-DEVIATION`, cannot judge the entire PASS.

## 6. B 2 Backrun: Re-placed Fixed Contract (Date of Implementation on Board 2026-09-04)

This section only adds, and does not rewrite, the original observations and conclusions of § 1 – § 5.
[`fixed_contract.json`](../tools/runners/tizen_native_evidence_b2_20260904/fixed_contract.json).
Revision by final decision: Original ngt time stamp confirms that the current round actually took place in 2026-09-04, report and current recurrence path
is the date on which the date is the same; the date originally written as a task label is not the date of execution.
The following specifications were prepared after the same working-wheel capability reconnaissance and before any formal clearance; as there was no prior independence
The result is unusual and does not change the parameters.
Current constract and remote runner use `tizen_native_evidence_b2_20260904`
round/workdir. The actual implementation version of the board is still valid
From [`run_record.txt`](../data/raw/tizen_native_evidence_b2_20260904/run_record.txt)
`executed_*_sha256` is the same; the original document may be submitted
`a35413df78f22d68d9eaac2ea59e807005c7f2c2` review not mistook the current duplicate document as the original byte on board.

> ** 2026-09-07 M 7 caliber (V 6-5)** B Round `cells_derived.tsv`
> `m7_unsorted_bytes` Reads the direct `unsorted` summary node (`size` field) per head, the layer
> Node does not fit 0; the code does not enter `heap/sizes`. B 2 `m7.tsv` Total
> `heap/sizes/unsorted` Histogram `total` byte. The former 0 is a conservative low-down because of inadequate coverage.
> This cannot be explained as bin non-existent; two fields cannot be directly cross-checked. Two rounds of `rest` are from root level
> `total type="rest"`, the caliber and the published recovery values remain unchanged. See the original resolution logic
> [`B Analyzer`](../tools/runners/tizen_native_evidence_20260904/analyze_native_evidence.py) with
> [`B2 Analyzer`](../tools/runners/tizen_native_evidence_b2_20260904/analyze_b2.py).

### 6.1 Pre-freeze reconnaissance and selection

- The identity/environment door was re-entered and passed: kernel `6.12.80-arm-rpi4-v7l`, `armv7l`, precision
  BUILD_ID, `glibc-2.40-1.6.armv7l`, `MemTotal 8117408 kB`, `uid=0`.
- enlightenment is PID  `505` ,  `starttime_ticks=1468` , Runn More  6  Oh, my God..  60  sec,  61  individual
  The PD/starttime constant in 1 second sequence, item glibc heap PD is sampled `3220 KiB`.
- gdb not initially installed; root partition can be used `1832058880 B`, less the official freeze of six packages of installation
  `53010679 B` is still higher than `1.2 GiB`. The version is `gdb-16.3-1.1.armv7l` after installation.
  SHA is  `88667139…4efcffa`  ♪ Self-study  `alloc_bench`  Do it once. attach/trim Self-measured, return successful and
  detach The process is still alive. It’s not supposed to enter. T 1 ′/E 4 ′data.
- GST freezes as 5 sequence `gst-launch-1.0` process softening the same asset once in real time.
  Total time-consuming `301.209678592 s` (`301.165996080 s` starting to end process); 5/5 process is in
  30-second survival, `1802`-buffer messages, exit code 0,
  Error line 0.
- E 4's "Frozen" application is `setting-myaccount-efl`: Reconnaissance to start PID `30598`,
  `30.249268736 s` and starttime are still alive, `app_launcher -t` returns 0, 2 seconds later the PID disappears.

The above-mentioned detection figures only show that the construction is enforceable and not incorporated into the formal recovery conclusions.

### 6.2 T 1 ": official GST tool 5

Each cell initiates a whole new process, and the order is to freeze verbatim:

```sh
gst-launch-1.0 -m -v filesrc location=<small_320x240.mp4> \
  ! decodebin ! identity name=counter silent=false ! fakesink sync=true
```

A total of 5 cells, each process starts 30 second into a steady state and injects `malloc_trim(0)` once, and then waits for the decodement of nature
End. Each cell must be recorded: glibc head PD, `memps [heap]`, PID/starttime,
Pre- and post-process survival, rigorous growth in the Buffer count, natural exit code and ERRO lines, and inclusion of gdb/ptrace
The first injection of 2 – 5 must be recorded in nanoseconds and
`≥120.000000000 s`; high accuracy awaiting re-examination at the absolute nanosecond cut-off time and no more integer seconds of boundary.

### 6.3 E 4: Real UI after action

Apply to Freezing  `setting-myaccount-efl`  Orderly.  5  Number of times: `app_launcher -s`  Success → Records PID/
Starttime  ⁇  30 seconds to confirm that it is still alive and starttime remains unchanged  ⁇  `app_launcher -t` returns 0  ⁇  2 seconds to confirm
The PID has disappeared. After five full successes, the original PID was injected first into `malloc_info` to get M 7,
& Add `malloc_trim(0)`; and record both glibc head PD and `memps [heap]`. E 1 – E 3 does not run again.
§ The two or so 3.1s of 0.2 are retained as the difference between seconds.

### 6.4 Health, Cleaning and Claiming Borders

The official runner re-checks the identity/environment/assets SHA; records and sets 4 as `performance`, and then uses it as a tool to create a new code of practice.
All exit paths resume and review `schedutil`. Record Zram `mm_stat`, dmesg, status-monitor
Surrounds; add a new infusion of alarms, item by item, without an anticipated exemption.
Six gdb-related packages, remove precise work catalogues and review process/catalogue/package residue.

Allowed claims remain limited to: actual recovery KiB, M 7, no crash/no restart in observation window, `memps` and project calibre
Whether or not to be consistent. gdb time is inclusive of ptrace without hook cost; no product gain claimed, no operational indicator converted.

## 7. B 2 Backup result (Practical board implementation day 2026-09-04)

For a summary of the facts, see [`summary.json`](../data/raw/tizen_native_evidence_b2_20260904/summary.json).
I'll see you on a case-by-case basis.
[`cells_derived.tsv`](../data/raw/tizen_native_evidence_b2_20260904/cells_derived.tsv) and
[`intervals.tsv`](../data/raw/tizen_native_evidence_b2_20260904/intervals.tsv). Press § 6 only below
Freezing calibre reports; no changes to the old value § 3.

### 7.1 T 1 : 5/5 Official GST grid completed

|Grills|Project heap PD (KiB)| `memps [heap]` (KiB) |Recovery (KiB)|gdb/ptrace Injection (ms)| buffer | min/majflt Δ |Process results|
|---|---:|---:|---:|---:|---:|---:|---|
| T1′-1 | 1360 → 1352 | 1360 → 1352 | 8 | 1047.252480 | 902 → 997 | +2 / 0 | exit 0, ERROR 0 |
| T1′-2 | 1368 → 1352 | 1368 → 1352 | 16 | 1062.385152 | 902 → 997 | +3 / 0 | exit 0, ERROR 0 |
| T1′-3 | 1368 → 1352 | 1368 → 1352 | 16 | 1041.132032 | 902 → 997 | +2 / 0 | exit 0, ERROR 0 |
| T1′-4 | 1368 → 1348 | 1368 → 1348 | 20 | 1025.379072 | 903 → 997 | +3 / 0 | exit 0, ERROR 0 |
| T1′-5 | 1364 → 1348 | 1364 → 1348 | 16 | 1016.830208 | 902 → 997 | +1 / 0 | exit 0, ERROR 0 |

The five are new PIDs, starttime is constant before and after injection, process is alive, and then natural EOS is completed once each;
The caliber is the same as the `memps` value of `5/5`. The range is `8–20 KiB` and the median `16 KiB`; inclusive
Ptrace's injection range is `1016.830208–1062.385152 ms`, medium `1041.132032 ms`. These are:
The observation value for the current state of the raw tool process is not a log in process delay.

The four intervals of the high precision timer are in order `120.137978836 / 120.136903576 /
120.142672892 / 120.122271759 s `,  ` 120.000000000 s ' . This proves the new controller
Compliance with registration discipline. E 1 –E 3  Old  `119.806876910 / 119.856460299 s`  Still retain as historical protocol deviation,
No new data were rewritten.

### 7.2 E 4: Real UI activity completed

The five activities of the frozen application were satisfied: the return of 0 was initiated, 30 second later and PID/starttime survived, the return of 0,
2 seconds later, the original PID disappears; see successive records
[`app_cycles.tsv`](../data/raw/tizen_native_evidence_b2_20260904/app_cycles.tsv) after.
Enlightenment is still PID `505`, `starttime_ticks=1468`, M 7 and the recovery results are:

|Grills| M7 arena / fast / rest / unsorted (B) |Project heap PD (KiB)| `memps [heap]` (KiB) |Recovery (KiB)|gdb/ptrace Injection (ms)| min/majflt Δ |
|---|---:|---:|---:|---:|---:|---:|
| E4′ | 8 / 1864 / 6019572 / 11002 | 3324 → 3288 | 3324 → 3288 | **36** | 1707.005696 | 0 / 0 |

M 7 Original and derivative values
[`malloc_info_E4_PRIME.xml`](../data/raw/tizen_native_evidence_b2_20260904/malloc_info_E4_PRIME.xml)
and [`m7.tsv`](../data/raw/tizen_native_evidence_b2_20260904/m7.tsv). `malloc_trim(0)` returns 1;
`memps` corresponds to the project caliber `36 KiB` drop. The observation window contains PID/starttime
There is no change, no collapse or restart. This only proves that "the real UI activity is followed by this injection to see these quantities."

### 7.3  The estimater is correct. E 4 ′Cross-checking

Same. E 4 ′ XML `<size>`  The entire geometry area is  `2252800–8167424 B` , That’s...
`2200–7976 KiB`, only `36 KiB` is measured; the error between the two ends is `+2164 / +7940 KiB`. See recalculation
[`estimator_E4_PRIME.json`](../data/raw/tizen_native_evidence_b2_20260904/estimator_E4_PRIME.json).
It is consistent with the ruling that all the strict pairing of observations in the host certification collection `15/15` are located outside the zone: a diagnosis can be made between the squares of histograms.
M 7 rest cannot be converted directly to recovery when the Quantified enabled door is not available.

### 7.4 Health, Integrity and Cleaning

|Item|Result|Decision|
|---|---:|---|
|Formal controller|RC = 0; T 1' 5/5', applying 5/5, E 4' 1/1| PASS |
|Pull back integrity.|manifest  68  Annex. missing/bad/extra =  0/0/0| PASS |
| stability-monitor livedump | 0 → 0 |PASS, no new alarm to blame for.|
| dmesg |Bytes are consistent.|PASS, zero new OOM/LMK/segfault|
| zram original/compressed/used Δ | 0 / 0 / 0 | PASS |
|Official majflt|T 1, 5, E 4, all 0| PASS |
|Eventually, governor| 4/4 `schedutil` | PASS |
|gdb Six packages/catalogues/processes|6/6 absent; wheel directory and parent directory absent; process 0| PASS |

I'll see you at the end of the record.
[`run_record.txt`](../data/raw/tizen_native_evidence_b2_20260904/run_record.txt). gdb unmounting service itself
Returns 0, then packaged to 6/6 absent; original unmounted auxiliary scripts due to "total absence" of the last expected non-zero exit code for the cycle
`FAIL_GDB_REMOVE_VERIFY` misreported, recognized as a host after independent review and found defects in the current round
. The pre-installation budget reads another `$4` conversion defect. The failure occurred before any push/installation.
Also repaired and incorporated in the host test; two original failed records were kept in local originals.

## 8. B 2 Conclusions, boundaries and reproduction (Date of implementation on board 2026-09-04)

1. **T 1 quantitative gap closed.** Refreeze official tool architecture completes `5/5` injection, continuous decode, natural exit,
   Buffer growth and double-calibre recycling are both proven; the previous round of `1/5` extrapolation stability is no longer used.
2. **E 4 cover gap closed.** Validable primary application completes `5/5`, followed by E 4' `Resolved M 7
   and  `36 KiB`  Double caliber recovery; no. UI Activity-recovery activity-reducing cause-effect or product-benefit relationship.
3. **The new timer is compliant, the old deviation is maintained.** T 1' 'The four inter-calibration intervals are `≥120.000 s` and confirm that high accuracy awaits
   Entered into force; E 1 – E 3 is still interpreted as the old report protocol status.
4. ** Further established "Stocks do not equal recoverable".** E 4' rest is `6019572 B`, recovery is measured only
   `36 KiB`; histogram estimates do not have a quantitative projection capability.
5. ** Claiming that the boundary remains unchanged.** No claim of product gain, no conversion of operational indicators; no gdb/ptrace time in the original process
   Hook cost; “This is not broken down/not restarted” does not imply long-term reliability.

This time, harness is in
[`tools/runners/tizen_native_evidence_b2_20260904/`](../tools/runners/tizen_native_evidence_b2_20260904/),
Freezing Parameters with [`fixed_contract.json`](../tools/runners/tizen_native_evidence_b2_20260904/fixed_contract.json)
is the only source of facts. post:

```sh
python3 tools/runners/tizen_native_evidence_b2_20260904/test_host.py
python3 tools/analysis/test_trimmable_estimator.py
python3 tools/runners/tizen_native_evidence_b2_20260904/analyze_b2.py \
  --pull <local-complete-board-pull> \
  --idle-log <local-idle-60s-raw-log> \
  --output /tmp/tizen-native-b2
```

The open warehouse contains only the above-mentioned compact derivatives and individual E 4 'XML ', and cannot restart `analyze_b2.py` with a single public file
Generates all of the species; it still needs a full board pull and 60 s IDLE original log. Complete originals are left locally.
Provides as requested. This is the current B2 public re-display gap, without full validation of the hard copy of the host test
Original replay.

- **Definition/validity item:** Accurate identity/environment/assets and conformity SHA; T 1'/Application/E 4' Completion;
  JSON/TSV/XML parsable; PID/starttime stable; `memps` consistent with the value-by-value of the project heap; butffer
  Strict growth; injection interval `≥120000000000 ns`; majflt, Zram, dmesg add OOM/LMK,
  Status livedump is 0; exit, governor, package, directory, process cleanup pass.
- **Consistency/observation item: ** Native process recovery KiB, M 7 values and ptrace injections without a run-off, original
  Report; do not apply S4 to synthesis loads. The estimater should be double-checked by word at the same XML/page size, but not with
  It decides that the plate is recycled by PASS/FAIL.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/tizen_native_evidence_20260904.md)
