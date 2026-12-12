# Migrating the legacy crypto dependency

The host-side archive, including SHA-matched mapped files from both TV-C sweeps, contains 1,373 dynamic ARM images. 2 have an executable entry-point interpreter or executable ELF type. A direct dependency on L1252 appears in 26 images (26 libraries and 0 executables). 26 consumers were directly observed as identical bytes on TV-C. The archive primarily contains mapped libraries. It cannot establish the executable count for the entire installed image. The read-only TV RPM query verified package ownership for 21 of these 26 consumers. Unresolved paths retain their installation class and SONAME in the private ledger. [Ownership receipt](evidence/ownership.json)

Counts match versioned undefined dynamic names against the old ABI’s available definitions. An unversioned reference can match a default export. A consumer contributes once per distinct imported name. Runtime dynamic lookups and indirect dependency edges fall outside this count. [Inventory](evidence/crypto_inventory.py) · [Per-consumer counts](evidence/crypto.json) · [Task 9 dependency evidence](../task9/crypto_dependency_levers.md)

| Consumer | Image kind | Compatible names | API families (references) | TV-C observed | ELF importer verified | Package verified / alias |
| --- | --- | --- | --- | --- | --- | --- |
| L1058 | library | 3 | Low-level digest or cipher 3 | yes | yes | yes / K005 |
| L12 | library | 3 | Low-level digest or cipher 3 | yes | yes | yes / K003 |
| L1260 | library | 4 | Certificates and encoding 4 | yes | yes | yes / K006 |
| L1262 | library | 172 | Certificates and encoding 59, I/O and diagnostics 28, Keys and parameters 17, Low-level digest or cipher 9, Other ABI 23, Provider and algorithm selection 34, Randomness 2 | yes | yes | yes / K011 |
| L14 | library | 163 | Certificates and encoding 60, I/O and diagnostics 14, Keys and parameters 64, Other ABI 6, Provider and algorithm selection 19 | yes | yes | yes / K009 |
| L1432 | library | 12 | I/O and diagnostics 2, Provider and algorithm selection 10 | yes | yes | yes / K008 |
| L1661 | library | 15 | I/O and diagnostics 4, Keys and parameters 1, Provider and algorithm selection 10 | yes | yes | yes / K010 |
| L1927 | library | 2 | Low-level digest or cipher 1, Other ABI 1 | yes | yes | yes / K013 |
| L2051 | library | 6 | Provider and algorithm selection 6 | yes | yes | yes / K017 |
| L2112 | library | 432 | Certificates and encoding 88, I/O and diagnostics 48, Keys and parameters 47, Low-level digest or cipher 16, Other ABI 84, Provider and algorithm selection 147, Randomness 2 | yes | yes | yes / K012 |
| L2115 | library | 14 | Certificates and encoding 4, I/O and diagnostics 7, Provider and algorithm selection 3 | yes | yes | yes / K016 |
| L2240 | library | 6 | I/O and diagnostics 6 | yes | yes | yes / K019 |
| L2288 | library | 103 | Certificates and encoding 59, I/O and diagnostics 14, Keys and parameters 9, Other ABI 9, Provider and algorithm selection 12 | yes | yes | yes / K020 |
| L2319 | library | 143 | Certificates and encoding 4, I/O and diagnostics 2, Keys and parameters 72, Low-level digest or cipher 15, Provider and algorithm selection 48, Randomness 2 | yes | yes | yes / K021 |
| L2514 | library | 15 | Low-level digest or cipher 5, Other ABI 1, Provider and algorithm selection 8, Randomness 1 | yes | yes | yes / K014 |
| L2954 | library | 6 | Certificates and encoding 4, Other ABI 2 | yes | yes | yes / K007 |
| L2959 | library | 2 | Low-level digest or cipher 1, Provider and algorithm selection 1 | yes | yes | yes / K015 |
| L3022 | library | 16 | Certificates and encoding 2, I/O and diagnostics 4, Keys and parameters 2, Provider and algorithm selection 8 | yes | yes | yes / K018 |
| L33 | library | 1 | Provider and algorithm selection 1 | yes | yes | unverified (application directory) |
| L39 | library | 11 | I/O and diagnostics 2, Provider and algorithm selection 9 | yes | yes | unverified (application directory) |
| L57 | library | 32 | Certificates and encoding 7, I/O and diagnostics 7, Keys and parameters 1, Low-level digest or cipher 2, Other ABI 2, Provider and algorithm selection 12, Randomness 1 | yes | yes | unverified (application directory) |
| L59 | library | 17 | Certificates and encoding 4, I/O and diagnostics 7, Low-level digest or cipher 2, Other ABI 1, Provider and algorithm selection 3 | yes | yes | unverified (application directory) |
| L858 | library | 10 | Provider and algorithm selection 10 | yes | yes | yes / K001 |
| L90 | library | 6 | Provider and algorithm selection 6 | yes | yes | unverified (application directory) |
| L929 | library | 106 | Certificates and encoding 47, I/O and diagnostics 7, Keys and parameters 24, Low-level digest or cipher 3, Other ABI 4, Provider and algorithm selection 20, Randomness 1 | yes | yes | yes / K002 |
| N0028 | library | 4 | Low-level digest or cipher 1, Other ABI 1, Provider and algorithm selection 1, Randomness 1 | yes | yes | yes / K004 |

| Family | Consumers | Consumer/name pairs |
| --- | --- | --- |
| Provider and algorithm selection | 20 | 368 |
| Certificates and encoding | 12 | 342 |
| Keys and parameters | 9 | 237 |
| I/O and diagnostics | 14 | 152 |
| Other ABI | 11 | 134 |
| Low-level digest or cipher | 12 | 61 |
| Randomness | 7 | 10 |

**Migration checks.** Rebuild each consumer against the new SONAME and headers. Start with the largest consumer and its reverse dependencies. Replace low-level digest and cipher contexts with EVP operations, review key management and serialization against provider-backed EVP_PKEY APIs, and verify that required algorithms are available with the deployed provider configuration. Test certificate decoding, validation and I/O failures with representative input. Inventory ENGINE use separately from other names in the provider family. A symbol-family count does not demonstrate a behavioral incompatibility. [OpenSSL migration guide](https://docs.openssl.org/3.6/man7/ossl-guide-migration/)

Package aliases identify successful RPM file-owner queries on TV-C. An unverified owner remains unassigned. Inspect application executables and optional modules absent from the archive, then test all remaining direct and runtime-loaded users before removing L1252.
