#define _GNU_SOURCE
#include <dlfcn.h>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/resource.h>
#include <unistd.h>

/* Use a fresh process for each headroom. Preallocate stdio before limiting
   this process. A failed dlopen must not publish the target. */
int main(int argc, char **argv)
{
    if (argc != 3) return 2;
    const char *soname = argv[1];
    unsigned long extra = strtoul(argv[2], NULL, 10);
    unsigned long pages;
    FILE *statm = fopen("/proc/self/statm", "r");
    if (!statm || fscanf(statm, "%lu", &pages) != 1) return 2;
    fclose(statm);
    struct rlimit saved, limit;
    if (getrlimit(RLIMIT_AS, &saved)) return 2;
    limit = saved;
    limit.rlim_cur = pages * (unsigned long)getpagesize() + extra * 1024;
    if (setrlimit(RLIMIT_AS, &limit)) return 2;
    struct rlimit actual;
    if (getrlimit(RLIMIT_AS, &actual) || actual.rlim_cur != limit.rlim_cur) return 2;
    void *handle = dlopen(soname, RTLD_NOW | RTLD_LOCAL);
    const char *err = handle ? NULL : dlerror();
    if (setrlimit(RLIMIT_AS, &saved)) return 2;
    if (!handle) {
        int restore_error = err && strstr(err, "cannot restore shared RELRO mapping");
        if (!err || dlopen(soname, RTLD_NOLOAD | RTLD_NOW)) return 3;
        printf("{\"headroom_kib\":%lu,\"dlopen\":false,\"published\":false,\"restore_error\":%s}\n",
               extra, restore_error ? "true" : "false");
        return 0;
    }
    static const unsigned char expected[] = {
        0xba,0x78,0x16,0xbf,0x8f,0x01,0xcf,0xea,0x41,0x41,0x40,0xde,0x5d,0xae,0x22,0x23,
        0xb0,0x03,0x61,0xa3,0x96,0x17,0x7a,0x9c,0xb4,0x10,0xff,0x61,0xf2,0x00,0x15,0xad
    };
    unsigned char digest[32];
    unsigned char *(*sha)(const unsigned char *, size_t, unsigned char *) = dlsym(handle, "SHA256");
    if (!sha || !sha((const unsigned char *)"abc", 3, digest) ||
        memcmp(expected, digest, sizeof digest)) return 4;
    printf("{\"headroom_kib\":%lu,\"dlopen\":true,\"digest_correct\":true}\n", extra);
    return dlclose(handle) != 0;
}
