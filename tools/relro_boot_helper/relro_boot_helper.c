/* One-use RELRO boot experiment. Supply fixed site parameters via -include.
   The host tests use only a local scratch tree and simulated security labels. */
#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include <errno.h>
#include <fcntl.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/stat.h>
#include <sys/xattr.h>
#include <time.h>
#include <unistd.h>

#ifndef SUBJECT_LABEL
#error Supply a trial configuration header (see test.c for the parameters)
#endif

#define NEXT TRIAL_DIR "/next"
#define PENDING TRIAL_DIR "/pending"
#define STAGE CACHE_DIR ".preparing"
#define CHILD STAGE "/" DOMAIN_NAME
#define RULE SUBJECT_LABEL " " OBJECT_LABEL " rwxat\n"

static int events = -1;

static int stamp(const char *step, int err)
{
    struct timespec now;
    if (clock_gettime(CLOCK_MONOTONIC, &now) < 0)
        return -1;
    return dprintf(events, "%lld.%09ld %s errno=%d\n",
                   (long long)now.tv_sec, now.tv_nsec, step, err);
}

static bool host_context(void)
{
    struct stat pid, user, mnt, init;
    return geteuid() == 0 && access(RULE_FILE, W_OK) == 0 &&
           stat("/proc/self/ns/pid", &pid) == 0 && pid.st_ino == HOST_PID_NS &&
           stat("/proc/self/ns/user", &user) == 0 && user.st_ino == HOST_USER_NS &&
           stat("/proc/self/ns/mnt", &mnt) == 0 && stat("/proc/1/ns/mnt", &init) == 0 &&
           mnt.st_dev == init.st_dev && mnt.st_ino == init.st_ino;
}

/* Read only a bounded, regular, root-controlled input. */
static ssize_t read_input(const char *path, mode_t mode, char *buf, size_t cap)
{
    int fd = open(path, O_RDONLY | O_CLOEXEC | O_NOFOLLOW | O_NONBLOCK);
    if (fd < 0)
        return -1;
    struct stat st;
    ssize_t n = -1;
    if (fstat(fd, &st) == 0) {
        if (!S_ISREG(st.st_mode) || st.st_uid != OWNER || st.st_gid != GROUP ||
            (st.st_mode & 07777) != mode || st.st_nlink != 1 ||
            st.st_size < 1 || (uint64_t)st.st_size >= cap) {
            errno = EINVAL;
        } else {
            n = read(fd, buf, cap);
            if (n >= 0 && n != st.st_size) {
                errno = EIO;
                n = -1;
            }
        }
    }
    int saved = errno;
    if (close(fd) < 0 && n >= 0)
        return -1;
    errno = saved;
    return n;
}

