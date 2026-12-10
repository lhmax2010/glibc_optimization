/* Statically linked, fixed-inventory rollback. Build the path header from the
   verified stock RPM. The privileged installation accepts no path arguments. */
#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>
#include "restore-paths.h"

#ifndef TRIAL
#define TRIAL "/usr/.glibc-trial-rollback"
#endif
#ifndef SYSTEM_ROOT
#define SYSTEM_ROOT "/"
#endif

static int restore_one(int system, int stock, int ready, const char *path)
{
    char parent[PATH_MAX];
    if (strlen(path) >= sizeof parent || path[0] != '/') return -1;
    strcpy(parent, path + 1);
    char *base = strrchr(parent, '/');
    if (base == NULL) return -1;
    *base++ = 0;
    int flags = O_RDONLY | O_DIRECTORY | O_CLOEXEC;
    int dst = openat(system, parent, flags);
    int src = openat(ready, parent, flags);
    int anchor = openat(stock, parent, flags);
    int ok = 0;
    struct stat known, file;
    if (src < 0 || dst < 0 || anchor < 0 ||
        fstatat(anchor, base, &known, AT_SYMLINK_NOFOLLOW) ||
        !(S_ISLNK(known.st_mode) || S_ISREG(known.st_mode))) goto done;
    if (fstatat(src, base, &file, AT_SYMLINK_NOFOLLOW) == 0) {
        if (file.st_dev != known.st_dev || file.st_ino != known.st_ino ||
            renameat(src, base, dst, base)) goto done;
    } else {
        if (errno != ENOENT || fstatat(dst, base, &file, AT_SYMLINK_NOFOLLOW) ||
            file.st_dev != known.st_dev || file.st_ino != known.st_ino) goto done;
    }
    ok = fsync(dst) == 0 && fsync(src) == 0;
done:
    if (src >= 0) close(src);
    if (dst >= 0) close(dst);
    if (anchor >= 0) close(anchor);
    return ok ? 0 : -1;
}

int main(int argc, char **argv)
{
    (void)argv;
    if (argc != 1) return 2;
    int flags = O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC;
    int dst = open(SYSTEM_ROOT, flags);
    int stock = open(TRIAL "/stock", flags);
    int ready = open(TRIAL "/ready", flags);
    if (dst < 0 || stock < 0 || ready < 0) return 1;
    for (size_t i = 0; i < sizeof paths / sizeof paths[0]; ++i) {
        if (restore_one(dst, stock, ready, paths[i])) {
            fprintf(stderr, "rollback stopped at inventory entry %zu\n", i);
            return 1;
        }
    }
    return 0;
}
