# RPI 4 New LLVM mirror S 2 Periodically reproduced

- Implementation date: 2026-08-31 (host CST; board UTC+ 09:00)
- Target board: `<TEST_BOARD_IP>`, only SDB/ 26101; identity confirmed by triple door, not boarded by address
- Mirror: Tizen 11 United, `tizen-unified-toolchain_20260814.092727_tizen-headed-armv7l`
- glibc:`glibc-2.40-1.6.armv7l`
- Scope: S 2 only; `mixed` and `medium-only` each, 8 cycle, no trim; not implemented S 3/ S 4
- Full original: only left in local `board_results/cyclic_profile_replication_s2_20260831/` and not in open repository
- Publicly compact evidence: [`data/raw/cyclic_profile_replication_s2_20260831/`](../data/raw/cyclic_profile_replication_s2_20260831/)
- Open re-use harness: [`tools/runners/cyclic_s2_20260831/`](../tools/runners/cyclic_s2_20260831/); keep frozen loads and classified calibres and fill in fail-closed sampling, initial governor door and input order validation prior to publication, and execute/ issue copies to be found in README

> ** 2026-09-01 Award Retrospect (retention of original text at the time of implementation of this report):** Subsequent F 2/F 3 Audit Recognition of Products
> The old `ServiceA` `19.683240 s fall_edge` is a bit of a false reflection of the minimal value of the tail window; officially completed agent as
> For the first time since the Peak, `PD <= valley + 5% × (peak−valley)` has been observed
> `5.223693–8.910626 s` Upper bounds. Meanwhile, products
> Periodic PD drop has been returned automatically. This is L 6 counter-sign. Therefore, in this report, "Pm waits between two S3 options"
> The award's status has been closed: both old options are not accepted, S 3 is invalid; this time S 2 data is reserved as
> "About 6.4 MiB free enters rest/unsorted and PD does not drop" bin presence on the baseline, no longer
> Request replicating product PD Peak Valley. > [`cyclic_fall_mechanism_attribution_v2_20260901.md`](cyclic_fall_mechanism_attribution_v2_20260901.md).

## 1. Summary of conclusions

1. ** The front door, health enforcement and recycling syntax have been passed.** Kernel, architecture, BUILD_ID, glibc RPM, Memtotal are in line with 2026-08-31 baseline; each of the two tranches is run only once, and each bench/sampler is `RC=0`; two JSONs are deciphered and frozen fields match item by item, and 64/64 copies of XML are deciphered. The dmesg is the same, zram is not used, major value is 0 during operation.
2. ** The time-sequence executioner reproduces the configuration rhythm. ** The median number for `mixed` is `3.400143/19.702730 s`, `medium-only` is `3.400151/19.702684 s`, close to the `3.4/19.7 s` configuration. The code does not have an independent record of the actual measurement of the Peak sleep; the configuration is still `4.7 s` and the configuration cannot be used as an independent measurement.
3. **M 7 passed.** About 6.4 MiB payload is indeed released to the PTmalloc rest/ unsorted: rest/ unsorted increment of `mixed` is `6,447,939/6,443,936.5 B` and `medium-only` is `6,538,240/6,541,228 B`. The valley in XML clearly appears unsorted.
4. **S 2 product image does not exist.** Neither internal phase snapshots nor external 1 s s-calibre sequences have observed a drop in glibc-heap Private_Dirty; the median values for both sets of peak reduction are `-8 kB`, i.e. Valley is about 8 kB, which is a sample scale for the boundary. The decline can be identified along `0/16` in the external sequence 16. This does not correspond to the median values of `6212 KiB` Valley on the product board `ServiceA` and `19.683 s` measured declines.
5. **S 3 should not run directly under the freeze scenario.** The current load can verify the “progressive free access to bins” and the time series for execution, but does not reproduce the product S 3 is intended to represent PD valleys. If you run directly S 3, it can only be explained that the trim scan that synthesizes the bin presence for this purpose cannot be interpreted as a certified `ServiceA` image. Whether this abbreviation is accepted or the S 2 proxy program is first revised and a PM ruling is required; this wheel does not have a reference or a run-off based on the results of the first round.

## 2. Pre-doors and discipline

### 2.1 SDB and host determination

The client on this machine is:

```text
Smart Development Bridge version 4.2.25
```

