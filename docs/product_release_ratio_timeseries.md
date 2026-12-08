> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# Target release ratio of productboards read time series only

Date collected: 2026-08-14 (host, Asia/Shanghai)
Board Capture Window: 2026-08-13   23:19:07.737833050  -  23:29:06.862798574 (on-device  `-0700` )
Channel: SSH root, no PTY; collection script injected via `ssh ... 'sh -s'` stdin. No binary.

## 1. Identity and environment

The identification door was adopted, which reads:

```text
IDENTITY_OK
kernel=6.12.60
arch=armv7l
PRETTY_NAME="<PRODUCT_IMAGE>"
BUILD_ID=<PRODUCT_BUILD_ID>
glibc-2.40-1.12.armv7l
MemTotal:        1599416 kB
MemAvailable:    1045220 kB
Filename                                Type        Size       Used       Priority
/dev/zram0                              partition   1039320    95480      -2
zram_mm_stat=92983296 23737405 34074624 0 38830080 2 0 17 33 0 0 1310528
overcommit=1
```

The kernel does not contain `rpi4`, the system identifier contains `<PRODUCT_IMAGE>` and is structured as `armv7l`.
`MemAvailable` range is 993844-1060328 kB and Zram is already in use
79504-92816 kB.

## 2. Methodology and completeness

The class calibration follows the existing `parse_smaps.pl`: `[heap]` plus the initial address is aligned with 1 MiB
No longer than  1 MiB  Anonymous  `rw-p`  Account  `glibc-heap` . The remaining anonymously available paragraphs are included
`other-anon`; other paragraphs are included in `file-backed`. Each paragraph aggregates `Private_Dirty`.

The official collection takes every 2 seconds, with a total of 300 time points, 10 targets, 3000 rows.
Category III Private Dirty,  `minflt` / `majflt` ,  `MemAvailable`  and zram.Complete results:

|Item|Original value [v]|
|---|---:|
|Request time.| 300 |
|Data Rows| 3000 |
|The number of fields is not a line for 17| 0 |
|Number of lines per target| 300 |
|`PID=NA` Line| 3 |
|Actual total duration| 599.125 s |
| deadline overrun | 2 |
|Neighbourhood sampling interval Min / median / max| 1.429136 / 2.000110 / 2.817370 s |
|More than 2.1 s adjacent interval| 1 |

The next interval after a 2.817 s delay is about 1.43 s, absolutely deadline complete; no point lost.

The morphological classification uses this task threshold: it's much smaller than the baseline 10 % is a "smoothing " ; the intra-situation peak to
10 % is "sawn" %; 10 % is very bad but not as low as
"Stands". Forced subparagraphs in PID change places, not counting fall across processes.

## 3. Objectives and baselines

Select the current glibc stack's largest pre-9 process by pressing S 1 full-process image and add the specified target
`ServiceD`; therefore, `ServiceF`, currently ranked 10, does not enter 10 places.

|Current ranking|Objective| PID | exe | glibc heap PD (kB) | other anon PD (kB) | file-backed PD (kB) |
|---:|---|---:|---|---:|---:|---:|
| 1 | `AppProcD` | 424 | `/usr/bin/ServiceI` | 12592 | 18620 | 5140 |
| 2 | `ServiceE` | 404 | `/usr/bin/wrt` | 7804 | 2888 | 7800 |
| 3 | `AppProcB` | 896 | `/usr/bin/ServiceH` | 6056 | 11768 | 6416 |
| 4 | `ServiceH` | 2869 | `/usr/bin/ServiceH` | 4100 | 4004 | 3040 |
| 5 | `cynara` | 205 | `/usr/bin/cynara` | 1652 | 1032 | 212 |
| 6 | `AppProcA` | 2724 | `/usr/bin/ServiceH` | 1212 | 3644 | 3732 |
| 7 | `systemd` | 1 | `/usr/lib/systemd/systemd` | 1056 | 164 | 440 |
| 8 | `enlightenment` | 258 | `/usr/bin/enlightenment` | 792 | 888 | 3036 |
| 9 | `buxton2d_worker` | 229 | `/usr/sbin/buxton2d` | 760 | 28 | 440 |
| 34 | `ServiceD` | 1037 | `/opt/usr/apps/AppF/bin/ServiceD` | 180 | 1740 | 3224 |

The five specified objectives are all included. The baseline here is from  23:10  S 1  portraits;official sequences from
23:19 has started, so the official headline may already be above the S 1 baseline.

## 4. Operations log

|Board Time|Actions|Original Results|
|---|---|---|
| 23:19:07-23:20:17 |Quiet First Segment|Boardware is measuring approximately 69.5 s; host schedule waiting to be configured as 65 s, no action applied|
| 23:20:17.293 |Open Channel List|`successfully launched pid = 2869`, followed by `running`|
| 23:20:42.783 |Close Channel List|`Terminate appId`, followed by `not running`|
| 23:21:02.883 |Start Content Browser|`successfully launched pid = 3988`, immediately following `not running`|
| 23:21:38.052 |Content Browser Return Check| `App isn't running` |
| 23:21:58.246 |Launch AppUIF|`successfully launched pid = 1025`, immediately following `not running`|
| 23:22:33.644 |AppUIF Return Check| `App isn't running` |
| 23:22:33-23:29:05 |End Quiet|About 392 s, no action applied|

