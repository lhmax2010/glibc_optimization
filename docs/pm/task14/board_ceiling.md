# Dedicated-board ceiling for sharing self-relative RELRO pages

The unit is a 4 KiB page at its address in a dedicated-board ARM ELF. A page qualifies when it lies in the loader-protected RELRO interval and every relocation writing to it is self-relative. A page with no relocation writes receives zero credit. ELF relocation records establish eligibility. The three Task 13 smaps captures establish how much resident private dirty memory can be credited to each process. [Baseline](../task13/board_baseline.md) · [Prior ceiling definition](../task10/shared_relro_design.md#snapshot-ceiling)

For a library with **S** eligible pages and **M** mappers, the ceiling in KiB is the smaller of **4 × S × (M − 1)** and the sum, across its mappers, of **min(4 × S, measured RELRO Private_Dirty in KiB)**. This charges for one backing copy and excludes RW pages. The calculation uses each process's dirty cap before summing. VMA-level smaps counters cannot identify the particular dirty pages. An actual deployment must also account for address collisions, different relocated contents, cache residency, security-domain boundaries and processes that never share concurrently. [Calculation and identity checks](evidence/ceiling.py)

As a cross-check independent of ELF classification, all library RELRO Private_Dirty summed to 21,272, 21,272 and 21,304 KiB in the three historical captures. A capped self-relative subtotal above the corresponding dirty total would contradict the input. [Baseline totals](../task13/board_baseline.md#baseline)

## Results

All 507 Task 13 library paths had matching relocation inputs. The join checks device, inode, the archived file length against the current identity manifest, and the first 4 KiB against the historical header capture. Task 13 did not retain historical whole-file digests. The three capture ceilings were 6,992, 6,992 and 6,996 KiB. The top 30 below are ranked by the median capped ceiling across the three snapshots, with the dedicated alias breaking ties. Each histogram in the ledger gives the per-mapper dirty budgets. [Full per-library ledger](evidence/ceiling.json)

| Rank | Dedicated alias | Self-relative pages | Mappers (captures 1 / 2 / 3) | Capped ceiling (KiB, captures 1 / 2 / 3) |
| ---: | --- | ---: | --- | --- |
| 1 | B0135 | 55 | 12 / 12 / 12 | 1980 / 1980 / 1980 |
| 2 | B0004 | 57 | 4 / 4 / 4 | 684 / 684 / 684 |
| 3 | B0083 | 3 | 43 / 43 / 43 | 468 / 468 / 468 |
| 4 | B0216 | 3 | 39 / 39 / 39 | 420 / 420 / 420 |
| 5 | B0204 | 2 | 39 / 39 / 39 | 280 / 280 / 280 |
| 6 | B0432 | 2 | 37 / 37 / 37 | 264 / 264 / 264 |
| 7 | B0101 | 2 | 35 / 35 / 35 | 248 / 248 / 248 |
| 8 | B0054 | 1 | 51 / 51 / 52 | 180 / 180 / 184 |
| 9 | B0253 | 1 | 44 / 44 / 44 | 160 / 160 / 160 |
| 10 | B0275 | 1 | 43 / 43 / 43 | 156 / 156 / 156 |
| 11 | B0117 | 1 | 41 / 41 / 41 | 148 / 148 / 148 |
| 12 | B0206 | 1 | 39 / 39 / 39 | 140 / 140 / 140 |
| 13 | B0219 | 1 | 39 / 39 / 39 | 140 / 140 / 140 |
| 14 | B0295 | 1 | 39 / 39 / 39 | 140 / 140 / 140 |
| 15 | B0203 | 11 | 4 / 4 / 4 | 132 / 132 / 132 |
| 16 | B0300 | 5 | 7 / 7 / 7 | 120 / 120 / 120 |
| 17 | B0398 | 1 | 32 / 32 / 32 | 112 / 112 / 112 |
| 18 | B0001 | 9 | 4 / 4 / 4 | 108 / 108 / 108 |
| 19 | B0134 | 22 | 2 / 2 / 2 | 88 / 88 / 88 |
| 20 | B0344 | 2 | 9 / 9 / 9 | 64 / 64 / 64 |
| 21 | B0351 | 1 | 17 / 17 / 17 | 64 / 64 / 64 |
| 22 | B0230 | 5 | 6 / 6 / 6 | 60 / 60 / 60 |
| 23 | B0090 | 1 | 18 / 18 / 18 | 56 / 56 / 56 |
| 24 | B0326 | 7 | 3 / 3 / 3 | 56 / 56 / 56 |
| 25 | B0076 | 1 | 17 / 17 / 17 | 52 / 52 / 52 |
| 26 | B0231 | 1 | 17 / 17 / 17 | 52 / 52 / 52 |
| 27 | B0208 | 4 | 4 / 4 / 4 | 48 / 48 / 48 |
| 28 | B0407 | 1 | 11 / 11 / 11 | 40 / 40 / 40 |
| 29 | B0005 | 3 | 4 / 4 / 4 | 36 / 36 / 36 |
| 30 | B0056 | 2 | 5 / 5 / 5 | 32 / 32 / 32 |

| Capture | Verified subtotal (KiB) | Unclassified libraries | RELRO Private_Dirty of unclassified libraries (KiB) |
| ---: | ---: | ---: | ---: |
| 1 | 6992 | 0 | 0 |
| 2 | 6992 | 0 | 0 |
| 3 | 6996 | 0 | 0 |