Each panel shell command is kept by the remote self-storage `$?`, the output `RC=` and the only `DONE/FAIL` sign; host does not use the SDB's own exit code to determine. The first `uname -r` query returned to `RC=0 / DONE_UNAME_R`, but the host packaging initially did not remove CRLF from the SDB, and thus it is conservatively stopped; it is amended to run completely from the identity door starting after removing `\r` only on the host side. This event occurs before writing or loading on any board.

### 2.2 Original Triple Identity

```text
$ sdb shell uname -r
6.12.80-arm-rpi4-v7l
RC=0
DONE_UNAME_R
```

Hard Item a contains `rpi4`.

```text
$ sdb shell uname -m
armv7l
RC=0
DONE_UNAME_M
```

Hard Item b is strictly `armv7l`.

```text
$ sdb shell cat /etc/os-release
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
```

BUILD_ID is fully consistent with the baseline report.

### 2.3 Environments Not Floating Original

```text
$ sdb shell rpm -q glibc
glibc-2.40-1.6.armv7l
RC=0
DONE_GLIBC_RPM

$ sdb shell "awk '/^MemTotal:/ {print}' /proc/meminfo"
MemTotal:        8117408 kB
RC=0
DONE_MEMTOTAL
```

The two are identical to [`board_baseline_llvm_image_20260831.md`](board_baseline_llvm_image_20260831.md), and the front door determines `PASS`.

## 3. Binary, directory and governor

Freezing candidate exists but SHA does not match and is therefore not used. Rebuild from the same `alloc_bench.c` according to `tools/alloc_bench/README.md`:

|Item|Value|
|---|---|
|Freezing Expectations SHA-256| `314201e1d570fa03740ca0bf9823a73c9fa2403621279646f2174ffeb401c680` |
|Current candidate SHA-256| `0c27428044d4b283b2186938e724ecab834dc5f26462c40893db5274d4beaa40` |
| source SHA-256 | `93617220c8e1f0b4e988815a7210004d8296272ae11a733590cf859ef6e4e85d` |
|Compiler| `armv7l-tizen-linux-gnueabi-gcc (Tizen GCC 14.2.0 20240801 1.2) 14.2.0` |
| scratch root | `<GBS_SCRATCH_ROOT>` |
| flags | `-std=c99 -O2 -g -Wall -Wextra -Werror -D_GNU_SOURCE -O2 -g -pthread` |
|New products.|ELF 32 -bit ARM EABI 5, dynamic link, interpreter `/lib/ld-linux.so.3`, with debuginfo|
|New SHA-256| `dca27ec8a027356c3eea2962d936d06e688351499ce56a7c66aa69cd1ea761fd` |
|Board SHA-256| `dca27ec8a027356c3eea2962d936d06e688351499ce56a7c66aa69cd1ea761fd` |

The new SHA, unlike the frozen value, is the permitted “missing or inconsistent reconstruction” branch; this report does not reproduce it as the byte of the frozen product. The table of contents of the board is `<TEST_BOARD_WORKDIR>`, located in `/opt/usr`; confirmation does not exist before creation, and post uploading post/ post upload is consistent. Before running `/opt/usr` has some `111G` available.

4 Nuclear governor both original and restored state:

```text
/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor=schedutil
/sys/devices/system/cpu/cpu1/cpufreq/scaling_governor=schedutil
/sys/devices/system/cpu/cpu2/cpufreq/scaling_governor=schedutil
/sys/devices/system/cpu/cpu3/cpufreq/scaling_governor=schedutil
```

The controller is in trap Inclusion and review after entry into force  4  Both  `performance` , End of period trap Write back and review  4  Both  `schedutil` .host An independent read-only review is conducted before the pull and after the de-catalogue is removed, both  `schedutil` .

## 4. Freezing loads and external calibres

Only `--profile` is changed in the two tranches, with the common parameter word for word:

```text
--threads 4 --seed 20260814 --live-set 512 --idle-release 50
--release-order high --touch-full --cycles 8 --cycle-rise 3.4
--cycle-peak 4.7 --release-duration 19.7 --cycle-valley 20
--trim-at none --warmup 0
```

No `malloc_trim`, `MADV_PAGEOUT` or S 3 probes were called. The PID was obtained immediately after each set of bench started, running the 1 s `/proc/PID/smaps` sample in parallel until the process was withdrawn. The classification board is repeated word for word with the collarator / `reclaim_probe` caliber:

