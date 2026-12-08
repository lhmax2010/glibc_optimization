#define _GNU_SOURCE
#include <dlfcn.h>
#include <errno.h>
#include <inttypes.h>
#include <limits.h>
#include <link.h>
#include <malloc.h>
#include <pthread.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/utsname.h>
#include <unistd.h>

enum intent { EXPECTED, RESIDENT, UNKNOWN };
enum { HEAP, ANON, FILE_OTHER, DSO, UORD, FORD, HBLK, METRICS };
struct sample {
    uint64_t value[METRICS];
    unsigned threads;
    bool valid;
};

static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t ready = PTHREAD_COND_INITIALIZER;
static int (*work)(void);
static int work_result;
static bool done, stop;

static void *worker(void *unused)
{
    (void) unused;
    pthread_mutex_lock(&lock);
    for (;;) {
        while (!work && !stop)
            pthread_cond_wait(&ready, &lock);
        if (stop)
            break;
        work_result = work();
        work = NULL;
        done = true;
        pthread_cond_signal(&ready);
    }
    pthread_mutex_unlock(&lock);
    return NULL;
}

static int exercise(void *handle, const char *symbol, bool use_worker)
{
    if (!symbol)
        return 0;
    dlerror();
    int (*entry)(void) = (int (*)(void)) dlsym(handle, symbol);
    const char *error = dlerror();
    if (error || !entry) {
        fprintf(stderr, "dlsym: %s\n", error ? error : "null symbol");
        return -1;
    }
    if (!use_worker)
        return entry();
    pthread_mutex_lock(&lock);
    work = entry;
    done = false;
    pthread_cond_signal(&ready);
    while (!done)
        pthread_cond_wait(&ready, &lock);
    int result = work_result;
    pthread_mutex_unlock(&lock);
    return result;
}

static bool same_path(const char *observed, const char *target)
{
    static const char deleted[] = " (deleted)";
    size_t n = strlen(target);
    return strcmp(observed, target) == 0 ||
           (strncmp(observed, target, n) == 0 && strcmp(observed + n, deleted) == 0);
}

struct lookup { const char *target; bool found; };

static int find_phdr(struct dl_phdr_info *info, size_t size, void *arg)
{
    (void) size;
    struct lookup *lookup = arg;
    char path[PATH_MAX];
    const char *name = info->dlpi_name;
    lookup->found = name && *name &&
        (same_path(name, lookup->target) ||
         (realpath(name, path) && same_path(path, lookup->target)));
    return lookup->found;
}

static bool mapping_header(char *line, char **path)
{
    int offset = 0;
    unsigned long start, end, file_offset, inode;
    unsigned major, minor;
    char permissions[5];
    if (sscanf(line, "%lx-%lx %4s %lx %x:%x %lu %n", &start, &end,
               permissions, &file_offset, &major, &minor, &inode, &offset) != 7)
        return false;
    *path = line + offset;
    (*path)[strcspn(*path, "\n")] = '\0';
    return true;
}

static int in_maps(const char *target)
{
    FILE *file = fopen("/proc/self/maps", "r");
    if (!file)
        return -1;
    char buf[16384], line[PATH_MAX + 256];
    setvbuf(file, buf, _IOFBF, sizeof(buf));
    int found = 0;
    while (fgets(line, sizeof(line), file)) {
        char *path;
        if (mapping_header(line, &path) && same_path(path, target)) {
            found = 1;
            break;
        }
    }
    if (ferror(file))
        found = -1;
    fclose(file);
    return found;
}

