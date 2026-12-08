# RPi4 load and unload fixtures

**All runtime results in this report are RPi4 / public Tizen glibc 2.40-1.15, armv7l.** The board used its preinstalled libc and loader. The harness and DSOs were extracted from the reference GBS RPMs before connection. The execution session took 78 seconds, including staging, pull and cleanup. The repeat preflight selected a writable directory under the unprivileged user’s cache on an executable mount. Cleanup verified that the uniquely named staging directory was gone and SDB disconnected. No package installation, reboot or mount change occurred. [Fixture identities](toolchain_unique_nodelete.md)

## Track R

Each case completed 100 balanced cycles with both detectors recorded, including cases with an invalid fixture callback. The table lists observations after the final close in each cycle. It assigns a verdict only when the fixture contract and the operation status support one. [Intent definitions](../../../tools/dlcycle/README.md#test-contracts)

| Case | Intent | Program headers / maps after close | Track R verdict |
| --- | --- | --- | --- |
| Plain | expected to unload | absent in both, 100/100 | PASS |
| Duplicate open | expected to unload | absent in both, 100/100 | PASS |
| RTLD_NODELETE | intended resident | present in both, 100/100 | PASS |
| Linker NODELETE | intended resident | present in both, 100/100 | PASS |
| Clang unique probe | unknown | absent in both, 100/100 | REPORT ONLY |
| GCC unique probe | unknown | present in both, 100/100 | REPORT ONLY |
| GCC without GNU unique | unknown | absent in both, 100/100 | REPORT ONLY |
| TLS worker | intended resident | present in both, 100/100 | PASS |
| Thread lifecycle | expected to unload | absent in both, 100/100 | PASS |
| iconv/NSS/locale | expected to unload | absent in both, 100/100 | INVALID |
| Plain lazy | expected to unload | absent in both, 100/100 | PASS |
| Plain GLOBAL | expected to unload | absent in both, 100/100 | PASS |

Duplicate open held the map in both detectors after the first close in all 100 cycles. The TLS map remained visible in both immediately after worker join. A subsequent successful balanced open and close in that same process cleared both detectors. Default GCC unique probes stayed mapped. Clang and GCC with the option cleared both detectors, consistent with the static bindings. The unique comparison contract remains report-only. The iconv/NSS/locale fixture returned `work_rc=1` in all 100 cycles. The callback code does not identify which setup call failed. Its failure invalidated the case even though the mapping cleared in every cycle. [Toolchain bindings](toolchain_unique_nodelete.md)

## Track M

These are the signed adjacent-cycle steps from cycles 6–100, with cycle 5 as baseline. Each cell shows the minimum and maximum step, then the net baseline-to-cycle-100 change in bytes. Other anonymous PD, other file PD, exact-target PD, allocator mmap bytes and thread count all had zero steps in the captured windows. The iconv/NSS/locale rows are retained for diagnosis with the invalid work status. No Task 2 byte acceptance limit was applied. [All 1,140 per-cycle deltas](harness_steps.tsv)

| Case | Main heap PD | Allocator uordblks | Allocator fordblks |
| --- | ---: | ---: | ---: |
| Plain | +0 to +4,096 / +4,096 | +16 to +120 / +1,680 | -120 to -16 / -1,680 |
| Duplicate open | +0 to +4,096 / +4,096 | +16 to +72 / +1,632 | -72 to -16 / -1,632 |
| RTLD_NODELETE | 0 / 0 | 0 / 0 | 0 / 0 |
| Linker NODELETE | 0 / 0 | 0 / 0 | 0 / 0 |
| Clang unique probe | 0 / 0 | 0 / 0 | 0 / 0 |
| GCC unique probe | 0 / 0 | 0 / 0 | 0 / 0 |
| GCC without GNU unique | +0 to +4,096 / +4,096 | +48 to +112 / +4,872 | -112 to -48 / -4,872 |
| TLS worker | 0 / 0 | 0 / 0 | 0 / 0 |
| Thread lifecycle | 0 / 0 | +16 to +104 / +1,696 | -104 to -16 / -1,696 |
| iconv/NSS/locale | 0 / 0 | +16 to +88 / +1,592 | -88 to -16 / -1,592 |
| Plain lazy | +0 to +4,096 / +4,096 | +16 to +120 / +1,680 | -120 to -16 / -1,680 |
| Plain GLOBAL | +0 to +4,096 / +4,096 | +16 to +120 / +1,680 | -120 to -16 / -1,680 |

Plain, lazy and GLOBAL each gained 1,680 B in allocator-reported in-use bytes and one resident heap page after warm-up. Duplicate open gained 1,632 B. The free-space counter fell by the corresponding amount. This establishes an observed control drift in public Tizen glibc allocator accounting. The measurements combine load/close activity and harness sampling and XML work, so they do not attribute the drift to the loader. The resident cases were flat after cycle 5. Their harness exit status included the separate strict plateau diagnostic that starts at cycle 1. Expected-to-unload cases exited with the memory criterion unevaluated when no limit was supplied. [Sampling and verdict logic](../../../tools/dlcycle/README.md#outputs-and-verdicts)

## Comparison with Task 1

On public Tizen glibc, the reference results support Task 1’s classifications for balanced opens, NODELETE, GNU unique binding and a TLS destructor on a live thread. Worker join cleared the TLS destructor hold, and the separately observed unload required the later close sweep. The fixture results do not test interposition, alternate namespaces or any product loader patch. [Task 1 Track R](../task1/track_r_table_review.md)

On public Tizen glibc, stable resident-case memory after warm-up is compatible with Task 1’s distinction between load-time cost and repeated growth. The positive plain and thread-control slopes mean that zero post-warm-up allocator growth cannot be assumed. The sampled counters establish neither long-run unbounded growth nor its owner. The invalid iconv/NSS/locale case supplies no result about those caches, and no fixture exercised the named-hwcaps dlconf condition. No product remedy is supported by this comparison. [Task 1 Track M](../task1/track_m_glibc_retention.md)
