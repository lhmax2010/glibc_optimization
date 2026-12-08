> Public archive note: application/process names are aliases. Host-side paths are sanitized; board runtime paths are retained. The frozen test-image BUILD_ID is intentionally public for reproducibility. Selected compact evidence is published under `data/raw/`; complete raw board evidence remains local and is available on request.

# TV Board Environmental Baseline Reconnaissance 3 and glibc Optimization Levels

- Date collected: 2026-08-06 (Asia/Shanghai)
- Target: `<PRODUCT_BOARD_IP>`
- RPI 4 Contrast: `<TEST_BOARD_IP>:26101`
- workspace:`<WORKSPACE>`
- Original evidence root directory: `board_results/tv_recon3_20260806/`
- Operating boundary: TV did not install packages, did not push or execute external ELF, did not restart service, did not modify the permanent configuration; only a copy of the `/bin/true` path, `/etc` writing probes and tmpfs balloons was executed with read-only detection and immediate deletion.

## 1. Board self-inspection

|Item|TV `.26`|RPI 4 `.25`|
|---|---|---|
|Identity door.| `IDENTITY_OK=PRODUCT_BOARD_NOT_RPI4_NOT_UNIFIED_DEV` | `IDENTITY_OK=RPI4_25` |
| `uname -r` | `6.12.60` | `6.12.80-arm-rpi4-v7l` |
| OS | Tizen `10.0.0 (<PRODUCT_IMAGE>)` | Tizen `11.0.0 (Tizen11.0/Unified)` |
| Build ID | `<PRODUCT_BUILD_ID>` | `<TEST_IMAGE_A>` |
|Structure| `armv7l` | `armv7l` |

All TV collection scripts read `uname -r` and `/etc/os-release` before the first collection; `rpi4` and `unified-dev` exited as 97/98 respectively. Evidence: `product_board/final_pull/tv_recon3_product_board/identity.out` and `test_board/remote/identity.out`.

## 2. Group G:glibc

### 2.1 G 4 Conclusion

|Object|Compiler|Optimization level|Basis of determination|Confidence|
|---|---|---|---|---|
|TV Product Board `.26`| Tizen GCC 14.2.0 | **`-O2`** |G 1   `.comment`  Give GCC  14.2.0 . G 2  RPM  `%{OPTFLAGS}`  Directly  `-O2` . G 3  To Local O 2 /Os Composite distance,  `0.3284%` / `13.4500%`|High. Optimistic ratings have direct evidence.|
|RPI 4 Product Board `.25`| GNU GCC 14.2.0 | **`-O2`** |libc self-report GCC 14.2.0; RPM `%{OPTFLAGS}` directly contains `-O2`; bytes other than 20-byte Build ID and 4-byte debuglink CRC, consistent with workspace O 2 libc|High. Optimistic ratings have direct evidence.|
|Workspace O 2 Build| GNU GCC 14.2.0 | **`-O2`** |The `malloc.c` actual command and debuginfo `DW_AT_producer` of the GBS contain the final `-O2`|High|
|Workspace Os Build| GNU GCC 14.2.0 | **`-Os`** |The `malloc.c` actual command and debuginfo `DW_AT_producer` for GBS displays the back-up `-Os`; GDS RC=0 and is packaged|High (see G3 build deviation)|

### 2.2 G 1 Direct ELF evidence

|Object|File Dimensions| Build ID | `.comment` | `.GCC.command.line` |Debug/sign status|
|---|---:|---|---|---|---|
| TV libc | 1,453,496 B | `3ae1c54ac466fc89a8033bac6e7c6253cf00942a` | `GCC: (Tizen GCC 14.2.0 20240801 1.3) 14.2.0` |does not exist|`file` determination stripped; no `.symtab`|
| TV loader | 180,600 B | `212a232b44489198c04abc35da2bba8272d48d12` |Ibid.|does not exist|stripped;no `.symtab`|
| RPI4 libc | 1,450,052 B | `2d4df69000f90d393c8841cdc9b97b8ff4702a8e` |does not exist|does not exist|stripped; retaining `.gnu_debuglink`|
| RPI4 loader | 187,708 B | `09c3cff0ccb843a6ba92ff3e1f39f163c4682687` |does not exist|does not exist|stripped; retaining `.gnu_debuglink`|