static struct sample measure(const char *target)
{
    struct sample result = {0};
    struct mallinfo2 info = mallinfo2();
    result.value[UORD] = info.uordblks;
    result.value[FORD] = info.fordblks;
    result.value[HBLK] = info.hblkhd;
    FILE *file = fopen("/proc/self/smaps", "r");
    if (!file)
        return result;
    char buf[16384], line[PATH_MAX + 256];
    setvbuf(file, buf, _IOFBF, sizeof(buf));
    int bucket = -1;
    unsigned mappings = 0, dirty_fields = 0;
    while (fgets(line, sizeof(line), file)) {
        char *path;
        uint64_t kib;
        if (mapping_header(line, &path)) {
            ++mappings;
            if (strcmp(path, "[heap]") == 0)
                bucket = HEAP;
            else if (same_path(path, target))
                bucket = DSO;
            else if (*path == '/')
                bucket = FILE_OTHER;
            else
                bucket = ANON;
        } else if (bucket >= 0 && sscanf(line, "Private_Dirty: %" SCNu64 " kB", &kib) == 1) {
            ++dirty_fields;
            result.value[bucket] += kib * 1024;
        }
    }
    bool complete = !ferror(file) && mappings && mappings == dirty_fields;
    fclose(file);
    file = fopen("/proc/self/status", "r");
    if (!file)
        return result;
    setvbuf(file, buf, _IOFBF, sizeof(buf));
    while (fgets(line, sizeof(line), file))
        if (sscanf(line, "Threads: %u", &result.threads) == 1)
            break;
    result.valid = complete && !ferror(file) && result.threads > 0;
    fclose(file);
    return result;
}

static bool xml_snapshot(char *path, size_t size, const char *directory,
                         unsigned cycle, const char *phase)
{
    int length = snprintf(path, size, "%s/%04u-%s.xml", directory, cycle, phase);
    if (length < 0 || (size_t) length >= size)
        return false;
    FILE *file = fopen(path, "wx");
    if (!file)
        return false;
    char buf[16384];
    setvbuf(file, buf, _IOFBF, sizeof(buf));
    int result = malloc_info(0, file);
    return fclose(file) == 0 && result == 0;
}

static void row(unsigned cycle, const char *phase, int phdr, int maps,
                void *handle, int close_rc, int first_close_rc,
                int held_phdr, int held_maps, int work_rc, int trim_rc,
                struct sample sample, const char *xml)
{
    printf("%u\t%s\t%d\t%d\t%p\t%d\t%d\t%d\t%d\t%d\t%d\t%d",
           cycle, phase, phdr, maps, handle, close_rc, first_close_rc,
           held_phdr, held_maps, work_rc, trim_rc, sample.valid);
    for (unsigned i = 0; i < METRICS; ++i)
        printf("\t%" PRIu64, sample.value[i]);
    printf("\t%u\t%s\n", sample.threads, xml);
}

static bool number(const char *str, uint64_t *value)
{
    char *end;
    if (*str < '0' || *str > '9')
        return false;
    errno = 0;
    *value = strtoull(str, &end, 10);
    return !errno && !*end;
}

static int usage(const char *name)
{
    fprintf(stderr, "usage: %s -x fresh-xml-dir [-n cycles] [-w warmup] "
            "[-l bytes] [-r reason] [-s int_symbol] [-d] [-g] [-p] [-L] [-t] [-e] [-T] "
            "expected-to-unload|intended-resident|unknown /path/to/library\n", name);
    return 2;
}

static void grow(struct sample earlier, struct sample later, uint64_t *maximum)
{
    for (unsigned i = 0; i < METRICS; ++i)
        if (later.value[i] > earlier.value[i] &&
            later.value[i] - earlier.value[i] > maximum[i])
            maximum[i] = later.value[i] - earlier.value[i];
}

