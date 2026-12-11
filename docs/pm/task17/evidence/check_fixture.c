/* An ARM consumer-side integrity test with a synthetic page and no addresses. */
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

extern unsigned char *SHA256(const unsigned char *, size_t, unsigned char *);
enum { PAGE_BYTES = 4096, DIGEST_BYTES = 32, BOOT_BYTES = 16 };

static const char *read_owned(const char *path, uid_t owner, unsigned char *dst,
                              size_t size, const char *absent, const char *untrusted)
{
    int fd = open(path, O_RDONLY | O_NOFOLLOW | O_NONBLOCK | O_CLOEXEC);
    if (fd < 0)
        return absent;
    struct stat st;
    const char *status = NULL;
    if (fstat(fd, &st) || !S_ISREG(st.st_mode) || st.st_uid != owner ||
        (st.st_mode & (S_IWGRP | S_IWOTH)))
        status = untrusted;
    else if (st.st_size != (off_t) size)
        status = "length";
    else {
        size_t off = 0;
        while (off < size) {
            ssize_t n = read(fd, dst + off, size - off);
            if (n <= 0) {
                status = "read";
                break;
            }
            off += (size_t) n;
        }
    }
    close(fd);
    return status;
}

int main(int argc, char **argv)
{
    if (argc != 3)
        return 2;
    const unsigned char boot[BOOT_BYTES] = "control-boot-id";
    unsigned char record[BOOT_BYTES + DIGEST_BYTES], page[PAGE_BYTES];
    unsigned char original[PAGE_BYTES], digest[DIGEST_BYTES];
    for (size_t i = 0; i < sizeof(original); i++)
        original[i] = (i * 17 + 5) & 255;
    const unsigned char *result = original;
    /* The harness uses its real UID as the stand-in for the producer. */
    const char *why = read_owned(argv[1], getuid(), record, sizeof(record),
                                 "manifest-missing", "manifest-owner-or-mode");
    if (!why && memcmp(record, boot, BOOT_BYTES))
        why = "boot-id";
    if (!why)
        why = read_owned(argv[2], getuid(), page, sizeof(page),
                         "image-missing", "image-owner-or-mode");
    if (!why && (!SHA256(page, sizeof(page), digest) ||
                 memcmp(digest, record + BOOT_BYTES, DIGEST_BYTES)))
        why = "image-digest";
    if (!why && memcmp(original, page, sizeof(page)))
        why = "page-content";
    if (!why)
        result = page;
    /* Walk the selected bytes on both the accepted and fallback paths. */
    uint32_t value = 0;
    for (size_t i = 0; i < PAGE_BYTES; i++)
        value = value * 33u + result[i];
    printf("%s %u\n", why ? why : "accepted", value);
    return 0;
}