TV product libc actually retains `.comment`, although stripped; "product libc no `.comment`" is not valid on this mirror. Original: `G/product_board_g1_host.out`, `G/test_board_g1_host.out`.

### 2.3 G 2 Packet and Build Evidence

|Item| TV `.26` | RPI4 `.25` | workspace |
|---|---|---|---|
| RPM | `glibc-2.40-1.12.armv7l` | `glibc-2.40-3.12.armv7l` | `glibc-2.40-0.armv7l` |
| Source RPM | `glibc-2.40-1.12.src.rpm` | `glibc-2.40-3.12.src.rpm` | `glibc-2.40-0.src.rpm` |
|`%{OPTFLAGS}` Start| `-O2 -fno-inline-functions ...` | `-O2 -fno-inline-functions ...` |Spec Post `-O2`|
| CPU flags | `-mtune=cortex-a53 -march=armv8-a+crc` | `-mtune=cortex-a8 -march=armv7-a` | `-mtune=cortex-a8 -march=armv7-a` |
|Corresponding debuginfo|not installed;no repo configuration/package manager on board|Not installed; no corresponding product found repo|O 2 / Os debuginfo successfully packaged|

The `malloc.c` command for workspace O 2 contains `... -O2 ... -O2 ...`; Os commands contain `... -O2 ... -Os ...` and the optimization that appears after it takes effect. O 2 / Os DRARF programer records `-O2 -O2` and `-O2 -Os` respectively. Evidence: `G/g2_workspace_o2_compile_commands.out`, `G/g2_workspace_os_compile_commands.out`.

### 2.4 G 3 Discrepancies

|Object|Documentation B| `.text` B | `.rodata` B |Dynamic Functions|Dynamic Function Dimensions and B|Average B|
|---|---:|---:|---:|---:|---:|---:|
|TV Products| 1,453,496 | 1,133,824 | 123,157 | 3,003 | 606,980 | 202.125 |
|RPI 4 Product| 1,450,052 | 1,136,672 | 122,805 | 3,003 | 609,056 | 202.816 |
| workspace O2 | 1,450,052 | 1,136,672 | 122,805 | 3,003 | 609,056 | 202.816 |
| workspace Os | 1,282,064 | 975,768 | 116,436 | 3,003 | 541,668 | 180.376 |

|Functions| TV | RPI4 | workspace O2 | workspace Os |
|---|---:|---:|---:|---:|
| `malloc` | 900 | 912 | 912 | 668 |
| `free` | 292 | 292 | 292 | 200 |
| `calloc` | 1,108 | 1,120 | 1,120 | 784 |
| `memcpy` | 784 | 784 | 784 | 784 |
| `strlen` | 220 | 220 | 220 | 220 |
| `_int_malloc` |Stripped/not desirable|Stripped/not desirable| 4,052 | 3,396 |
| `_int_free` |Stripped/not desirable|Stripped/not desirable| 1,052 | 968 |

Distance definition: Four-equivalent averages of the MAPE of file size distance, `.text` distance, dynamic function size and distance, and five export sign functions.

|Objective|Candidates|File Distance|`.text` Distance|Dynamic Functions and Distances|Symbol Functions MAPE|Composite Distance|
|---|---|---:|---:|---:|---:|---:|
| TV | workspace O2 | 0.2369% | 0.2512% | 0.3420% | 0.4833% | **0.3284%** |
| TV | workspace Os | 11.7945% | 13.9401% | 10.7602% | 17.3053% | **13.4500%** |
| RPI4 | workspace O2 | 0.0000% | 0.0000% | 0.0000% | 0.0000% | **0.0000%** |
| RPI4 | workspace Os | 11.5850% | 14.1557% | 11.0643% | 17.6522% | **13.6143%** |

RPI 4  and workspace O 2  `cmp -l`  Only  24  bytes of difference: 20 -byte Build ID and  4 -byte  `.gnu_debuglink`  CRC. No difference between the section and dynamic symbol dimensions.TV and workspace CPU flags, release It’s not the product branch, so... G 3  Yeah. TV It’s a presumption.. G 2  Directly proven TV is O 2 .Original Table: `G/fingerprint_metrics.tsv` ,  `G/fingerprint_distances.tsv` ,  `G/test_board_vs_workspace_o2_raw_diff.out` .