- (b) The mapping of `[heap]`, or `rw-p`, unknown, starting at 1 MiB, and the length `<= 1 MiB`, which is included in the glibc head;
- The rest of the written anonymous maps are included in the other-anon;
- The rest of the map is included in file-backed.

The two sets of data points for 383, covering approximately 383 s, deadline overrun, are 0. External cycle-by-period values are divided by frozen phase window: the maximum value of 4.7 s window after taking `rise` and the minimum value of the 20 s window after taking releave; this avoids the forced search of the mountain valley by ex post-movement when “no decline along”. The complete 1 s series remains locally and the open warehouse only maintains a cycle-by-cycle list.

## 5. Eight-cycle cycle-by-cycle results

Memory units are kB; `P-V` is peak less valley. Internal values are from the JSON phase boundary; external values are from the independent 1 smaps sequence.

### 5.1 mixed

|Cycle|Internal pek / valley / P-V|External Peak / Valley / P-V|rise|Releasing|
|---:|---:|---:|---:|---:|
| 1 | 11568 / 11596 / -28 | 11576 / 11596 / -20 | 3.400109 s | 19.702533 s |
| 2 | 12904 / 12916 / -12 | 12904 / 12916 / -12 | 3.400116 s | 19.702629 s |
| 3 | 13444 / 13456 / -12 | 13448 / 13456 / -8 | 3.400142 s | 19.702762 s |
| 4 | 13684 / 13692 / -8 | 13684 / 13692 / -8 | 3.400930 s | 19.702681 s |
| 5 | 13692 / 13692 / 0 | 13692 / 13692 / 0 | 3.400142 s | 19.702821 s |
| 6 | 14052 / 14060 / -8 | 14052 / 14060 / -8 | 3.400246 s | 19.704530 s |
| 7 | 14060 / 14060 / 0 | 14060 / 14060 / 0 | 3.400145 s | 19.702711 s |
| 8 | 14256 / 14264 / -8 | 14256 / 14264 / -8 | 3.400161 s | 19.702748 s |

The median number of peak reduction valleys: internal `-8 kB`, external `-8 kB`. Valley is `11596 -> 12916 -> 13456 -> 13692 -> 13692 -> 14060 -> 14060 -> 14264 kB`, R 1  ⁇ R 8 is `+2668 kB`, not down and not down.

### 5.2 medium-only

|Cycle|Internal pek / valley / P-V|External Peak / Valley / P-V|rise|Releasing|
|---:|---:|---:|---:|---:|
| 1 | 11692 / 11716 / -24 | 11700 / 11716 / -16 | 3.400106 s | 19.702640 s |
| 2 | 12084 / 12092 / -8 | 12084 / 12092 / -8 | 3.400138 s | 19.702719 s |
| 3 | 12688 / 12708 / -20 | 12692 / 12708 / -16 | 3.400234 s | 19.702653 s |
| 4 | 12788 / 12796 / -8 | 12788 / 12796 / -8 | 3.400153 s | 19.702756 s |
| 5 | 12796 / 12796 / 0 | 12796 / 12796 / 0 | 3.400131 s | 19.702715 s |
| 6 | 12828 / 12836 / -8 | 12828 / 12836 / -8 | 3.400169 s | 19.702651 s |
| 7 | 12836 / 12836 / 0 | 12836 / 12836 / 0 | 3.400163 s | 19.702646 s |
| 8 | 12836 / 12836 / 0 | 12836 / 12836 / 0 | 3.400149 s | 19.702726 s |

Medium peak reduction: internal `-8 kB`, external `-8 kB`. Valley is `11716 -> 12092 -> 12708 -> 12796 -> 12796 -> 12836 -> 12836 -> 12836 kB`, R 1  ⁇ R 8 is `+1120 kB`, also unlatchable.

### 5.3 phase time explanation

|caliber| mixed | medium-only |Configuration/product reference|Decision|
|---|---:|---:|---:|---|
|JSON risk median| 3.400143 s | 3.400151 s |3.4 s/ Product 3.406 s|Implementation rhythms are back.|
| peak sleep |No independent timing|No independent timing|4.7 s/ Product 4.682 s|We can only confirm the configuration. We can't claim to be realistic.|
|JSON releasing median| 19.702730 s | 19.702684 s |19.7 s/ Product 19.683 s|Free Retune|
|External PD falling 90 % Peak Belt| 0/8 | 0/8 |Product 8/8|Unrecovered|
|External PD Peak Belt|Every cycle with excursion is at least 43 – 44 s, right deleted|Same Left|Medium product 4.682 s|Not repeated; no subsequent decline|
|External PD Decline Along|Not observed|Not observed|Medium product 19.683 s|No recurrence; cannot be replaced by the free length of 19.703 s|

