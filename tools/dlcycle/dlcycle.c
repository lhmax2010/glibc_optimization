#define _GNU_SOURCE
#include <dlfcn.h>
#include <errno.h>
#include <inttypes.h>
#include <limits.h>
#include <link.h>
#include <malloc.h>
#include <pthread.h>
#include <signal.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/utsname.h>
#include <unistd.h>
#ifdef DLCYCLE_MTRACE
#include <mcheck.h>
#endif

enum intent { EXPECTED, RESIDENT, UNKNOWN };
enum { HEAP, ANON, FILE_OTHER, DSO, FOOTPRINT, UORD, FORD, HBLK, METRICS };
static const char *const metric_names[METRICS] = {
    "heap_PD", "other_anon_PD", "other_file_PD", "target_PD", "arena_plus_hblkhd",
    "uordblks", "fordblks", "hblkhd",
};
struct sample {
    uint64_t value[METRICS];
    unsigned threads;
    bool valid;
};

struct budget {
    uint64_t step, net;
    double slope;
};

struct series {
    uint64_t max_step;
    double sum_y, sum_xy;
};

#ifdef DLCYCLE_MTRACE
/* Distinct allocation sizes delimit phases in mtrace's standard event stream. */
static void *(*volatile marker_alloc)(size_t) = malloc;
static void (*volatile marker_free)(void *) = free;

static void trace_marker(size_t size)
{
    marker_free(marker_alloc(size));
}
#endif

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
    return n && (strcmp(observed, target) == 0 ||
                 (strncmp(observed, target, n) == 0 && strcmp(observed + n, deleted) == 0));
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
    result.value[FOOTPRINT] = (uint64_t) info.arena + info.hblkhd;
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

static bool row(unsigned cycle, const char *phase, int phdr, int maps,
                void *handle, int close_rc, int first_close_rc,
                int held_phdr, int held_maps, int work_rc, int trim_rc,
                struct sample sample, const char *xml, const char *mapped_path)
{
    printf("%u\t%s\t%d\t%d\t%p\t%d\t%d\t%d\t%d\t%d\t%d\t%d",
           cycle, phase, phdr, maps, handle, close_rc, first_close_rc,
           held_phdr, held_maps, work_rc, trim_rc, sample.valid);
    for (unsigned i = 0; i < METRICS; ++i)
        printf("\t%" PRIu64, sample.value[i]);
    printf("\t%u\t%s\t%s\n", sample.threads, xml, mapped_path);
    return !ferror(stdout);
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
            "[-l smaps_B] [-b footprint_B] [-S smaps_B_per_cycle] [-B footprint_B_per_cycle] "
            "[-U in_use_net_B] [-V in_use_B_per_cycle] "
            "[-c control_file] [-r reason] [-s int_symbol] [-d] [-g] [-p] [-L] [-t] [-e] [-T] [-N] "
            "expected-to-unload|intended-resident|unknown target\n"
            "       %s -x fresh-xml-dir [-n cycles] [-w warmup] -A [-J control_id] unknown\n", name, name);
    return 2;
}

static bool slope_limit(const char *text, double *value)
{
    char *end;
    if (*text < '0' || *text > '9')
        return false;
    errno = 0;
    *value = strtod(text, &end);
    return !errno && !*end && *value <= (double) UINT64_MAX;
}

static bool control_id_ok(const char *text)
{
    const char *allowed = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789._-";
    size_t length = strlen(text);
    return length && length < 64 && strspn(text, allowed) == length;
}

static bool read_control(const char *path, char *id, unsigned comparisons, struct budget *budgets)
{
    FILE *stream = fopen(path, "r");
    if (!stream)
        return false;
    char line[256];
    unsigned seen = 0;
    bool valid = true;
    while (fgets(line, sizeof(line), stream)) {
        char entry_id[64], metric[32], count[32], step[32], net[32], slope[32];
        uint64_t steps;
        struct budget entry;
        int n = 0;
        if (sscanf(line, "control-v1 %63s %31s %31s %31s %31s %31s %n",
                   entry_id, count, metric, step, net, slope, &n) != 6 ||
            !n || line[n] || !strchr(line, '\n') || !control_id_ok(entry_id) ||
            !number(count, &steps) || steps != comparisons ||
            !number(step, &entry.step) || !number(net, &entry.net) ||
            !slope_limit(slope, &entry.slope) || (seen && strcmp(id, entry_id))) {
            valid = false;
            break;
        }
        unsigned i = 0;
        while (i <= UORD && strcmp(metric_names[i], metric))
            ++i;
        if (i > UORD || (seen & (1u << i))) {
            valid = false;
            break;
        }
        strcpy(id, entry_id);
        budgets[i] = entry;
        seen |= 1u << i;
    }
    const unsigned required = (1u << (FOOTPRINT + 1)) - 1;
    valid = valid && !ferror(stream) && (seen & required) == required;
    fclose(stream);
    return valid;
}