**G 3 Build deviation:** pure `-Os` failed to build the link for the first time at Tizen-only `libnss_optfiles.so`, and the hidden symbol `__feof_unlocked` was not defined. The final successful construction in the temporary line is to use only the same connection within the same file for the `DATAFILE_PREFIX_PATH` branch `__feof_unlocked_body`; the normal `nss_files` branch and libc main logic is unchanged. The complete deviation is reserved for `F/g3_os_pure_build_failure_excerpt.out` and `F/g3_os_local_build.patch`. The successful command is:

```text
/usr/bin/time -v gbs -c <WORKSPACE>/gbs.conf build -A armv7l -B <WORKSPACE>/tmp/GBS-ROOT-RECON3-OS --include-all --define '_smp_mflags -j8'
```

Successfully tried `4:48.42`, RC = 0; main RPM and debuginfo are generated. Not installed, not boarded.

## 3. Group E:glibc Identity and Mechanisms

The channel is SSH root, no PTY; commands to re-direct to `/tmp/tv_recon3_product_board/` and to pull back with SCP. E 1 = `/usr/lib/libc.so.6`, E 2 = `rpm -q/qi/--qf`, E 3 = `/usr/lib/ld-linux.so.3 --list-tunables`, E 4 = `ls/sha256sum` and execute `file/readelf/nm` at host.

|Item|TV `.26` fact|Unlocked Track B Decision|
|---|---|---|
|E 1 Run Version| glibc 2.40, `Compiled by GNU CC version 14.2.0` |Fixed product libc master version and compiler|
|E 2 bag identity|Releasing `1.12`, unlike RPI 4 `3.12`, workspace `0`|PG 1 has to be measured by branch of product, not carrying rebase scenario|
| E3 tunables |`arena_max`, `mmap_threshold`, `trim_threshold` and `pthread.stack_cache_size` are all listed by loader; status Cache default `0x2800000`|These tunables are registered in the product loader|
| E4 dlconf |`/run/dlconf.dat` does not exist|TV Current steady state does not have a running time file|
| E4 strip |libc/ loader stripped but retained `.comment`; no `.symtab`|Internal function size not read directly from product ELF|

Command: Execute libc, `rpm -q/qi/--qf`, loader `--list-tunables` on board; ELF was deciphered by host `readelf/file/nm` after SSH pull. Original text: `product_board/final_pull/tv_recon3_product_board/e1_e2_package.out`, `e3_tunables.out`, `e4_artifacts.out`.

## 4. Group A: Channels and Implementation Strategies

|Item|Channels and Commands|Result|Unlocked Track B Decision|
|---|---|---|---|
| A1 SSH | SSH 22, `ssh -T root@<PRODUCT_BOARD_IP>` |root is available; authentication is `keyboard-interactive`, no PTY; default public key does not match|Long collection using SSH stdin with real exit code|
|A 1 SDB retreat|host TCP/SDB detection|`26101` connection reused, SDB does not list `.26`|This round can't rely on SDB to retreat.|
|A 2 UP path|Boarded `/bin/true`|`/root` RC = 0; `/tmp` and `/opt/usr/home` RC = 126, `Operation not permitted`; deleted|Only `/root` on signed board is confirmed by this probe; external ELF is not tested|
|A 3 tool| `command -v` |`systemd-run setsid nohup awk sed grep od dd rpm systemctl journalctl pmap` exists; `readelf nm` is missing|Long sample separated from SSH required tools exist; ELF analysis must host|
| A4 `/etc` | `touch /etc/.wtest && rm` |Success. The probe has been deleted.|Drop-in Enduring Drop-in write permission confirmed|

## 5. Group B: Memory, Recovery and PSI

The passages are all... SSH root, None PTY, Output drops file on board and pulls back.B 1 = `cat /proc/meminfo /proc/swaps` ,  `free` , Read swappiness/zram. B 2 = `cat /proc/1/smaps_rollup` . B 3 =Read overcommit, THP, CPU/governor, thermal, PSI,  `df /dev/shm` . B 4 =Read  `/etc/ServiceR/*.conf`  and ServiceR journal. B 5 = `dd`  In  `/dev/shm`  Add and read in single file slots PSI/MemAvailable/dmesg.

