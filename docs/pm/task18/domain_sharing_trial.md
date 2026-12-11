# Same-domain shared RELRO with capability-free root participation

The dedicated board completed the disabled control and returned to the original RPM. Sharing stayed disabled because the live Smack policy permitted cross-label access for three of the four tested same-UID pairs. No enabled memory result is available. [Trial receipt](evidence/trial.json)

The trial RPM extends the Task 15 system loader to UID 0 while keeping the effective, real and saved credential checks, capability exclusions and secure-execution check. The cache key includes UID, GID and Smack label. Directories require mode 0700, an exact UID match and the expected Smack label on the opened descriptor. The root-owned sticky parent contains separate writable directories. Both record and image validation still run before page replacement. [Loader change](../../../patches/shared_relro/0007-arm-capability-free-root-domains.patch) · [System cache checks](../../../patches/shared_relro/0006-arm-system-config.patch)

The kernel enforces the owner-only directory permissions and label access policy. Platform administrators with discretionary or mandatory access overrides remain outside the same-domain isolation guarantee. The stock preflight queried the active Smack read/search policy for observed different-label peers sharing a UID with a potential cache producer. The loader selects one directory from its own credentials. That selection alone cannot stop a process from opening a path the kernel permits. [Device preflight](evidence/run_board.py) · [Smack policy interfaces](https://docs.kernel.org/admin-guide/LSM/Smack.html)

The package was built with GBS 2.1.1 and GCC 14.2.0 for ARMv7 from public Tizen glibc revision `d319f41bce39dbfc2e2c874c55216344dd337b2d`. The disabled test used the packaged binary. The QEMU case matrix used a separate relink with simulated UID and Smack metadata because linux-user QEMU uses the host kernel. These tests exercise the loader’s record, reservation and replacement paths and do not measure the native Smack policy. [Package hashes](evidence/build.json) · [Fixture and test seams](evidence/emulate.py)

| ARM host case | Loader decision | Image-backed pages | Correct result |
| --- | --- | ---: | --- |
| shipped loader without selection | off | 0 | Yes |
| capability-free root domain A creates image | producer | 51 | Yes |
| same root domain consumes image | consumer | 51 | Yes |
| image missing | io | 0 | Yes |
| one byte changed | image-checksum | 0 | Yes |
| stale boot identifier | boot | 0 | Yes |
| cache directory mode invalid | directory | 0 | Yes |
| cache directory owner invalid (injected) | directory | 0 | Yes |
| same UID but different label gets its own image | producer | 51 | Yes |
| second label reads its own image | consumer | 51 | Yes |
| mislabeled directory contains another domain record | directory | 0 | Yes |
| different UID but same label gets its own image | producer | 51 | Yes |
| different UID reads its own image | consumer | 51 | Yes |

[Ordered host receipt](evidence/host.json)

## Stock ceiling and system observations

The fresh stock sweep uses archived ARM relocation tables after matching the program-header prefix and the recorded file identity. If the inode changed, it requires the archived full-file SHA-256 to match the fresh pre-install manifest. Each same-UID/label group pays for one backing copy of each qualified page. The comparison subtotal additionally groups by GID and checks observed equal credentials, secure execution and capability sets. It applies the loader rules to sampled processes. Missing labels or identities are excluded. [Accounting script](evidence/domain_ceiling.py) · [Ceiling ledger](evidence/ceiling.json) · [Task 14 ceiling method](../task14/board_ceiling.md)

The stock sweep recorded 13 root and 34 non-root processes with nonempty smaps and a stable identity. Of those, 0 root and 12 non-root processes passed the sampled credential checks. Unclassified library objects account for 0 KiB of measured RELRO Private_Dirty. The installed stock RPM supplied 7 ELF objects whose archive identity had changed. Their SHA-256 values matched the fresh pre-install manifest.

| Design | Label-based ceiling, all libraries (KiB) | Selected 30 (KiB) | Eligible-credential subtotal (KiB) | Eligible-credential subtotal, selected 30 (KiB) |
| --- | ---: | ---: | ---: | ---: |
| 1 | 1,240 | 1,232 | 88 | 84 |
| 2 | 1,768 | 1,740 | 88 | 84 |

| Rank | Design 1 | KiB | Design 2 | KiB |
| ---: | --- | ---: | --- | ---: |
| 1 | B0135 | 220 | B0083 | 252 |
| 2 | B0083 | 156 | B0135 | 220 |
| 3 | B0216 | 144 | B0216 | 204 |
| 4 | B0204 | 96 | B0204 | 136 |
| 5 | B0101 | 88 | B0432 | 128 |
| 6 | B0432 | 88 | B0101 | 120 |
| 7 | B0054 | 52 | B0054 | 88 |
| 8 | B0275 | 52 | B0275 | 84 |
| 9 | B0117 | 48 | B0253 | 80 |
| 10 | B0206 | 48 | B0117 | 68 |
| 11 | B0219 | 48 | B0206 | 68 |
| 12 | B0253 | 48 | B0219 | 68 |
| 13 | B0295 | 48 | B0295 | 68 |
| 14 | B0398 | 40 | B0398 | 56 |
| 15 | B0090 | 12 | B0090 | 24 |
| 16 | B0231 | 12 | B0351 | 24 |
| 17 | B0076 | 8 | B0076 | 20 |
| 18 | B0344 | 8 | B0231 | 16 |
| 19 | B0351 | 8 | B0385 | 12 |
| 20 | B0407 | 8 | B0242 | 8 |
| 21 | B0385 | 4 | B0344 | 8 |
| 22 | B0431 | 4 | B0407 | 8 |
| 23 | B0022 | 0 | B0431 | 4 |
| 24 | B0023 | 0 | B0481 | 4 |
| 25 | B0027 | 0 | B0022 | 0 |
| 26 | B0040 | 0 | B0023 | 0 |
| 27 | B0041 | 0 | B0027 | 0 |
| 28 | B0046 | 0 | B0040 | 0 |
| 29 | B0056 | 0 | B0041 | 0 |
| 30 | B0057 | 0 | B0046 | 0 |

| State | Reads / attempts | System Pss (KiB) | RELRO Private_Dirty (KiB) | RELRO Pss (KiB) | Cache (KiB) | Failed units |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| stock | 192 / 194 | 111,792 | 14,464 | 15,398 | — | — |
| disabled | 213 / 216 | 112,135 | 18,052 | 19,006 | 0 | 1 |
| enabled-1 | — | — | — | — | — | — |
| enabled-2 | — | — | — | — | — | — |
| enabled-3 | — | — | — | — | — | — |
| restored, package and services verified | — | — | — | — | — | 0 |

Image-backed page mappings sum virtual pages across processes. Resident shared KiB counts each process’s reported shared portion, while system Pss apportions shared backing pages across mappers. The disabled, enabled and restored boots are system observations. Their differences can also reflect workload and population changes between boots. [System accounting](evidence/account_trial.py) · [Sanitized captures](evidence/memory.json) · [Table generator](evidence/tables.py)

## Stop rule and final board state

The experimental RPM was installed. The transaction used the original Task 15 RPM, checked the backup and package payload before installation, and kept the old shell available until reboot. The watchdog was armed for each reboot. The revised health gate accepts Task 17’s known stock failures, including D01, and checks the active state of the critical and consistently running stock services.

The isolation gate kept the experimental configuration absent. On the disabled boot, D01 was the only failed unit. All critical roles and consistently running stock services were active.

The post-restore manifest matched the before-install file manifest. The stock package, service health, cleanup, ordinary privileges and targeted disconnect were verified.

The enabled memory measurements and the realized share of the design 2 ceiling are unavailable.

[Sanitized transaction and health evidence](evidence/trial.json) · [Recovery and sampling procedure](evidence/run_board.py) · [Original recovery implementation](../task15/system_trial.md#package-and-recovery-preparation)
