# Product allocator on the dedicated ARM board

**The reimplementation reproduced the direction and approximate size of the RSS change on all three workloads.** The idle RSS reduction was identical at 11,516 KiB. For W2 it was about 2,562 KiB on the product runtime and 2,804 KiB on the reimplementation. With partial writes the reductions were about 7,764 and 7,783 KiB respectively. Both runtimes increased median free latency on all workloads. Their timing values differ, particularly for idle free and W2 full writes. These measurements support behavioral agreement for page release, with limited precision for predicting latency on another image. [Product windows](evidence/allocator-summary.json) · [Reimplementation windows](../task9/evidence/reference-summary.json)

The dedicated board invoked the archived product loader with an explicit library path. The loader and libc digests matched the Task 4 capture. “On” is the product default and “off” uses the private disable assignment. Each product condition has three 15-second windows with the order reversed in replicate two, plus six observer windows for CPU correction. The reference rows use the archived Task 9 runs of groups 0 and 1 on the earlier reference board. Only two full-length runs per mode were available for its W2 workloads. A same-board run of the reimplementation was not recorded. [Build identities](../task12/evidence/build.json) · [Product run order and samples](evidence/allocator-trials.json) · [Task 9 samples](../task9/evidence/reference-trials.json)

| Load | Runtime | Runs off/on | RSS off/on (KiB) | Off free p50/p95/p99 (µs) | On free p50/p95/p99 (µs) | Equal-work µs per extra minor fault |
| --- | --- | --- | --- | --- | --- | --- |
| idle | product | 3 / 3 | 25,224.0 / 13,708.0 | 0.56/1.90/6.88 | 25.62/59.59/175.36 | 19.57 |
| idle | reference | 3 / 3 | 25,244.0 / 13,728.0 | 0.41/1.49/4.13 | 17.29/29.02/191.09 | 14.38 |
| w2 | product | 3 / 3 | 11,893.2 / 9,331.5 | 0.37/2.37/102.23 | 31.04/61.88/85.40 | 10.35 |
| w2 | reference | 2 / 2 | 12,085.0 / 9,281.5 | 0.71/3.40/153.06 | 37.00/104.34/117.32 | 12.44 |
| sparse | product | 3 / 3 | 11,091.2 / 3,327.3 | 0.37/1.43/60.78 | 16.15/27.16/52.46 | 11.19 |
| sparse | reference | 2 / 2 | 11,154.5 / 3,371.8 | 0.54/1.71/97.42 | 16.77/39.20/73.47 | 11.80 |

Idle uses final valley RSS. W2 uses mean RSS during the window, with all pages written in `w2` and partial writes in `sparse`. The displayed RSS and free percentiles are medians across completed windows. The last column divides the observer-corrected change in CPU time by the change in minor faults after scaling to equal operation counts. It estimates CPU cost per additional faulted page. All three pairs per workload contributed on the product runtime, and two pairs per workload contributed on the reference runtime. The idle cost difference was +5.19 µs per extra fault, while both W2 product costs were lower than their reference estimates. [Calculation](../task9/evidence/summarize_windows.py) · [Table generator](evidence/tables.py)

Session 2 verified removal of the staged product loader, libc and transfer archive before disconnecting. [Device receipts](evidence/sessions.json)
