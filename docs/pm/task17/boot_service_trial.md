# Boot-service shared RELRO trial

The registered board completed the network verification reboot and two stock control boots. Task 17 collected one stock memory sample. The cross-domain producer and loader were not built or installed. The ARM host tests below exercise the consumer’s integrity decisions with synthetic data. There is no measured system saving for design 3.

## Board registration and network

The device-tree identifier matched the private Task 13 registration. The image build string matched Task 13. The installed glibc was 2.40-1.14, from public Tizen glibc revision `d319f41bce39dbfc2e2c874c55216344dd337b2d`, the source used for Task 15. The Task 15 source revision still applies. Every connection used the project lock and an identity check before further device operations. [Registration and stock controls](evidence/stock.json) · [Task 15 build](../task15/evidence/build.json)

The active wired interface and its persistent manual ConnMan profile already used the assigned address. The MAC in the existing link file differed from the interface’s current MAC. Both files were backed up and their SHA-256 digests verified before changing the pin. The link file now pins the active MAC using the same device path. The network reboot retained the address, mask, gateway and MAC. The temporary rollback timer, service and backup directory were removed after verification. The new MAC pin is the retained system change. [Stock network checks](evidence/stock_controls.py) · [Rollback procedure](evidence/network_guard.py) · [Verification](evidence/stock.json)

## Stock controls and revised stop rule

| Observation | Failed units | Device transport, display, application management, network and package-management services |
| --- | --- | --- |
| initial | D01 | All active and running |
| network | D01 | All active and running |
| stock-1 | None | All active and running |
| stock-2 | None | All active and running |

The two stock controls had 36 system services in the running state on both observations. A trial would stop for a critical failure or a newly failed unit outside the stock set, with journal capture before rollback. D01 is also a historical stock failure. The last stock boot needed one targeted reconnection after the boot-ID query timed out. The new boot ID, serial and service states were then verified. No experimental boot reached this gate. [Stock observations](evidence/stock.json) · [Interrupted read verification](evidence/finish_control.py) · [Historical diagnostic observations](../task15/system_trial.md#system-measurements-and-stop-condition)

## Design and host validation

The proposed boot service would publish the selected base as well as fully relocated pages to all local users. Making files root-owned and read-only protects their integrity. A per-boot base shared across security domains would nevertheless disclose the virtual address used by unrelated participating processes. Excluding special processes limits participation but leaves this issue between ordinary users. The Task 15 implementation confines consumption by credentials and access-control label. This trial did not introduce a loader or boot service that publishes other domains’ runtime layout. Sharing address-independent content while preserving each consumer’s randomized base is a separate design. [Task 10 address-policy review](../task10/shared_relro_design.md#overlap-and-address-policy) · [Existing exclusions](../../../patches/shared_relro/0006-arm-system-config.patch) · [Linux address-space randomization](https://docs.kernel.org/admin-guide/sysctl/kernel.html#randomize-va-space)

A standalone ARM program under QEMU read a synthetic page and manifest. It checked ownership and permissions on the opened descriptors, boot identity, SHA-256 and equality to the original bytes. On rejection it computed the workload result from the original page. The fixture’s producer uses the host user’s actual UID. The foreign-owner control supplies a real file with another owner. The test does not exercise loader mapping, cross-process sharing, boot-service startup, or package installation. [ARM test](evidence/check_fixture.c) · [Case generation](evidence/host_checks.py) · [Run receipt](evidence/host.json)

| Host case | Consumer decision | Workload result |
| --- | --- | ---: |
| valid | accepted | 2538928128 |
| absent image | image-missing | 2538928128 |
| one changed byte | image-digest | 2538928128 |
| foreign manifest owner | manifest-owner-or-mode | 2538928128 |
| stale boot ID | boot-id | 2538928128 |

## System memory and comparison

| State | Captures | System Pss (KiB) | RELRO Private_Dirty (KiB) | RELRO Pss (KiB) |
| --- | ---: | ---: | ---: | ---: |
| Original package, after stock control 2 | 1 | 106,821 | 16,596 | 17,546 |
| Experimental RPM, disabled | 0 | — | — | — |
| Boot service enabled | 0 of 3 | — | — | — |
| Restored after experimental installation | No transaction | — | — | — |

The comparison sample contains 192 complete smaps reads from 194 attempts. It was collected after the stock controls, without a five-minute experimental idle interval. The cache and selection file were absent. Actual per-library shared pages, participating users, producer duration, enabled cache usage and an enabled-minus-disabled Pss difference are unavailable. [Stock memory and mapper counts](evidence/stock_memory.json) · [Capture](evidence/stock_sample.py) · [Accounting](evidence/summarize.py)

| Task 16 design | Historical ceiling, all libraries, KiB (captures 1 / 2 / 3) | Historical ceiling, selected 30, KiB | Measured saving in Task 17 |
| --- | ---: | ---: | --- |
| 1. Same non-root UID, labels pooled | 3288 / 3288 / 3292 | 3024 / 3024 / 3028 | Unmeasured |
| 2. Same UID including root, labels pooled | 3956 / 3956 / 3960 | 3640 / 3640 / 3644 | Unmeasured |
| 3. Read-only image across consumers | 6992 / 6992 / 6996 | 6528 / 6528 / 6532 | Unmeasured |

These alternatives overlap. Designs 1 and 2 pool labels in the historical estimate. The selected-30 column is the relevant scope for the requested RPM trial. No fraction of the ceiling can be inferred from a stock-only sample. [Task 16 method and ledger](../task16/domain_coverage.md)

## Final device state

The board booted the stock RPM and the root filesystem was read-only at the final check. The stock manifest covered 48 present entries and 17 separately verified absent paths. The manifest matched the Task 15 stock record byte for byte. Both the stock controls and final sample ended with ordinary privileges verified and a targeted disconnect. [Final receipt](evidence/stock.json)
