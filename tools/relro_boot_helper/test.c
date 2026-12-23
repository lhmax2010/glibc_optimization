/* Build this translation unit alone. Run in an empty private workspace. */
#define TRIAL_DIR "."
#define NEXT_FILE "./next"
#define PENDING_FILE "./pending"
#define RULE_FILE "mock-policy"
#define CACHE_DIR "cache"
#define DOMAIN_NAME "domain"
#define SUBJECT_LABEL "L01"
#define OBJECT_LABEL "C01"
#define LABEL_KEY "user.test.label"
#define TRANS_KEY "user.test.transmute"
#define OWNER getuid()
#define GROUP getgid()
#define ACCOUNT OWNER
#define PRIMARY_GROUP GROUP
#define HOST_PID_NS 0
#define HOST_USER_NS 0
#define EVENT_FILE "events"
#define GUARD_FILE "guard"
#define SELECTION "selection"
#define main boot_main
#include "relro_boot_helper.c"
#undef main
#include <assert.h>
#include <stdlib.h>

static void put(const char *file, mode_t mode, const char *body)
{
    int fd = open(file, O_WRONLY | O_CREAT | O_EXCL, mode);
    assert(fd >= 0 && fchmod(fd, mode) == 0);
    assert(write_once(fd, body, strlen(body)) == 0);
}

static void check(const char *file, mode_t mode, const char *body)
{
    char buf[1024];
    ssize_t n = read_input(file, mode, buf, sizeof(buf));
    assert(n == (ssize_t)strlen(body) && !memcmp(buf, body, (size_t)n));
}

static void run(const char *key)
{
    events = open(EVENT_FILE, O_CREAT | O_TRUNC | O_RDWR, 0600);
    assert(events >= 0 && prepare() == 0);
    char buf[2048] = {0};
    assert(pread(events, buf, sizeof(buf)-1, 0) > 0 && strstr(buf, key));
    close(events);
    assert(unlink(EVENT_FILE) == 0);
}

static void drop_tree(void)
{
    assert(rmdir(CACHE_DIR "/" DOMAIN_NAME) == 0 && rmdir(CACHE_DIR) == 0);
}

int main(void)
{
    char tmp[] = "boot-test-XXXXXX";
    assert(mkdtemp(tmp) && chdir(tmp) == 0);
    put(RULE_FILE, 0600, "");
    put(NEXT_FILE, 0600, "D\n");
    assert(boot_main() == 0 && access(GUARD_FILE, F_OK) == 0);
    check(NEXT_FILE, 0600, "D\n");
    run("state-D ");
    run("state-D-missing");
    put(NEXT_FILE, 0600, "E3\n");
    run("invalid-state");
    put(NEXT_FILE, 0644, "E2\n");
    run("read-state");
    assert(unlink(NEXT_FILE) == 0 && symlink("guard", NEXT_FILE) == 0);
    run("read-state");
    assert(unlink(NEXT_FILE) == 0);
    put(NEXT_FILE, 0600, "E2\n");
    put("E2", 0644, "relative/path\nlibb.so\n");
    run("invalid-list");
    struct stat original;
    assert(stat(RULE_FILE, &original) == 0 && original.st_size == 0);
    assert(!valid_list("a+b\n", 4, 1) && !valid_list("a", 1, 1));
    assert(unlink("E2") == 0);
    const char *pair = "liba.so\nlibb.so\n";
    put("E2", 0644, pair);
    put(NEXT_FILE, 0600, "E2\n");
    run("done");
    check(RULE_FILE, 0600, RULE);
    check(SELECTION, 0644, pair);
    struct stat st;
    assert(stat(CACHE_DIR, &st) == 0 && (st.st_mode & 07777) == 0711);
    const char *d = CACHE_DIR "/" DOMAIN_NAME;
    assert(stat(d, &st) == 0 && (st.st_mode & 07777) == 0700);
    char v[32];
    assert(getxattr(d, TRANS_KEY, v, sizeof(v)) == 4 && !memcmp(v, "TRUE", 4));
    assert(getxattr(d, LABEL_KEY, v, sizeof(v)) == 3 && !memcmp(v, "C01", 3));
    drop_tree();
    put(NEXT_FILE, 0600, "E2\n");
    run("FAIL");
    check(SELECTION, 0644, pair);
    assert(access(PENDING_FILE, F_OK) < 0 && unlink(SELECTION) == 0);
    drop_tree();
    char list[512] = "";
    for (int i = 0; i < 30; ++i)
        sprintf(list + strlen(list), "lib%d.so\n", i);
    put("E30", 0644, list);
    put(NEXT_FILE, 0600, "E30\n");
    run("done");
    check(SELECTION, 0644, list);
    drop_tree();
    assert(unlink(SELECTION) == 0 && unlink(RULE_FILE) == 0);
    assert(unlink("E2") == 0 && unlink("E30") == 0 && unlink(GUARD_FILE) == 0);
    assert(chdir("..") == 0 && rmdir(tmp) == 0);
    puts("PASS guard, D, missing, invalid, permissions, symlink, list filter, E2, conflict, E30");
}