|Item|TV `.26`|Unlocked Track B Decision|
|---|---|---|
| B1 RAM |`MemTotal=1,599,416 kB`;initial `MemAvailable=986,248 kB`|Mark pressure ratio to this panel capacity|
| B1 swap |`/dev/zram0`, total 1,039,320 kB, used 48,268 kB; `swappiness=100`|L 6 default may involve zram swap, cannot be preset for only a few fault|
| B2 rollup |`/proc/1/smaps_rollup` readable with `Private_Dirty=2,384 kB`|The funnel can be used|
| B3 VM/THP |`overcommit_memory=1`;THP directory does not exist|Fixed RAC variable;THP does not constitute this mirror AC variable|
| B3 CPU |4 CPU, online `0-3`; four cores are `performance` and the list available is only `performance`|base = 4; no change|
| B3 thermal |`/sys/class/thermal` does not exist|No mother-zone competitor available|
| B3 shm |799,708 kB, always used 2,508 kB and used before detection 797,200 kB|40 % balloon target less than shm available|

### B 5 PSI Curve

Baseline `MemAvailable=990,900 kB`; maximum target 387 MiB is 40 % of the baseline, below 60 % safety ceiling 580 MiB. The values in the table are the original language of the increase for each tranche.

|Trail|Balloon Target| MemAvailable | PSI some `avg2/avg6/avg10` | PSI full `avg2/avg6/avg10` |LMK Matches|
|---:|---:|---:|---|---|---:|
| 0% | 0 | 990,900 kB | `0.00/0.00/0.00` | `0.00/0.00/0.00` | 0 |
| 10% | 96 MiB | 898,616 kB | `0.00/0.00/0.00` | `0.00/0.00/0.00` | 0 |
| 20% | 193 MiB | 797,060 kB | `0.00/0.00/0.00` | `0.00/0.00/0.00` | 0 |
| 30% | 290 MiB | 695,676 kB | `6.95/3.12/1.99` | `6.32/2.83/1.81` | 0 |
| 40% | 387 MiB | 598,552 kB | `6.95/3.12/1.99` | `6.32/2.83/1.81` | 0 |

After removing balloon `MemAvailable=976,136 kB`, `BALLOON_CLEANUP_OK`. **PSI response window for this probe is 30 %– 40 % **; none of the fourth tranches has a new LMK log match. Original: `product_board/final_pull/tv_recon3_product_board/b5_psi_balloon.out`.

### B 4 ServiceR/LMK Configuration

`/etc/ServiceR/memory.conf`  `[Memory2048]`  Section records: `ThresholdSwap=300 MB` ,  `ThresholdLow=160 MB` ,  `ThresholdMedium=120 MB` ,  `ThresholdLeave=200 MB` ,  `ThresholdExtraMemFree=250 MB` ,  `ThresholdExtraMemAlloc=350 MB` . `[PSI-KILLING]`  Records  `startPSIKillAt=250` ,  `psiTriggerPercent=55` ,  `psiWindowSize=2000000` ,  `swapFreeLowPercentage=10` . `memory_product.conf`  Row only VIP process/app Overwrite. ServiceR journal Selected without printing Memory - The file, so...**Runtime activity slot cannot be confirmed from current evidence**.Original: `product_board/b4_ServiceR_configs.out` ,  `product_board/b4_runtime.out` .

## 6 . Group C:Real process leaps.

The passages are all... SSH root, None PTY.C 0  Unmodified  `docs/tizen_memopt_inventory.sh`  I’m going to take it from the identity claim.  `sh -s`  Execution. C 1 /C 3  Read  `readlink /proc/PID/exe` , cgroup, Parental chain and  `systemctl` . C 2  Use  `cat /proc/PID/smaps`  ♪ Pull back and then be ♪ host Run Existing  `parse_smaps.pl` . C 4 = `systemctl show UNIT -p ...` .All output drops file first and pulls back.

### C0 inventory

- 111 valid process lines; `AT_SECURE=1: 20`, `AT_SECURE=0: 91`, unknown 0; LIVE env hit 0.
- Two.  `/proc/PID/cmdline`  ENOENT Quits process through a period.
- `/proc/4kbtin` is not a channel damage: it is a read-only proc node that actually exists within the core of the product and is a non-PID node starting with the only number of `/proc/[0-9]*`. Original: `product_board/proc_glob_check.out`.

### C 1 / C 2 / C 3 Top-RSS and glibc

The table below shows the proportion of the head, which follows the following table: RPI 4 `parse_smaps.pl`: `[heap]` plus 1 MiB alignment, `rw-p`, anonymous and of a length not exceeding 1 MiB, with the total number of Private Ditty.

