# ARM shared RELRO v2 host qualification

The experimental patch applies after the Task 11 patch on public Tizen glibc (tizen_base `d560c22199256bfa7e581e28534aaafa9ec5cddf`). The current checkpoint exercises identity, address reservation, cache integrity and full-page comparison. The loader keeps the original private pages at the commit point. No sharing result or device startup improvement can be attributed to this checkpoint. [Loader patch](../../../patches/shared_relro/0002-arm-identity-reservation.patch)

## File identity and address selection

The producer that acquires the publication marker hashes the complete ELF once. It checks the device, inode, size, modification seconds and nanoseconds on the same open descriptor before and after hashing. The record contains those fields, the SHA-256, boot generation, page size, preferred address, RELRO extent and image checksum. A reader examines the identity of its already-open ELF, reads one record and keeps the extent and checksum in its link map. A metadata mismatch leaves ordinary loading in place. Publishers and their cache directory belong to one trusted UID under the Task 11 ownership model. Full-page comparison still follows relocation. [Implementation](../../../patches/shared_relro/0002-arm-identity-reservation.patch)

The initial placement policy samples up to eight aligned candidates in the lower portion of the ARM user address space, away from an expected top-down mmap region. That separation is a placement hypothesis. The reader makes one attempt at the recorded address. Both reserve the whole load span with a non-replacing mapping, check the actual return address and map the first file segment only into a range they already own. The loader handles initial dependencies and dlopen through the same segment mapper. A failed reservation falls back to ordinary placement. The diagnostic reports a coarse mapping class without emitting a virtual address or pathname. [Segment mapper and collision diagnostics](../../../patches/shared_relro/0002-arm-identity-reservation.patch)

## Failure-safety gate

Preparing a temporary file mapping lets the loader handle failure of that preparation without touching the destination. The requested second operation, a fixed mremap onto live relocated bytes, has a different failure boundary. In Linux v6.6, mremap_to removes the destination at lines 782–786, may return an error during subsequent address selection at lines 813–817, and can return a failure from move_vma at lines 822–826. For example, move_vma returns ENOMEM when copy_vma fails to allocate the replacement VMA. The kernel source explicitly discusses the unknown mapping state after ENOMEM. The interface supplies no guarantee that a failed fixed move preserves the previous destination. An RLIMIT_AS test of temporary mmap failure exercises only the first operation. [Linux v6.6 source](https://github.com/torvalds/linux/blob/v6.6/mm/mremap.c#L766-L826) · [VMA allocation failure](https://github.com/torvalds/linux/blob/v6.6/mm/mremap.c#L597-L609) · [Linux mremap manual](https://man7.org/linux/man-pages/man2/mremap.2.html)

An alternative for review is to establish immutable backing before publishing the object, initialize private pages with the original ELF bytes needed by ARM REL relocations, then discard a private copy only if it matches its backing in full. This requires different mapping and lifetime rules. In particular, the backing content must remain immutable while in use. This alternative has no measurement here.

## Host controls

| Workload | Loader | Median off (ms) | Median enabled (ms) | Delta (ms) | Reader record reads | Reader matched / target pages | Pages shared |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| fixture | v1 | 14.897 | 17.618 | +2.721 | 2 | 51 / 51 | 51 |
| fixture | v2 | 11.146 | 22.305 | +11.159 | 1 | 51 / 51 | 0 |
| reference | v1 | 26.257 | 63.063 | +36.806 | 2 | 55 / 55 | 55 |
| reference | v2 | 21.275 | 27.025 | +5.750 | 1 | 55 / 55 | 0 |

| Fault or identity control | Workload | Loader outcome | Function correct | Original pages retained |
| --- | --- | --- | --- | ---: |
| missing-directory | fixture | directory | True | 51 |
| corrupt-image | fixture | image-checksum | True | 51 |
| corrupt-record | fixture | boot | True | 51 |
| changed-file-identity | fixture | identity | True | 51 |
| missing-directory | reference | directory | True | 55 |
| corrupt-image | reference | image-checksum | True | 55 |
| corrupt-record | reference | boot | True | 55 |
| changed-file-identity | reference | identity | True | 55 |

| Address limit control | Read back 1 byte | Temporary mmap errno | Preparation failure verified |
| --- | --- | ---: | --- |
| arm-libc | False | 0 | False |
| arm-syscall | False | 0 | False |
| host-libc | True | 12 | True |

Both workloads returned the expected result with the feature disabled and enabled. In each v2 producer the ELF hash count was one and the stored digest agreed with an independent host digest. Each traced reader attempted one reservation, obtained the requested address, read one record, and computed zero ELF hashes. The timing rows are emulator references for a partial implementation. They do not establish native hit rates, memory savings or full v2 latency. The two ARM address-limit calls returned success but a subsequent getrlimit did not see a one-byte soft limit. Only the independent native preparation control exercised ENOMEM. The fixed-move failure guarantee remains unfulfilled. [Ordered host trials and resource-limit readback](evidence/host.json) · [Build identities](evidence/build.json)

## Device comparison

| Workload | Processes | Task 11 target Pss off / on (KiB) | v1 hits / attempts | v1 startup increment (ms) | Dedicated v2 Pss, hit rate and startup |
| --- | ---: | ---: | ---: | ---: | --- |
| fixture | 1 | 204 / 204 | 0 / 0 | 6.795 | Unmeasured |
| fixture | 10 | 2040 / 968.67 | 16 / 27 | 4.555 | Unmeasured |
| fixture | 30 | 6120 / 2109.33 | 60 / 87 | 15.586 | Unmeasured |
| reference | 1 | 220 / 100 | 0 / 0 | 50.09 | Unmeasured |
| reference | 10 | 2200 / 681 | 19 / 27 | 95.202 | Unmeasured |
| reference | 30 | 6600 / 2513.67 | 54 / 87 | 280.571 | Unmeasured |

The v1 measurements use the earlier reference-board image. The dedicated-board image was not queried. Host qualification stopped before device registration, baseline sampling, the 36 main trials, and the product allocator comparison. Device session time for this checkpoint was zero. [Task 11 hit rates and timing](../task11/shared_relro_poc.md#reference-board-results)
