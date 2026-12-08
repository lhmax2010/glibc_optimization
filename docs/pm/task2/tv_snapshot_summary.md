# Product TV snapshot

The product TV runs armv7l with 4,096-byte pages and glibc **2.40**. The session used the existing unprivileged SDB account. The private identity, board-side and host-side hashes, package inventory, access failures and filesystem output are in `temp/task2/tv/`. The product release identifiers and source provenance are withheld from this report. This capture supports runtime and binary observations for this image. [Task 1 transport receipt](../task1/board_snapshot_summary.md)

| Check | Observed result |
| --- | --- |
| Loader identity | The requested hard-float loader pathname was absent. The interpreter recorded in the image’s sampled shell ELF is `/lib/ld-linux.so.3`. The loader and libc were copied read-only and their host hashes matched the board readings. |
| Toolchain sample | The core loader and libc contain a GCC comment. The installed libthorvg contains both GCC and Clang comments. These tags describe the sampled files and cannot establish the complete image build recipe. |
| dlconf file and unit | `/run/dlconf.dat` was absent. Systemd returned `LoadState=not-found` and an empty unit fragment path for `dlconf.service`. |
| dlconf binary strings | A host `strings -a` scan found zero case-insensitive `dlconf` matches in the copied loader and libc. The unprivileged TV shell had no `strings` command. |
| Runtime cache | The copied `/etc/ld.so.cache` uses format 1.1. Its validated directory contained one generator extension and no glibc-hwcaps extension. The 2,610 cache entries contained zero named-hwcaps entries. |
| Process visibility | The one-pass collector attempted 321 PIDs. It read 215 status files and 210 smaps files. Only one smaps contained VMAs. The other 111 smaps reads failed or were unreadable. This access level cannot establish system-wide residency. |

Presence probes and string checks characterize the deployed artifacts. Source attribution for the product glibc is a separate comparison. [Task 1 public Tizen source review](../task1/dlconf_support.md)

## libthorvg

The installed regular file is `libthorvg.so.1.1.0`, with a soname link. Version `0.8.99` did not appear in the inventory. GNU readelf recorded a raw `PT_GNU_RELRO` size of 8,192 B, `.data.rel.ro` of 5,744 B and `.dynamic` of 280 B. The four partner-comparable section sizes sum to 6,040 B. HQ reported 5,956 B for its 1.1.0 sample, including 5,664 B of `.data.rel.ro`. The product ELF occupies two 4,096-byte RELRO pages. The section sizes distinguish this binary from the partner’s sample.

The one nonempty smaps did not show a mapping of this library. Per-process RSS, Private_Dirty and Swap, and any comparison to HQ’s 31 mapped / five resident / 23 swapped counts, remain unavailable. The library’s residency intent is **unknown**. [HQ comparison baseline](../task1/relro_scan_report.md#libthorvg-partner-comparison)

The TV session made no target filesystem changes and executed no staged binary. Only the identified loader and libc were retained from the ELF copies for the later provenance comparison. [WS2 scanner results](relro_scan_tv_report.md)