int main(int argc, char **argv)
{
    const char *directory = NULL, *reason = NULL, *symbol = NULL;
    uint64_t cycles = 100, warmup = 5, limit = 0;
    bool has_limit = false, duplicate = false, use_worker = false, trim = false;
    bool reopen_after_join = false;
    int flags = RTLD_NOW | RTLD_LOCAL, option;
    while ((option = getopt(argc, argv, "x:n:w:l:r:s:dgpLteT")) != -1) {
        switch (option) {
        case 'x': directory = optarg; break;
        case 'n': if (!number(optarg, &cycles)) return usage(argv[0]); break;
        case 'w': if (!number(optarg, &warmup)) return usage(argv[0]); break;
        case 'l': has_limit = number(optarg, &limit);
                  if (!has_limit) return usage(argv[0]);
                  break;
        case 'r': reason = optarg; break;
        case 's': symbol = optarg; break;
        case 'd': duplicate = true; break;
        case 'g': flags |= RTLD_GLOBAL; break;
        case 'p': flags |= RTLD_NODELETE; break;
        case 'L': flags = (flags & ~RTLD_NOW) | RTLD_LAZY; break;
        case 't': use_worker = true; break;
        case 'e': reopen_after_join = true; break;
        case 'T': trim = true; break;
        default: return usage(argv[0]);
        }
    }
    if (argc - optind != 2 || !directory || !*directory || !cycles || (use_worker && !symbol) ||
        (reopen_after_join && (!use_worker || (flags & RTLD_NODELETE))) ||
        cycles > UINT_MAX - 1 || warmup > UINT_MAX ||
        strpbrk(directory, "\r\n\t") || (reason && strpbrk(reason, "\r\n\t")))
        return usage(argv[0]);

    const char *label = argv[optind];
    enum intent intent;
    if (strcmp(label, "expected-to-unload") == 0)
        intent = EXPECTED;
    else if (strcmp(label, "intended-resident") == 0 && reason && *reason)
        intent = RESIDENT;
    else if (strcmp(label, "unknown") == 0)
        intent = UNKNOWN;
    else
        return usage(argv[0]);
    if (intent == RESIDENT && has_limit && limit != 0) {
        fprintf(stderr, "resident memory criterion requires zero growth\n");
        return 2;
    }

    struct utsname identity;
    if (uname(&identity) != 0 || strcmp(identity.machine, "armv7l") != 0 ||
        sizeof(void *) != 4 || sysconf(_SC_PAGESIZE) != 4096) {
        fprintf(stderr, "requires armv7l userspace with 4096-byte pages\n");
        return 2;
    }
    char target[PATH_MAX];
    if (!realpath(argv[optind + 1], target) || strpbrk(target, "\r\n\t")) {
        fprintf(stderr, "invalid library path\n");
        return 2;
    }
    char output_buffer[16384];
    setvbuf(stdout, output_buffer, _IOLBF, sizeof(output_buffer));
    pthread_t thread;
    if (use_worker && pthread_create(&thread, NULL, worker, NULL) != 0) {
        fprintf(stderr, "pthread_create failed\n");
        return 2;
    }

    puts("cycle\tphase\tR_phdr\tR_maps\tR_dlopen\tR_dlclose\tR_first_dlclose"
         "\tR_held_phdr\tR_held_maps\twork_rc\tM_trim_rc\tM_valid"
         "\tM_heap_PD_B\tM_other_anon_PD_B\tM_other_file_PD_B\tM_target_PD_B"
         "\tM_uordblks_B\tM_fordblks_B\tM_hblkhd_B\tM_threads\tM_xml");

    struct sample previous = {0}, baseline = {0};
    uint64_t step[METRICS] = {0}, increase[METRICS] = {0};
    unsigned comparisons = 0;
    bool operational = true, residency_ok = true;
    unsigned first = intent == RESIDENT ? 1 : (unsigned) warmup;
    for (unsigned cycle = 0; cycle <= cycles; ++cycle) {
        struct lookup lookup = {target, false};
        int close_rc = -2, first_close_rc = -2, work_rc = -2;
        int held_maps = -2, held_phdr = -2;
        uintptr_t handle_value = 0;
        if (cycle) {
            fprintf(stderr, "dlcycle begin %u\n", cycle);
            void *handle = dlopen(target, flags);
            handle_value = (uintptr_t) handle;
            if (!handle) {
                fprintf(stderr, "dlopen: %s\n", dlerror());
                operational = false;
            } else {
                void *extra = duplicate ? dlopen(target, flags) : NULL;
                if (duplicate && !extra)
                    operational = false;
                work_rc = exercise(handle, symbol, use_worker);
                if (extra) {
                    first_close_rc = dlclose(extra);
                    dl_iterate_phdr(find_phdr, &lookup);
                    held_phdr = lookup.found;
                    lookup.found = false;
                    held_maps = in_maps(target);
                    if (first_close_rc || held_phdr != 1 || held_maps != 1)
                        operational = false;
                }
                close_rc = dlclose(handle);
                if (close_rc || work_rc)
                    operational = false;
            }
            fprintf(stderr, "dlcycle end %u\n", cycle);
        }
        dl_iterate_phdr(find_phdr, &lookup);
        int maps = in_maps(target);
        if (maps < 0)
            operational = false;
        if (cycle && ((intent == EXPECTED && (lookup.found || maps != 0)) ||
                      (intent == RESIDENT && (!lookup.found || maps != 1))))
            residency_ok = false;

        struct sample sample = measure(target);
        char xml[PATH_MAX];
        bool saved = xml_snapshot(xml, sizeof(xml), directory, cycle, "sample");
        if (!sample.valid || !saved)
            operational = false;
        row(cycle, "sample", lookup.found, maps, (void *) handle_value, close_rc,
            first_close_rc, held_phdr, held_maps, work_rc, -2, sample, saved ? xml : "");
        if (cycle == first)
            baseline = sample;
        if (cycle > first && sample.valid && previous.valid && baseline.valid) {
            grow(previous, sample, step);
            grow(baseline, sample, increase);
            ++comparisons;
        }
        previous = sample;
        if (trim && cycle == cycles) {
            int result = malloc_trim(0);
            sample = measure(target);
            saved = xml_snapshot(xml, sizeof(xml), directory, cycle, "after-trim");
            if (!sample.valid || !saved)
                operational = false;
            row(cycle, "after-trim", lookup.found, maps, (void *) handle_value, close_rc,
                first_close_rc, held_phdr, held_maps, work_rc, result, sample, saved ? xml : "");
        }
    }

    if (use_worker) {
        pthread_mutex_lock(&lock);
        stop = true;
        pthread_cond_signal(&ready);
        pthread_mutex_unlock(&lock);
        int join_rc = pthread_join(thread, NULL);
        if (join_rc != 0)
            operational = false;
        struct lookup lookup = {target, false};
        dl_iterate_phdr(find_phdr, &lookup);
        fprintf(stderr, "worker exited R_phdr=%d R_maps=%d\n", lookup.found, in_maps(target));
        if (reopen_after_join && join_rc == 0) {
            void *handle = dlopen(target, flags);
            int close_rc = handle ? dlclose(handle) : -2;
            lookup.found = false;
            dl_iterate_phdr(find_phdr, &lookup);
            int maps = in_maps(target);
            fprintf(stderr, "after worker exit balanced cycle R_open=%d R_close=%d R_phdr=%d R_maps=%d\n",
                    handle != NULL, close_rc, lookup.found, maps);
            if (!handle || close_rc || maps < 0)
                operational = false;
        }
    }

    bool memory_ok = true;
    static const char *names[] = {"heap_PD", "other_anon_PD", "other_file_PD",
                                  "target_PD", "uordblks", "fordblks", "hblkhd"};
    for (unsigned i = 0; i < METRICS; ++i) {
        fprintf(stderr, "%s max_step_B=%" PRIu64 " max_from_baseline_B=%" PRIu64 "\n",
                names[i], step[i], increase[i]);
        if (step[i] > limit || (intent == RESIDENT && increase[i] > 0))
            memory_ok = false;
    }
    bool evaluate_memory = comparisons && (intent == RESIDENT || has_limit);
    fprintf(stderr, "intent=%s reason=%s Track_R=%s Track_M=%s comparisons=%u%s\n",
            label, reason ? reason : "unspecified",
            intent == UNKNOWN ? "REPORT_ONLY" : !operational ? "INVALID" : residency_ok ? "PASS" : "FAIL",
            intent == UNKNOWN ? "REPORT_ONLY" : !operational ? "INVALID" : !evaluate_memory ? "UNEVALUATED" :
            memory_ok ? "PASS" : "FAIL", comparisons, operational ? "" : " sampling_or_operation_error");
    if (fflush(stdout) != 0 || !operational)
        return 2;
    if (intent == UNKNOWN)
        return 0;
    if (!residency_ok || (evaluate_memory && !memory_ok))
        return 1;
    return evaluate_memory ? 0 : 2;
}
