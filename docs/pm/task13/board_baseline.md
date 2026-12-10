# Dedicated board registration and idle memory baseline

The Raspberry Pi 4 Model B runs armv7l Linux 6.12.80 and glibc RPM 2.40-1.14. The RPM reports source revision `d319f41bce39dbfc2e2c874c55216344dd337b2d`. The experimental loader is based on public Tizen glibc (tizen_base `d560c22`). The PM designated the board image as the dedicated LLVM image. The captured image metadata and libc comment supplied no independent compiler identification. The private registration contains the serial, image build string and snapshot identity. Their public image and snapshot aliases are `6af3d892f4785dc2` and `197fbb1c582abbd2`. [Registration](evidence/registration.json) · [Inventory commands](evidence/register.sh)

There were 53 processes with a readable executable link. A compositor, application launcher and UI services were running, consistent with a headed image. The root mount was read/write and had 1,845,224 KiB free. RPM was available. In each sweep, two processes mapped reference ABI 1.1 and twelve mapped reference ABI 3. [Registration](evidence/registration.json) · [Per-library inventory, mapping counts and coverage](evidence/baseline.json)

**System-install readiness.** The current evidence qualifies isolated-loader tests only. The architecture, writable root and package manager support a future controlled installation trial. A system-wide substitution of this prototype still requires a package based on the board's source revision or validated binary compatibility, and a tested recovery procedure for the original loader and libc. This campaign tested explicit loaders from temporary storage. [Board identity](evidence/registration.json) · [Prototype build identity](../task12/evidence/build.json) · [Session receipts](evidence/sessions.json)

## Baseline

The five-minute pre-sampling window had 98.63% CPU idle ticks. Start-to-start sample offsets were 0.0, 126.2, 252.44 seconds. A single expansion of the process list precedes each sweep. The table distinguishes successful empty reads from nonempty captures. Unreadable processes are excluded. System Pss sums all VMAs in complete reads. Each shared library is joined by architecture, mapped pathname, device, inode and measured program headers. The Task 4 accounting rules attribute complete VMAs to page-aligned RELRO or writable PT_LOAD. Each sweep had two unattributed file VMAs and 212 merged anonymous BSS continuations. Their counters bound the scope of the attributed columns. System Pss still includes their observed Pss. The B aliases are local to this board. [Capture](evidence/snapshot.sh) · [ELF headers](evidence/headers.sh) · [Join](evidence/baseline.py) · [Task 4 scanner](../../../tools/relro_scan/scan.py)

| Capture | Processes read / attempted | Nonempty | System Pss (KiB) | RELRO Private_Dirty (KiB) | RW Private_Dirty (KiB) | RELRO Pss (KiB) | RW Pss (KiB) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 194 / 196 | 51 | 169808 | 21272 | 16972 | 22050 | 17324 |
| 2 | 197 / 199 | 51 | 169411 | 21272 | 16972 | 22050 | 17324 |
| 3 | 199 / 199 | 52 | 169365 | 21304 | 17012 | 22082 | 17364 |

| Dedicated alias | Median mapping processes | RELRO Private_Dirty in three captures (KiB) | Median RW Private_Dirty (KiB) |
| --- | --- | --- | --- |
| B0135 | 12 | 1980 / 1980 / 1980 | 84 |
| B0004 | 4 | 1040 / 1040 / 1040 | 192 |
| B0345 | 43 | 780 / 780 / 780 | 560 |
| B0216 | 39 | 700 / 700 / 700 | 216 |
| B0432 | 37 | 528 / 528 / 528 | 140 |
| B0083 | 43 | 468 / 468 / 468 | 160 |
| B0144 | 41 | 444 / 444 / 444 | 152 |
| B0353 | 40 | 432 / 432 / 432 | 160 |
| B0101 | 35 | 372 / 372 / 372 | 128 |
| B0054 | 51 | 360 / 360 / 368 | 204 |

System Pss spanned 169,365–169,808 KiB, a range of 443 KiB (0.26% of the median). RELRO Private_Dirty spanned 21,272–21,304 KiB, a range of 32 KiB (0.15% of the median). RELRO Pss spanned 22,050–22,082 KiB, a range of 32 KiB (0.15% of the median). The ranking uses median total RELRO Private_Dirty across the three captures. [Per-capture data](evidence/baseline.json) · [Table generation](evidence/tables.py)

The two device sessions totaled 30 min 27 s. Session 2 verified deletion of the first staging directory, its own directory and the copied product runtime, then verified ordinary privileges and disconnected. [Session receipts](evidence/sessions.json)
