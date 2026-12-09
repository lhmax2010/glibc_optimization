# Stock image and allocator checks

TV scratch cleanup was verified after both collection attempts (2 s and 46 s). A subsequent read-only mount check took less than one second. [Session receipt](evidence/build-and-sessions.json)

All device observations below refer to **TV-A**. The archived build string and current build string match. The reference string is from the archived identity receipt. The two core hashes link the archive to Task 4. The 22 comparisons cover 20 distinct archived files because the loader and libc also occur in the top 20. [Sanitized device receipt](evidence/product-checks.json)

| Comparison | SHA-256 result |
| --- | --- |
| loader | same |
| libc | same |
| L1253 | same |
| L1252 | same |
| L185 | same |
| L2951 | same |
| L2118 | same |
| L1633 | same |
| L2504 | same |
| L1629 | same |
| L1530 | same |
| L973 | same |
| L1408 | same |
| L983 | same |
| L1054 | same |
| L2113 | same |
| L1489 | same |
| L2420 | same |
| L01 | same |
| L02 | same |
| L2112 | same |
| L1271 | same |

The sampler took evenly spaced PID ranks, advancing past entries whose executable link was inaccessible. Of 15 selected user processes, maps were readable for 15. 0 contained at least one matching 132 KiB anonymous reservation (0 ranges). The shape can have another owner, and VMA merging can hide it. Default activation is unresolved from this sample. [Capture](evidence/capture_product.sh) · [Signature and classification](evidence/summarize_product.py)

The archive identifies the inner member of a same-name parent/child pair as the application launcher. The current capture found 2 matching process names, 1 selected launcher parent(s) and 19 direct children. The executable link had to agree with an executable mapping. Counts were hardware 0, common 0, other 19, unresolved 0. Matching classified native applications back to Task 4 by unique archived command name yields gross modeled RELRO / combined savings of 0 / 0 KiB. Name matching across images supplies scenario weights only. The zero bound applies to positively identified common/hardware executable cohorts. The current executable cannot reconstruct a different loader used before exec. [Archive model and parent RSS](../task7/launcher_hydra_estimate.md)

## Stock-runtime windows

The dynamic armv7l fixture was staged for an ordinary stock-loader launch. The first normal launch in the default group returned **126 (Operation not permitted)** before any window JSON was produced. The temporary mount did not carry the noexec flag. A prior attempt to run a staged script was explicitly rejected by the image signature check. No product timing or on/off comparison is available. The remaining combinations were left unattempted after the denied launch. [Runner](evidence/run_windows.sh) · [Ordered trials](evidence/product-trials.json)

| Workload | Default | Disabled |
| --- | --- | --- |
| W1 idle | Launch denied (126) | Unattempted |
| W2 full | Unattempted | Unattempted |
| W2 sparse | Unattempted | Unattempted |

The 15-second product measurement plan requires a fixture accepted by the product release process. The image hash and maps checks used the existing system utilities. [Host collector](evidence/stock_host.py) · [Single attempted launch](evidence/product-trials.json)

## Product and reference contrast

| Load | Product default versus disabled, RSS drop KiB | Reference mode 1 versus 0, RSS drop KiB | Product / reference equal-work µs per extra minor |
| --- | --- | --- | --- |
| idle | Unavailable | 11,516 | Unavailable / 14.38 |
| w2 | Unavailable | 2,804 | Unavailable / 12.44 |
| sparse | Unavailable | 7,783 | Unavailable / 11.80 |

The reference measurements do not validate product behavior. No signed direction or per-page CPU comparison can be made for the stock runtime.