Channel Switch Unexecuted: No signed key/telecontrol injection command on board; although `/dev/uinput`,
However, the new injector violates the boundaries of this task 'do not push binary '. The content browser and AppUIF both
They are not recorded as successful content browsing operations, as they exit immediately after the start-up request.

## 5. Peak Valley Analysis

`ServiceH` changes the life cycle at the start of the channel list and is divided into two PID segments.
PID 719 is not in the S 1 baseline, and its threshold uses the first active sample of the paragraph 3384 kB.

|Objective| PID |Make it work.|Baseline (kB)| min | max |Extremely bad (kB)|Extremely bad/baseline|> = 10 % Fall|Form|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `AppProcD` | 424 | 300 | 12592 | 12592 | 12684 | 92 | 0.73% | 0 |Flat|
| `ServiceE` | 404 | 300 | 7804 | 7804 | 7804 | 0 | 0.00% | 0 |Flat|
| `AppProcB` | 896 | 300 | 6056 | 6572 | 6860 | 288 | 4.76% | 0 |Flat|
| `ServiceH` | 2869 | 35 | 4100 | 4100 | 4100 | 0 | 0.00% | 0 |Flat|
| `ServiceH` | 719 | 262 | 3384 | 3384 | 3968 | 584 | 17.26% | 0 |Step Type|
| `cynara` | 205 | 300 | 1652 | 1648 | 1652 | 4 | 0.24% | 0 |Flat|
| `AppProcA` | 2724 | 300 | 1212 | 1212 | 1216 | 4 | 0.33% | 0 |Flat|
| `systemd` | 1 | 300 | 1056 | 1124 | 1148 | 24 | 2.27% | 0 |Flat|
| `enlightenment` | 258 | 300 | 792 | 888 | 2744 | 1856 | 234.34% | 1 |Sputnik.|
| `buxton2d_worker` | 229 | 300 | 760 | 836 | 1212 | 376 | 49.47% | 0 |Step Type|
| `ServiceD` | 1037 | 300 | 180 | 180 | 588 | 408 | 226.67% | 0 |Step Type|

The only events that fell to the threshold were:

|Objective| PID |Peak Time|Valley Time|Peak Valley|Baselines|Operating relationships|
|---|---:|---|---|---:|---:|---|
| `enlightenment` | 258 | 23:20:23.767 | 23:28:17.755 | 2744→2624 kB(120 kB) | 15.15% |Peak in 6.47 s after the channel list is opened; valley is static at the end and more recent operation exceeds 15 s|

When the channel list is open, `enlightenment` goes from 888 kB to 2744 kB,
`ServiceD` went from 180 kB to 588 kB; the latter maintains 588 kB in the remaining window,
Not achieved  10 % Follow-up decrease to baseline. 30  The complete sequence of the three categories of sept-coding can be found in the original list of documents..

## 6. PID Changes and Limitations

- `ServiceH` PID 2869 became unreadable in the sample 35 (23:20:17.773)
  sample  35-37  Total  3  Okay.  `NA` . sample  38  Reconstruct the target with the same name as PID  719 .
  This switch starts with the channel list and returns PID 2869. PID 719 does not collage data with 2869.
- `ServiceH` is tracked by `pgrep -x`; after the process exits, select the first current PID with the same name.
  It therefore indicates continuous observation of the same name loader slot and does not represent the identity of the same process.
- Channel switching, page browsing and manual remote control actions have no automated read-only access available and have not been implemented.
- Content Browser and AppUIF cannot be maintained, so this representative load is mainly a list of channels
  On/off and then static composition.
- 1 MiB anonymous segment rule for `Private_Dirty` is glibc arena, not equivalent to
  Allocator's internal “released bytes”; this task only reports proxy time series.
- The panel clock is about 10 s deviation from the host clock; the event corresponds to the single panel end time.

## 7. Original file

- `board_results/product_release_ratio_timeseries_20260814/raw/timeseries.tsv`
  (3000 line of official original sequence; SHA-256
  `0939ac419365971117b2ddbf6720339d92de175ade771bad344dd20729d63af5`)
- `board_results/product_release_ratio_timeseries_20260814/derived/summary_30s.tsv`
  (30 s Aggregation: Medium, Min, max)
- `board_results/product_release_ratio_timeseries_20260814/derived/peak_valley.tsv`
- `board_results/product_release_ratio_timeseries_20260814/derived/drop_events.tsv`
- `board_results/product_release_ratio_timeseries_20260814/derived/pid_changes.tsv`
- `board_results/product_release_ratio_timeseries_20260814/raw/all_process_baseline.tsv`
- `board_results/product_release_ratio_timeseries_20260814/raw/targets.tsv`
- `board_results/product_release_ratio_timeseries_20260814/raw/operations.log`
- `board_results/product_release_ratio_timeseries_20260814/raw/identity_environment.txt`
- `board_results/product_release_ratio_timeseries_20260814/raw/collection_meta.txt`
- `board_results/product_release_ratio_timeseries_20260814/raw/cleanup_evidence.txt`

## 8.

Finalization of the original review:

```text
AppC: not running
AppA: not running
AppE: not running
TMP_AFTER
TMP_ABSENT
IDENTITY_POST
6.12.60
armv7l
PRETTY_NAME="<PRODUCT_IMAGE>"
BUILD_ID=<PRODUCT_BUILD_ID>
CLEANUP_DONE
```

The board `/tmp/product_release_ratio_20260814` has been deleted and SSH Control Master has been closed.
No package installed, no binary pushed, no debugger injected, no service restarted, no configuration modified.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/product_release_ratio_timeseries.md)
