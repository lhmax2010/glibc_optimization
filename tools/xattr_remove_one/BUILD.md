# Task 30 ARM build record

The host used the reference GBS ARMv7 sysroot and its Tizen GCC 14.2.0 cross tools. The private log records the literal directory, compiler wrappers and expanded command. The public command below uses `D01` for the reviewed directory path and `r` for the sysroot. The current working directory was the private Task 30 directory. The wrappers in `drivers` invoked the corresponding cross programs from the sysroot's emulation toolchain.

```sh
lib="$r/usr/lib/gcc/armv7l-tizen-linux-gnueabi/14.2.0"
"$PWD/drivers/gcc" -B"$PWD/drivers/" --sysroot="$r" -isystem "$lib/include" \
  -march=armv7-a -mfpu=neon -mfloat-abi=softfp -std=c11 -Wall -Wextra -Werror \
  -Os "-DAPPROVED_DIRECTORY=\"$D01\"" \
  -c ../../../tools/xattr_remove_one/xattr_remove_one.c -o restore_dir.o
drivers/ld --sysroot="$r" -static -s -o restore_dir \
  "$r/usr/lib/crt1.o" "$r/usr/lib/crti.o" "$lib/crtbeginT.o" restore_dir.o \
  -L"$lib" -L"$r/usr/lib" --start-group -lgcc -lgcc_eh -lc --end-group \
  "$lib/crtend.o" "$r/usr/lib/crtn.o"
sha256sum restore_dir
```

The static, stripped ARM EABI5 executable had SHA-256
`4ea8b5dd64d9eaa00d671e40fc2ed183b0535e8fc5a6f7f8fbad6224cc716d8b`.
The on-device digest matched before execution. The binary is excluded from publication.

The program accepts `[--check] DIRECTORY security.SMACK64PROCNAME rpm`. The directory must match the compiled absolute path. Both invocations open it without following a final symlink. The read must return exactly three bytes matching the expected argument. Check mode exits there. The modifying invocation calls the descriptor form of removexattr once and requires ENODATA on the second read. It has no retry or alternate target. The comparison and removal are separate operations. The caller must exclude concurrent updates.

Host tests with simulated file operations passed for read-only check, argument mismatches, absence, wrong value, trailing NUL, removal failure, failed postcondition and successful removal. These tests used a synthetic path. The sole device removal and independent checks are recorded in the [trial report](../../docs/pm/task30/README.md).
