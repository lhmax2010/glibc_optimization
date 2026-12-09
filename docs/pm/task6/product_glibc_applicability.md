# Product glibc applicability

These observations apply to the archived Task 4 loader and C library. The private receipt ties both files to the core capture by SHA-256. Binary offsets and product-specific control spellings are in the private receipt. [Task 9 product checks](../task9/product_checks.md)

| Feature | Evidence in the archived ELF | Supported conclusion |
| --- | --- | --- |
| The product’s eager page release | The loader contains the allocator tunable name and its environment alias, two distinct strings (private marker receipt, loader lines 12–13). | The loader carries the interface names from the supplied source review. The stock image denied the fixture launch, so the per-workload effect remains unmeasured. |
| Prelink support | Loader option and seven prelink failure-message strings (loader lines 2–3 and 5–11). | A prelink diagnostic path is present. These strings cannot identify DSOs that used it. |
| Initialization timing | Loader timing selector string (loader line 4). | The option is present. Startup time requires a separate measurement. |
| Sampling memory-error detector | Defined private dynamic object symbol for the detector control (loader symbol receipt, line 1). | The binary contains the control. A mapping shape alone cannot establish activation. |
| Compiler identification | Both ELF files carry the matching compiler identification string in the comment section (identity receipts, lines 4–5). | The archived files share a compiler tag. |

The archived binary evidence does not establish a thread-stack limit, per-cycle loader retention behavior, or a detector sampling rate. [Archived snapshot measurements](sampling_detector_cost.md)