The external 10 % 90 % rises almost equally to 4.0 s; the subsequent re-use of extracursion is small or zero due to dirty pages and built arena in the previous cycle, 10 % 90 % is only about 1 – 2 s or undefined. The formal judgement uses internal pacing to certify time series execution, external sequence proof PD shapes, which are not used.

## 6. Compared with Board ServiceA

|Indicators|Product board ServiceA| mixed S2 | medium-only S2 |Offset|
|---|---:|---:|---:|---|
|glibc Peak valley median| 6212 KiB | -8 kB | -8 kB |Both tranches are low 6220 kB; real down to zero|
| rise | 3.406 s | 3.400143 s | 3.400151 s |`-0.006 s`, pacing close|
| peak band | 4.682 s |No Decline,  ⁇  43 – 44 s Right Delete|Same Left|Shape does not match|
| fall | 19.683 s |no PD downside;free is 19.702730 s|no PD downside;free is 19.702684 s|Free beat close but memory response missing|
|8-wheel bottom change|P 0  ⁇ R 8 `+788 kB`, unrestricted and monotonous| R1→R8 `+2668 kB` | R1→R8 `+1120 kB` |`+1880/+332 kB` with two unbroken slots|
|M 7 Release to bins|It's not a product board boundary.|6.44 MB rest/unsorted|6.54 MB rest/unsorted|Synthetic Load Semantics Set|

Before the first cycle, the S 2 process has not yet established a permanent live room, so if R 1 Start is counted to R 8 valley, the initial increase will be greater; in order to avoid mixing first-time ponds into the bottom of the eight-wheeled valley, the table above uses R 1 valleyR 8 valley. Even with this more conservative calibre, the mised bias is clear.

The current round does not modify `live-set`, distribution, release scale, sequence, length or any other parameter based on deviations, nor does it run back.

## 7. M 7: unsorted/rest direct evidence

Both `m7_rest_delta_bytes` and `m7_unsorted_delta_bytes` are positive for the 8 cycle. Excerpts from the first cycle XML:

```xml
<!-- mixed peak, top level -->
<total type="rest" count="10" size="132757"/>
<!-- mixed valley, arena examples -->
<unsorted from="1033" to="859497" total="1346737" count="17"/>
<unsorted from="1033" to="866593" total="1435741" count="13"/>
<!-- mixed valley, top level -->
<total type="rest" count="67" size="6020134"/>
```

Corresponds to JSON: rest `+5,887,377 B`, unsorted `+5,742,148 B`.

```xml
<!-- medium-only peak, top level -->
<total type="rest" count="17" size="168692"/>
<!-- medium-only valley, arena examples -->
<unsorted from="557441" to="1026537" total="1583978" count="2"/>
<unsorted from="663057" to="1018345" total="1681402" count="2"/>
<!-- medium-only valley, top level -->
<total type="rest" count="17" size="6473348"/>
```

Correspond JSON:rest  `+6,304,656 B` , unsorted  `+6,299,880 B` .It proves.  `free`  It did happen and entered. allocator bins. It explains why it’s not. PD ”Down” cannot be miscalculated. release Command not executed.

## 8. Operating health, integrity and clean-up

|Item| mixed | medium-only |Decision|
|---|---:|---:|---|
| bench / sampler RC | 0 / 0 | 0 / 0 | PASS |
|External Sample / Overrun| 383 / 0 | 383 / 0 | PASS |
|JSON / Periods| parse PASS / 8 | parse PASS / 8 | PASS |
| XML | 32/32 parse PASS | 32/32 parse PASS | PASS |
| bench stderr | 0 B | 0 B | PASS |
|External sampler stage| 0 B | 0 B | PASS |
|RISE MINFLT TOTAL (JSON)| 3750 | 3399 |Recorded|
|External Header Minflt increment| 3726 | 3403 |Consistent with internal volume|
| majflt | 0 | 0 | PASS |