|RSS ranking| PID | comm | RSS kB |Exe/Papa Tsop| systemd unit | heap+arena kB |Percentage of the total|approximate|
|---:|---:|---|---:|---|---|---:|---:|---:|
| 1 | 2556 | `AppProcB` | 99,116 |`ServiceH`; father preloading launcher pool|None, `init.scope`| 14,872 | 44.5% | 17 |
| 2 | 562 | `AppProcD` | 90,656 |`ServiceI`; father preloading launcher pool|None, `init.scope`| 10,080 | 28.4% | 13 |
| 3 | 572 | `ServiceE` | 73,372 |`ServiceE`; father preloading launcher pool|None, `init.scope`| 7,912 | 40.6% | 11 |
| 4 | 3772 | `AppProcA` | 44,588 |`ServiceH`; father preloading launcher pool|None, `init.scope`| 4,960 | 37.3% | 12 |
| 5 | 265 | `ServiceDisplay` | 42,184 |exe self; father PID 1|None, `init.scope`| 2,936 | 20.4% | 6 |
| 6 | 1048 | `ServiceD` | 38,328 |app ELF; father of preloading launcher pool|None, `init.scope`| 1,948 | 25.5% | 5 |
| 7 | 4042 | `ServiceH` | 35,076 |`ServiceH`; father preloading launcher pool|None, `init.scope`| 3,412 | 31.2% | 11 |
| 8 | 1595 | `ServiceF` | 33,200 |`ServiceF`; father PID 1| `ServiceF.service` | 996 | 14.9% | 4 |
| 9 | 669 | `ServiceC` | 29,552 |`ServiceC`; father PID 1| `ServiceG.service` | 1,072 | 15.7% | 5 |
| 10 | 613 | `ServiceL` | 27,964 |app ELF; father of preloading launcher pool|None, `init.scope`| 964 | 23.7% | 1 |

The current `exe` of these preloading launcher descendants, unlike the father process `ServiceJ`, does not support “pure fork-without-exec”**; they are preloading launcher expansion without per-app system unit. Only `ServiceF.service` and `ServiceG.service` can be injected into the environment independently from Top-10.

Additional original service is of the same calibre: `ServiceV` 33.0 % (928 kB, arena 6), `pulseaudio` 29.6 % (356 kB, arena 3), `ServiceR` 22.8 % (284 kB, arena 6). Full sorting: `product_board/C_glibc_heap_ratios.tsv`; original smaps: `product_board/final_pull/tv_recon3_product_board/C/smaps_retry/`.

### C4 systemd properties

| unit | MainPID | Restart | StartLimit | Watchdog |
|---|---:|---|---|---|
| `ServiceF.service` | 1595 | `always` | 5 / 10s | 0 |
| `ServiceG.service` | 669 | `on-failure` | 5 / 10s | 0 |
| `ac.service` | 654 | `on-failure` | 5 / 10s | 0 |
| `pulseaudio.service` | 1309 | `always` | 5 / 10s | 0 |
| `ServiceR.service` | 2899 | `on-failure` | 5 / 10s | 0 |

No actual restart. Original: `product_board/C4_pull/c4_units.out`, `product_board/C_pull/C/c3_unit_map.out`.

## 7. workspace source/build facts

- HEAD: `8f08a7e30396822a8d969d357822a6ffd56b43fb`, branch `tizen_base`. This is a workspace audit baseline and is not equal to the TV product branch `1.12`.
- `packaging/glibc.spec:329-330` from `%{optflags}` to create BuildFlags and to reset `-O2 -g`.
- Configure: `--enable-add-ons=,libidn`, `--enable-kernel`, `--enable-bind-now`, `--disable-nscd`, `--disable-experimental-malloc`; ARM disabled multi-arch.
- Spec sets `STRIP_KEEP_SYMTAB=*.so*`, but the actual libc board is stripped; workspace statement cannot be extrapolated to the product.
- The package always generates wrongs archive `en_US.UTF-8` . locale The package is in  `build_locales`  Organisation  `/usr/lib/locale/*` (Exclude Foundation  en_US )And the whole...  `%{_libdir}/gconv` .
- Workspace O 2 has built RC = 0; this round Os has built RC = 0. Both are packaged only in host, uninstalled and unboarded.

