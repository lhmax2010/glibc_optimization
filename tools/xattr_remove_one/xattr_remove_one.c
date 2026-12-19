/* Restore one directory attribute after the package trial.
   Compile with the approved directory name. No default target. */
#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <sys/xattr.h>
#include <unistd.h>

#ifndef APPROVED_DIRECTORY
#error "Define APPROVED_DIRECTORY as a string literal"
#endif

int main(int argc, char **argv)
{
    static const char attribute[] = "security.SMACK64PROCNAME";
    static const char expected[] = "rpm";
    int check = argc == 5 && strcmp(argv[1], "--check") == 0;
    if (argc != 4 + check || argv[1 + check][0] != '/' ||
        strcmp(argv[1 + check], APPROVED_DIRECTORY) != 0 ||
        strcmp(argv[2 + check], attribute) != 0 ||
        strcmp(argv[3 + check], expected) != 0) {
        fputs("Invalid arguments\n", stderr);
        return 2;
    }

    const char *path = argv[1 + check];
    const char *name = argv[2 + check];
    const char *value = argv[3 + check];
    /* Bind both reads and the optional removal to the same directory. */
    int fd = open(path, O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
    if (fd < 0) {
        perror("open");
        return 3;
    }
    char buf[sizeof expected];
    ssize_t size = fgetxattr(fd, name, buf, sizeof buf);
    if (size < 0) {
        perror("fgetxattr");
        return 4;
    }
    if (size != sizeof expected - 1 || memcmp(buf, value, sizeof expected - 1)) {
        fputs("Unexpected value\n", stderr);
        return 5;
    }
    if (check) {
        printf("%s %s=%s\n", path, name, value);
        return 0;
    }
    if (fremovexattr(fd, name) < 0) {
        perror("fremovexattr");
        return 6;
    }
    if (fgetxattr(fd, name, buf, sizeof buf) != -1 || errno != ENODATA) {
        fputs("Absence unverified\n", stderr);
        return 7;
    }
    puts("Absence verified");
    return 0;
}
