# Launcher children and native preload sharing

The inner launcher was identified from its same-name parent/child relationship. The controller read each direct child’s executable symlink and NUL-delimited command line and checked its procfs start time before and after. A named runtime role requires agreement with an executable mapping plus an executable name or argv[0] identifying that runtime. A direct application ELF can replace an earlier loader through exec, so its final name alone cannot distinguish common from hardware preload. The device already had application processes. [Per-child roles](evidence/loader_types.json) · [Join and classification](evidence/domain_analysis.py)

| Observed executable / argument evidence | Idle children | Playback children |
| --- | --- | --- |
| application-defined | 1 | 1 |
| direct application executable; preload type unobserved | 14 | 14 |
| launcher | 1 | 2 |
| managed | 1 | 1 |
| team launcher | 1 | 1 |
| web | 1 | 1 |

The estimate uses the original Task 7 common and hardware dependency closures with RELRO and RW Private_Dirty from the current child processes. For each image and loader family, it subtracts the largest private footprint from the sum across that family. Each image keeps one copy per family. The unresolved scenarios place direct applications in one assumed family at a time. [Task 7 closures and counting convention](../task7/launcher_hydra_estimate.md)

| State | Assignment | Gross RELRO KiB | Gross RELRO + RW KiB | One-parent RSS proxy KiB | After proxy, combined KiB |
| --- | --- | --- | --- | --- | --- |
| idle | Confirmed common and hardware families | 0 | 0 | 0 | 0 |
| idle | Unresolved direct apps all common | 8208 | 9292 | 20656 | -11364 |
| idle | Unresolved direct apps all hardware | 9804 | 11052 | 20656 | -9604 |
| playback | Confirmed common and hardware families | 0 | 0 | 0 | 0 |
| playback | Unresolved direct apps all common | 8208 | 9292 | 20668 | -11376 |
| playback | Unresolved direct apps all hardware | 9804 | 11052 | 20668 | -9616 |

The parent sensitivity charges the observed RSS of a managed loader as a proxy for one additional parent. RSS can include pages already shared, so this charge is not an incremental Pss measurement. The direct-application scenarios assume all included processes could adopt one preload path and share all included RW pages. The confirmed value covers only the loader families established by live evidence. The two workload states and the alternative assignments cannot be added.