Evidence: `G/workspace_e5_e6_raw.out`, `packaging/glibc.spec:320-390,529-555,690-824`, `F/g3_os_gbs_build.*`.

## 8. Tripartite comparison (PG 1)

|Item|TV product `.26`|RPI 4 Product `.25`|Workspace Build|Contrast Results|
|---|---|---|---|---|
| glibc | 2.40-1.12 | 2.40-3.12 | 2.40-0 |** Inconsistent**|
| compiler | Tizen GCC 14.2.0 | GNU GCC 14.2.0 | GNU GCC 14.2.0 |The main version is the same, the distribution string is different|
| glibc optimization | O2 | O2 |O 2 baseline; Os comparison|TV/RPI baseline consistency|
| CPU flags | cortex-a53 / armv8-a+crc | cortex-a8 / armv7-a | cortex-a8 / armv7-a |**TV inconsistent**|
| libc Build ID | `3ae1c54a...` | `2d4df690...` | O2 `20bee9a6...`; Os `2467914e...` |** Inconsistent**|
| libc size | 1,453,496 B | 1,450,052 B | O2 1,450,052 B; Os 1,282,064 B |TV is different; RPI/O 2 is the same|
| `.text` | 1,133,824 B | 1,136,672 B | O2 1,136,672 B; Os 975,768 B |TV is different; RPI/O 2 is the same|
| requested tunables |All four exist.|All four exist.|Source/Build Contains|Consistent.|
| `/run/dlconf.dat` |does not exist|Existence, 373 B|spec/code support, host no running state|** Inconsistencies between panels**|
| ELF residue |`.comment` Yes; no debuglink|`.comment` None; there is debuglink|Debuginfo available|** Inconsistent**|

PG 1 clearly inconsistent items are products release, CPU flags, Build ID, libc/ `.text` dimensions, dlconf running mode and ELF residuals; workspace source conclusions cannot replace TV product measurements.

## 9. Decision form

|Decision|Factual findings|
|---|---|
|glibc Optimization level|TV =GCC `-O2`; RPI 4 = GCC `-O2`; workspace baseline = GCC `-O2`|
|UEP Executable Path|The board has been signed ELF to be executed at `/root`; it has been rejected at `/tmp`, `/opt/usr/home`. External/resigned alloc_bench is not tested and cannot be determined|
|PSI Available Window|This time 30 % and 40 % have non-zero PSI and no new LMK matches|
|Top Target Env|Top-10, 2 has independent systemd unit; 7 is preloading launcher and has no per-app unit; `ServiceDisplay` is located in `init.scope`|
|Extra injection into the original unit| `ac.service`, `pulseaudio.service`, `ServiceR.service` |
|glibc stacking top three| `AppProcB` 44.5%, `ServiceE` 40.6%, `AppProcA` 37.3% |
|Drop-in Droppoint|`/etc` succeeded in writing probes; `/run` did not write probes|
| cleanup | `RECON_TMP_CLEAN`, `BALLOON_CLEAN`, `SIGNED_TRUE_PROBES_CLEAN`, RC=0 |

## 10. Comparability statement

The statement of the TV product platform is based on the full GCC `-O2`; the RPI 4 platform is LLVM 22.1.8 `-Os` but glibc is constructed by GCC `-O2`. The direct evidence of this round only supports the GCC/ O 2 identity of the two panels and does not introduce the translation of the platform from libc. Thus, the two plates of real service RSS/PSS/Sex values cannot be extrapolated from one another; this compares to the glibc 2.40 tunable/llocator mechanism that exists in common with this wheel.

## 11. Original evidence location

- TV Full Board File: `board_results/tv_recon3_20260806/product_board/final_pull/tv_recon3_product_board/`
- TV ELF:`board_results/tv_recon3_20260806/product_board/product_elf/`
- TV channel, pull, clean up evidence: `board_results/tv_recon3_20260806/product_board/`
- RPI 4 Side/ELF: `board_results/tv_recon3_20260806/test_board/`
- G 1 / G 2 / G 3 Fingerprint: `board_results/tv_recon3_20260806/G/`
- Os Build Command, Log, Failed and Success Record: `board_results/tv_recon3_20260806/F/`

[Frozen source and exact evidence](https://github.com/lhmax2010/glibc_optimization/blob/demo-v14/docs/tv_recon3_report.md)