static void update_series(struct series *s, unsigned x, uint64_t initial,
                          uint64_t previous, uint64_t current)
{
    if (current > previous && current - previous > s->max_step)
        s->max_step = current - previous;
    double delta = current >= initial ? (double) (current - initial) : -(double) (initial - current);
    s->sum_y += delta;
    s->sum_xy += x * delta;
}

static double series_slope(struct series s, unsigned comparisons)
{
    if (!comparisons)
        return 0;
    double n = (double) comparisons + 1;
    double mean_x = comparisons / 2.0;
    return (s.sum_xy - mean_x * s.sum_y) / (n * (n * n - 1) / 12);
}

static bool resolve_handle(void *handle, char *path)
{
    struct link_map *map = NULL;
    return dlinfo(handle, RTLD_DI_LINKMAP, &map) == 0 && map && map->l_name &&
           realpath(map->l_name, path) && !strpbrk(path, "\r\n\t") && in_maps(path) == 1;
}

int main(int argc, char **argv)
{
    const char *directory = NULL, *reason = NULL, *symbol = NULL, *control = NULL, *make_control = NULL;
    uint64_t cycles = 100, warmup = 5, smaps_limit = 0, alloc_limit = 0;
    uint64_t in_use_limit = 0;
    double smaps_slope = -1, alloc_slope = -1, in_use_slope = -1;
    bool has_smaps_limit = false, has_alloc_limit = false, has_in_use_limit = false;
    bool duplicate = false, use_worker = false, trim = false;
    bool reopen_after_join = false, bare = false, sampling = false;
    int flags = RTLD_NOW | RTLD_LOCAL, option;
    while ((option = getopt(argc, argv, "x:n:w:l:b:S:B:U:V:c:J:r:s:dgpLteTNA")) != -1) {
        switch (option) {
        case 'x': directory = optarg; break;
        case 'n': if (!number(optarg, &cycles)) return usage(argv[0]); break;
        case 'w': if (!number(optarg, &warmup)) return usage(argv[0]); break;
        case 'l': has_smaps_limit = number(optarg, &smaps_limit);
                  if (!has_smaps_limit || smaps_limit % 4096) return usage(argv[0]);
                  break;
        case 'b': has_alloc_limit = number(optarg, &alloc_limit);
                  if (!has_alloc_limit) return usage(argv[0]);
                  break;
        case 'S': if (!slope_limit(optarg, &smaps_slope)) return usage(argv[0]); break;
        case 'B': if (!slope_limit(optarg, &alloc_slope)) return usage(argv[0]); break;
        case 'U': has_in_use_limit = number(optarg, &in_use_limit);
                  if (!has_in_use_limit) return usage(argv[0]);
                  break;
        case 'V': if (!slope_limit(optarg, &in_use_slope)) return usage(argv[0]); break;
        case 'c': control = optarg; break;
        case 'J': make_control = optarg; break;
        case 'r': reason = optarg; break;
        case 's': symbol = optarg; break;
        case 'd': duplicate = true; break;
        case 'g': flags |= RTLD_GLOBAL; break;
        case 'p': flags |= RTLD_NODELETE; break;
        case 'L': flags = (flags & ~RTLD_NOW) | RTLD_LAZY; break;
        case 't': use_worker = true; break;
        case 'e': reopen_after_join = true; break;
        case 'T': trim = true; break;
        case 'N': bare = true; break;
        case 'A': sampling = true; break;
        default: return usage(argv[0]);
        }
    }
    if (argc - optind != (sampling ? 1 : 2) || !directory || !*directory || !cycles ||
        (use_worker && !symbol) || (has_smaps_limit != has_alloc_limit) ||
        ((smaps_slope >= 0 || alloc_slope >= 0) && !has_smaps_limit) ||
        (sampling && (bare || duplicate || symbol || trim || flags != (RTLD_NOW | RTLD_LOCAL))) ||
        (make_control && (!sampling || !control_id_ok(make_control))) ||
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
    if ((sampling && intent != UNKNOWN) || (control && intent != RESIDENT) ||
        (intent == RESIDENT && has_smaps_limit))
        return usage(argv[0]);
#ifdef DLCYCLE_MTRACE
    const char *trace_file = getenv("MALLOC_TRACE");
    if (!trace_file || !*trace_file || use_worker || warmup >= cycles) {
        fprintf(stderr, "mtrace requires MALLOC_TRACE, measured cycles and a single-threaded run\n");
        return 2;
    }
#endif
    unsigned first = intent == RESIDENT ? 1 : (unsigned) warmup;
    struct budget budgets[UORD + 1] = {0};
    char control_id[64] = "";

    struct utsname identity;
    if (uname(&identity) != 0 || strcmp(identity.machine, "armv7l") != 0 ||
        sizeof(void *) != 4 || sysconf(_SC_PAGESIZE) != 4096) {
        fprintf(stderr, "requires armv7l userspace with 4096-byte pages\n");
        return 2;
    }
    if (control && (first >= cycles || !read_control(control, control_id, (unsigned) cycles - first, budgets))) {
        fprintf(stderr, "invalid or incomparable resident control\n");
        return 2;
    }
    if (has_smaps_limit) {
        for (unsigned i = 0; i < FOOTPRINT; ++i)
            budgets[i] = (struct budget) {smaps_limit, smaps_limit, smaps_slope >= 0 ? smaps_slope : smaps_limit};
        budgets[FOOTPRINT] = (struct budget) {alloc_limit, alloc_limit, alloc_slope >= 0 ? alloc_slope : alloc_limit};
    }
    if (has_in_use_limit)
        budgets[UORD].net = in_use_limit;
    if (in_use_slope >= 0)
        budgets[UORD].slope = in_use_slope;
    char target[PATH_MAX] = "";
    const char *request = sampling ? "" : argv[optind + 1];
    if (!sampling) {
        if (bare ? (!*request || strpbrk(request, "/\r\n\t")) :
            (!realpath(request, target) || strpbrk(target, "\r\n\t"))) {
            fprintf(stderr, "invalid library argument\n");
            return 2;
        }
        if (!bare)
            request = target;
    }
    if (signal(SIGPIPE, SIG_IGN) == SIG_ERR)
        return 2;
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
         "\tM_arena_plus_hblkhd_B\tM_uordblks_B\tM_fordblks_B\tM_hblkhd_B\tM_threads\tM_xml\tR_mapped_path");

    struct sample previous = {0}, baseline = {0};
    struct series series[METRICS] = {0};
    unsigned comparisons = 0;
    bool operational = true, residency_ok = true, output_ok = !ferror(stdout);
#ifdef DLCYCLE_MTRACE
    bool tracing = false;
#endif
    for (unsigned cycle = 0; cycle <= cycles && output_ok; ++cycle) {
        char mapped_path[PATH_MAX] = "";
        struct lookup lookup = {target, false};
        int close_rc = -2, first_close_rc = -2, work_rc = -2;
        int held_maps = -2, held_phdr = -2;
        uintptr_t handle_value = 0;
#ifdef DLCYCLE_MTRACE
        if (cycle == warmup + 1) {
            mtrace();
            tracing = true;
        }
        if (tracing)
            trace_marker(249);
#endif
        if (cycle && !sampling) {
            fprintf(stderr, "dlcycle begin %u\n", cycle);
            void *handle = dlopen(request, flags);
            handle_value = (uintptr_t) handle;
            if (!handle) {
                fprintf(stderr, "dlopen: %s\n", dlerror());
                operational = false;
            } else {
                if (bare) {
                    if (!resolve_handle(handle, mapped_path)) {
                        mapped_path[0] = '\0';
                        fprintf(stderr, "cannot verify the soname's mapped path\n");
                        operational = false;
                    } else {
                        if (*target && !same_path(mapped_path, target)) {
                            fprintf(stderr, "soname resolved to a different mapped path\n");
                            operational = false;
                        }
                        strcpy(target, mapped_path);
                    }
                }
                void *extra = duplicate ? dlopen(request, flags) : NULL;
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
                if (work_rc)
                    fprintf(stderr, "fixture call failed rc=%d\n", work_rc);
                if (close_rc || work_rc)
                    operational = false;
            }
            fprintf(stderr, "dlcycle end %u\n", cycle);
        }
#ifdef DLCYCLE_MTRACE
        if (tracing)
            trace_marker(250);
#endif
        if (*target)
            dl_iterate_phdr(find_phdr, &lookup);
        int maps = *target ? in_maps(target) : 0;
        if (maps < 0)
            operational = false;
        if (cycle && ((intent == EXPECTED && (lookup.found || maps != 0)) ||
                      (intent == RESIDENT && (!lookup.found || maps != 1))))
            residency_ok = false;

#ifdef DLCYCLE_MTRACE
        if (tracing)
            trace_marker(251);
#endif
        struct sample sample = measure(target);
        char xml[PATH_MAX];
        bool saved = xml_snapshot(xml, sizeof(xml), directory, cycle, "sample");
        if (!sample.valid || !saved)
            operational = false;
        output_ok = row(cycle, "sample", lookup.found, maps, (void *) handle_value, close_rc,
                        first_close_rc, held_phdr, held_maps, work_rc, -2, sample, saved ? xml : "",
                        bare ? mapped_path : target)
                    && output_ok;
        if (cycle == first)
            baseline = sample;
        if (cycle > first && sample.valid && previous.valid && baseline.valid) {
            for (unsigned i = 0; i < METRICS; ++i)
                update_series(&series[i], cycle - first, baseline.value[i], previous.value[i], sample.value[i]);
            ++comparisons;
        }
        previous = sample;
        if (output_ok && trim && cycle == cycles) {
            int result = malloc_trim(0);
            sample = measure(target);
            saved = xml_snapshot(xml, sizeof(xml), directory, cycle, "after-trim");
            if (!sample.valid || !saved)
                operational = false;
            output_ok = row(cycle, "after-trim", lookup.found, maps, (void *) handle_value, close_rc,
                            first_close_rc, held_phdr, held_maps, work_rc, result, sample, saved ? xml : "",
                            bare ? mapped_path : target)
                        && output_ok;
        }
    }
#ifdef DLCYCLE_MTRACE
    if (tracing)
        muntrace();
#endif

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
            void *handle = dlopen(request, flags);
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
    if (fflush(stdout) != 0 || ferror(stdout))
        output_ok = false;
    operational = operational && output_ok;
    for (unsigned i = 0; i < METRICS; ++i) {
        bool growth = previous.value[i] >= baseline.value[i];
        uint64_t net = growth ? previous.value[i] - baseline.value[i] : baseline.value[i] - previous.value[i];
        double slope = series_slope(series[i], comparisons);
        fprintf(stderr, "%s max_step_B=%" PRIu64 " net_B=%s%" PRIu64 " slope_B_per_cycle=%.9g\n",
                metric_names[i], series[i].max_step, growth ? "" : "-", net, slope);
        if (i <= UORD) {
            struct budget budget = budgets[i];
            if ((i != UORD && series[i].max_step > budget.step) ||
                (growth && net > budget.net) || slope > budget.slope)
                memory_ok = false;
            if (make_control && operational && comparisons)
                fprintf(stderr, "control-v1\t%s\t%u\t%s\t%" PRIu64 "\t%" PRIu64 "\t%.17g\n",
                        make_control, comparisons, metric_names[i], series[i].max_step, growth ? net : 0,
                        slope > 0 ? slope : 0);
        }
    }
    bool evaluate_memory = comparisons && (intent == RESIDENT || has_smaps_limit);
    fprintf(stderr, "intent=%s reason=%s Track_R=%s Track_M=%s comparisons=%u control_run=%s%s\n",
            label, reason ? reason : "unspecified",
            !operational ? "INVALID" : intent == UNKNOWN ? "REPORT_ONLY" : residency_ok ? "PASS" : "FAIL",
            !operational ? "INVALID" : intent == UNKNOWN ? "REPORT_ONLY" : !evaluate_memory ? "UNEVALUATED" :
            memory_ok ? "PASS" : "FAIL", comparisons, control_id[0] ? control_id : "none",
            operational ? "" : output_ok ? " sampling_or_operation_error" : " stdout_error");
    if (!operational)
        return 2;
    if (intent == UNKNOWN)
        return 0;
    if (!residency_ok || (evaluate_memory && !memory_ok))
        return 1;
    return evaluate_memory ? 0 : 2;
}