Dmesg is 43,475 B, 567 line, SHA-256 is `a1ee606bb78db7edfef06bb45a26241a9fcb4252e173bb3b9e1e2c2d9f6bab73`, the file is the same bytes, so the increment is empty and no OOM/LMK evidence has been added.

Zram `mm_stat` is the same text. Disable by kernel field order, the following is: orig data `4096 B`,
compressed data `74 B`, total memory `4096 B`, memory limit `0 B`, peak memory
`4096 B`, the rest of the same pages/pages used/ huge pages/huge pages since are `0`.

The `/proc/swaps` of `/dev/zram0` is used by the Used to be `0 kB`.

The panel generated manise covers 102 files; `102/102` SHA-256 verification was approved after thust pulls back. Two JSON sizes are 15,927/16,176 B and two external sequences are 39,337/38,954 B. The true path of the job directory is not resolved until JSON/XML/ series and health evidence is complete and deleted; the subsequent review directory does not exist and 4 has all `schedutil`. No packages installed/ deleted, no `sdb root on` has been executed.

## 9. Host caliber limit

Following the limitation of 08-14 report: the existing 1 MiB isna inspired to include pthread map into `other-anon`, `glibc-heap PD` in the post calibration cannot be used as proof for replicating product images. The locator layout isna is not the same as the armv 7 l Tizen, and the host3 classification is used only for the exposure calibration limit, not as a curve. The formal judgement only uses internal phase sampling and independent 1 smaps sequences on board this wheel armv 7 l.

The same inspirational style is used for internal and external calibres on this wheelboard, but there are methodological limitations: 1 s external sequences are disintegrating; `malloc_info()` and internal `/proc` reading is located at the phase boundary, creating a small amount of time package; Private_Dirty describes only the page state, which cannot be equated to live payload or trim bytes alone. The above limitation does not change the direction of “16 cycles without recognition of PD drops”.

## 10. Final judgement and PM award

### Is 10.1 S 2 established

**Not valid.** The freeze load was accurately executed on the plate. rise/free rhythm, and M 7  Proof of contract  6.4 MiB  Entered every cycle rest/unsorted. But the core contract - the recurrence  `ServiceA`  `6212 KiB` (About  `6.07 MiB` )glibc PD Peak Valley and the Joo  19.7  s PD Decline — failure in both internal and external calibres. So we can’t take the current. S 2  Mark as a valid proxy for the productboard cycle.

### 10.2 S 3 Can you run directly?

** Can not run directly in the original semantic of the freeze.** PM is required to rule on the following deviations:

1. Whether to accept S 3 downgrade to “approximately 6.4 MiB bin's composite trim timing scan with a gradual free presence” and expressly not to claim to be reproducing PD images;
2. Or we can fix it first. S 2  Agency contracts/Parameters, run again with another round of approval S 2 . The results of this round shall not be used for on-site engagement..
3. Regardless of which path is chosen, S 4 `mixed / medium-only` release of the new mirror will still need to be reruned; the historical `53.55% / 50.60%` does not recover to the same threshold.

## 11. Index of evidence

- [`run_record.txt`](../data/raw/cyclic_profile_replication_s2_20260831/run_record.txt): Identity, construction, freezing parameters, number of attempts, manifest and clean-up doors.
- [`internal_cycles.tsv`](../data/raw/cyclic_profile_replication_s2_20260831/internal_cycles.tsv): 16 internal phase cycles, duration, M 7 and faulters.
- [`external_cycles.tsv`](../data/raw/cyclic_profile_replication_s2_20260831/external_cycles.tsv): External valleys and signal determinations derived from fixed phase windows.
- [`summary.json`](../data/raw/cyclic_profile_replication_s2_20260831/summary.json): Summary of medians and trends in the two tranches.
- [`m7_xml_excerpts.txt`](../data/raw/cyclic_profile_replication_s2_20260831/m7_xml_excerpts.txt): Direct extract from XML for the first cycle.
- [`health_summary.txt`](../data/raw/cyclic_profile_replication_s2_20260831/health_summary.txt): dmesg, zram, fault and stderr compact on health evidence.

Full original JSON, 64 XML, two 1 s full sequences, command logs, extracting manifest, dmesg snapshots and construction logs are located only in local `board_results/cyclic_profile_replication_s2_20260831/` and not in open storage.

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/cyclic_s2_board_replication_20260831.md)
