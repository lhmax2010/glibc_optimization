# ARMv7l reference fixture toolchains

The fixtures use the public Tizen GBS reference configurations. Neither reference build establishes anything about the product TV’s glibc source or build recipe.

| Variant | Configuration used | Base snapshot | Unified snapshot |
| --- | --- | --- | --- |
| Clang | `config/gbs_llvm.conf` | `tizen-base-toolchain_20261127.122133` | `tizen-unified-toolchain_20261201.022643` |
| GCC | `config/gbs.conf` | `tizen-base_20261130.045135` | `tizen-unified_20261208.065531` |

Both repository config files had local user changes. The home configuration was older and was not selected. The active urls use moving `reference` paths. The RPM repository metadata matched the named archives byte for byte. Recorded metadata revisions were `1795829333`, `1796112749`, `1796042678` and `1796729822` in table order. GBS ran one package job at a time, with two fixture make jobs at most. The profile inputs were preserved. The build and temporary paths were directed into the workspace, and the local config changes were left out of the commits.

## ELF inspection

The inspection used GNU readelf on ARM ELF32 files. Compiler comments came from the pre-strip build-tree files because the packaged Clang fixture ELF files omit `.comment`. The test symbols are the static local of `inline_static()` and `Table<1>::value`. [Fixture source](../../../tools/dlcycle/modules/unique.cc)

| Reference build | Compiler or linker comment | Inline static | Template static |
| --- | --- | --- | --- |
| Clang | Clang 22.1.8, LLD 22.1.8 | `WEAK` | `WEAK` |
| GCC default | Tizen GCC 14.2.0, build stamp `20240801 4.7` | `UNIQUE` | `UNIQUE` |
| GCC with `-fno-gnu-unique` | Tizen GCC 14.2.0, build stamp `20240801 4.7` | `WEAK` | `WEAK` |

Both GBS package builds succeeded. The pre-strip Clang ELF also carried a Tizen GCC 14.2.0 comment with build stamp `20240801 1.1`. The logged fixture compile command invoked `clang++`. The observations cover `_ZZ13inline_staticvE5value` and `_ZN5TableILj1EE5valueE`. Clang did not emit STB_GNU_UNIQUE for the two probes. Default GCC emitted it for both. GCC with `-fno-gnu-unique` emitted neither. The special GCC recipe compiles the same source and also uses a different optimization setting from the default RPM build. These checks establish symbol bindings for the recorded recipes. [GBS spec](../../../tools/dlcycle/dlcycle.spec)

Both `libnodelete.so` builds show `FLAGS_1 NODELETE` from the fixture’s linker command. Both `libtls.so` builds import `__cxa_thread_atexit@CXXABI_1.3.7`. The reference Clang build’s ARM `libstdc++.so.6` exports that wrapper and imports `__cxa_thread_atexit_impl@GLIBC_2.18`. The glibc function is an indirect dependency of the fixture. Packaged ELF symbol dumps, pre-strip compiler comments, SHA-256 values and GBS logs are retained under `temp/task2/`. [Link recipes](../../../tools/dlcycle/Makefile) · [TLS fixture](../../../tools/dlcycle/modules/tls.cc)

These results answer the Task 1 open toolchain checks for the two reference profiles. Fixture residency intent and runtime observations are recorded separately. No product flag change follows from the static probe. [Task 1 taxonomy](../task1/track_r_table_review.md) · [RPi4 results](harness_results.md)
