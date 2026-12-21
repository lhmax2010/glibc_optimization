# Task 35 · Late-start RELRO trial on TV-D

**The entry checks passed. The mandatory on-device isolation gate remains unverified.** No candidate was installed, no policy was loaded and no service was restarted. There is no paired estimate of savings for the proposed two-library subset. The absence of a result does not establish a zero benefit.

## Device checks and handoff

| Check | Observation |
| --- | --- |
| Registration | The first shell request matched the registered onboard storage identifier and device-tree model. The kernel reported Linux 6.12.60 on armv7l. |
| Original runtime | Both installed subpackages matched the previous stock list. The loader and libc digests, relative link, resolved target, mode, ownership and labels matched the [Task 34](../task34/README.md) reference. |
| Inventory | The inventory matched for all 314 entries. All 39 expected absences remained. Both package verification outputs matched the original records byte for byte, including the pre-existing diagnostics. |
| USB delivery | All 26 checksum checks passed on the device. The manifest and delivery report matched Task 34 byte for byte. The requested release, patches 0001–0009, loader configuration marker and three empty section differences were confirmed. |
| Exit | The boot identifier was unchanged. Stock digests and layout were checked again. The selection file, cache and previous temporary directories were absent. Ordinary UID 5001, targeted disconnect and release of both locks were confirmed. |

No rollback transaction was necessary. No reboot, runtime replacement, label change, cache population, playback or new memory capture occurred. The shared transport remained available.

## What the upstream implementation explains

The [Task 34 observations](../task34/README.md#direct-checks-and-stop-decision) are consistent with the public Linux stable tag that matches the reported version. A version string alone cannot establish that the vendor implemented identical behavior.

| Prior observation | Public kernel evidence | Scope of conclusion |
| --- | --- | --- |
| L01 received a positive lock decision with only a write-bearing rule | [smack_access.c, lines 75–90](https://github.com/gregkh/linux/blob/v6.12.60/security/smack/smack_access.c#L75-L90) adds lock when computing the effective permissions of a matching writable rule. | This explains the additional decision without an additional policy entry. The prior loaded policy grew by exactly one row. |
| Web and Hat had positive responses for C01 | [smack_access.c, lines 114–162](https://github.com/gregkh/linux/blob/v6.12.60/security/smack/smack_access.c#L114-L162) handles special subjects before ordinary rule lookup. The [read mask](https://github.com/gregkh/linux/blob/v6.12.60/security/smack/smack.h#L230) includes execute. | The prior responses fit built-in semantics. A policy query cannot establish whether an actual process can acquire the subject label. |
| Subject assignment requires a separate decision | [smack_lsm.c, lines 3518–3557](https://github.com/gregkh/linux/blob/v6.12.60/security/smack/smack_lsm.c#L3518-L3557) separates reserved-label checks from authorization for a task label change. | The source explains why the PM required independent device evidence. Neither the local authorization state nor actual return codes were verified here. |

The proposed exception was conditional on both live tests. The special-label acquisition probes were not run. There are no measured error codes, current per-task relabel or capability-policy observations, or new two-object comparison. The gate is **unverified**. A rejection by TV-D was never observed in this run. The candidate installation was omitted because the required active checks could not be completed.

## Existing disabled controls

These are the requested [T1–T3 disabled boots](../task34/README.md#installation-and-measurement-method), rechecked against 18 archived sweeps. Each value is the median of three sweeps per boot and scene. Each earlier sweep followed a sync and cache drop. Dirty columns are attributed RELRO Private_Dirty. Memory columns are KiB. The last two columns count 4 KiB private dirty mappings across the previously screened processes. Both libraries had zero shared pages in those observations.

| Boot | Scene | System dirty | D01 dirty | System Pss | Pss excluding assemblies | L1253 pages | L1252 pages |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | Idle | 95,304 | 23,948 | 395,624 | 392,576 | 688 | 286 |
| T1 | Playback | 98,228 | 22,880 | 450,616 | 447,568 | 645 | 264 |
| T2 | Idle | 95,676 | 23,948 | 400,568 | 396,636 | 688 | 286 |
| T2 | Playback | 98,660 | 22,880 | 452,973 | 449,041 | 645 | 264 |
| T3 | Idle | 95,304 | 23,948 | 397,952 | 391,455 | 688 | 286 |
| T3 | Playback | 98,288 | 22,880 | 452,340 | 445,843 | 645 | 264 |

The previous observations predate any matched service restarts. They cannot supply the disabled half of a within-boot comparison. No restart list qualified, so the subset ceiling, cache occupancy, hits, fallbacks, startup timing, CPU changes and enabled playback outcomes remain unverified. No whole-domain value was extrapolated to the subset.

## Assessment

| Dimension | Finding |
| --- | --- |
| Functional and stability risk | Full isolation and product-enabled playback remain unverified. No trust exception was applied. |
| Memory benefit | No matched subset observations. |
| Performance cost | No paired timing or CPU measurements. |
| Implementation effort | The remaining work depends on platform validation of the mandatory gate before candidate testing, service qualification and matched measurements. |