static bool valid_list(const char *s, size_t n, unsigned expected)
{
    size_t len = 0;
    unsigned count = 0;
    for (size_t i = 0; i < n; ++i) {
        unsigned char c = s[i];
        if (c == '\n') {
            if (len == 0)
                return false;
            ++count;
            len = 0;
        } else if (((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') ||
                    (c >= '0' && c <= '9') || c == '_' || c == '-' || c == '.') &&
                   len < 160) {
            ++len;
        } else {
            return false;
        }
    }
    return len == 0 && count == expected;
}

static int write_once(int fd, const char *buf, size_t n)
{
    ssize_t written = write(fd, buf, n);
    int saved = written < 0 ? errno : EIO;
    int rc = close(fd);
    if (written != (ssize_t)n) {
        errno = saved;
        return -1;
    }
    return rc;
}

static int prepare(void)
{
    char token[8], list[8192];
    bool pending = false, installed = false;
    const char *step = "start";
    int fd;
#define TRY(name, expression) do { step = (name); if ((expression) < 0) goto failed; } while (0)
#define MARK(name) TRY("timestamp", stamp((name), 0))
    MARK("start");
    ssize_t n = read_input(NEXT, 0600, token, sizeof(token));
    if (n < 0 && errno == ENOENT) {
        MARK("state-D-missing");
        goto done;
    }
    TRY("read-state", n);
    if (unlink(NEXT) < 0) {
        TRY("timestamp", stamp("state-D-unconsumed", errno));
        goto done;
    }
    MARK("consumed");
    if (n == 2 && !memcmp(token, "D\n", 2)) {
        MARK("state-D");
        goto done;
    }
    bool two = n == 3 && !memcmp(token, "E2\n", 3);
    if (!two && !(n == 4 && !memcmp(token, "E30\n", 4))) {
        step = "invalid-state";
        errno = EINVAL;
        goto failed;
    }
    MARK(two ? "state-E2" : "state-E30");
    n = read_input(two ? TRIAL_DIR "/E2" : TRIAL_DIR "/E30", 0644, list, sizeof(list));
    TRY("read-list", n);
    if (!valid_list(list, (size_t)n, two ? 2 : 30)) {
        step = "invalid-list";
        errno = EINVAL;
        goto failed;
    }
    MARK("list");
    TRY("open-rule", fd = open(RULE_FILE, O_WRONLY | O_CLOEXEC | O_NOFOLLOW));
    TRY("write-rule", write_once(fd, RULE, sizeof(RULE) - 1));
    MARK("grant");
    TRY("mkdir-stage", mkdir(STAGE, 0700));
    TRY("floor", setxattr(STAGE, LABEL_KEY, "_", 1, 0));
    if (removexattr(STAGE, TRANS_KEY) < 0 && errno != ENODATA) {
        step = "clear-transmute";
        goto failed;
    }
    MARK("stage");
    TRY("mkdir-child", mkdir(CHILD, 0700));
    TRY("ownership", chown(CHILD, ACCOUNT, PRIMARY_GROUP));
    TRY("child-mode", chmod(CHILD, 0700));
    TRY("child-label", setxattr(CHILD, LABEL_KEY, OBJECT_LABEL, sizeof(OBJECT_LABEL)-1, 0));
    TRY("transmute", setxattr(CHILD, TRANS_KEY, "TRUE", 4, 0));
    MARK("domain");
    TRY("parent-mode", chmod(STAGE, 0711));
    TRY("publish", renameat2(AT_FDCWD, STAGE, AT_FDCWD, CACHE_DIR, RENAME_NOREPLACE));
    MARK("published");
    TRY("open-selection", fd = open(PENDING, O_CREAT | O_EXCL | O_WRONLY | O_CLOEXEC, 0600));
    pending = true;
    TRY("write-selection", write_once(fd, list, (size_t)n));
    TRY("selection-mode", chmod(PENDING, 0644));
    TRY("select", renameat2(AT_FDCWD, PENDING, AT_FDCWD, SELECTION, RENAME_NOREPLACE));
    pending = false;
    installed = true;
    MARK("selected");
done:
    MARK("done");
    return 0;
failed: {
        int saved = errno;
        if (installed && unlink(SELECTION) < 0)
            stamp("cleanup-selection", errno);
        if (pending && unlink(PENDING) < 0)
            stamp("cleanup-pending", errno);
        stamp(step, saved);
        stamp("FAIL", saved);
        dprintf(STDERR_FILENO, "H01 FAIL %s errno=%d\n", step, saved);
        return 0;
    }
#undef MARK
#undef TRY
}

int main(void)
{
    struct timespec start;
    if (clock_gettime(CLOCK_MONOTONIC, &start) < 0)
        return 0;
    umask(0077);
    if (!host_context()) {
        char line[160];
        snprintf(line, sizeof(line), "%lld.%09ld H01 guard-exit pid=%ld ppid=%ld\n",
                 (long long)start.tv_sec, start.tv_nsec, (long)getpid(), (long)getppid());
        fputs(line, stderr);
        int fd = open(GUARD_FILE, O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW, 0600);
        if (fd >= 0)
            write_once(fd, line, strlen(line));
        return 0;
    }
    events = open(EVENT_FILE, O_WRONLY | O_CREAT | O_EXCL | O_CLOEXEC | O_NOFOLLOW, 0600);
    if (events < 0 || dprintf(events, "%lld.%09ld enter pid=%ld ppid=%ld\n",
                              (long long)start.tv_sec, start.tv_nsec,
                              (long)getpid(), (long)getppid()) < 0) {
        perror("H01 log");
        return 0;
    }
    prepare();
    close(events);
    return 0;
}
