/* Four-thread allocator workload. Latency excludes release jitter.
   Build with cc -O2 -std=c11 -pthread rt_alloc_latency.c -o rt_alloc_latency */
#define _GNU_SOURCE
#include <errno.h>
#include <inttypes.h>
#include <pthread.h>
#include <sched.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/auxv.h>
#include <sys/resource.h>
#include <sys/syscall.h>
#include <time.h>
#include <unistd.h>

enum { WORKERS = 3, SLOTS = 1024, PERIOD = 1000000, CYCLES = 60000 };
static pthread_barrier_t barrier;
static atomic_int stop;
static uint64_t elapsed[CYCLES], jitter[CYCLES], work[WORKERS], start;
static unsigned samples, overruns, missed, late;
static int cpu, same;
static cpu_set_t allowed;

static void require(int valid, const char *what)
{
    if (!valid) {
        fprintf(stderr, "INVALID %s\n", what);
        _Exit(2);
    }
}

static uint64_t now(void)
{
    struct timespec ts;
    require(clock_gettime(CLOCK_MONOTONIC, &ts) == 0, "clock");
    return ts.tv_sec * UINT64_C(1000000000) + ts.tv_nsec;
}

static void pin(void)
{
    cpu_set_t set, actual;
    CPU_ZERO(&set);
    CPU_SET(cpu, &set);
    require(sched_setaffinity(0, sizeof set, &set) == 0 &&
            sched_getaffinity(0, sizeof actual, &actual) == 0 &&
            CPU_EQUAL(&actual, &set), "affinity");
}

static void sync_threads(void)
{
    int r = pthread_barrier_wait(&barrier);
    require(r == 0 || r == PTHREAD_BARRIER_SERIAL_THREAD, "barrier");
}

static void *allocate(size_t bytes)
{
    volatile unsigned char *p = malloc(bytes);
    require(p != NULL, "allocation");
    p[0] = 1;
    p[bytes-1] = 2;
    return (void *)p;
}

static void *background(void *id)
{
    uintptr_t i = (uintptr_t)id;
    cpu_set_t actual;
    pid_t tid = (pid_t)syscall(SYS_gettid);
    require(sched_getscheduler(0) == SCHED_OTHER &&
            setpriority(PRIO_PROCESS, tid, 10) == 0 &&
            getpriority(PRIO_PROCESS, tid) == 10, "background priority");
    if (same)
        pin();
    else
        require(sched_getaffinity(0, sizeof actual, &actual) == 0 &&
                CPU_EQUAL(&actual, &allowed), "background mask");
    void *slots[SLOTS] = {0};
    uint64_t count = 0;
    uint32_t rng = 20260708u + i;
    sync_threads();
    while (now() < start)
        usleep(100);
    while (!atomic_load_explicit(&stop, memory_order_relaxed)) {
        rng ^= rng << 13;
        rng ^= rng >> 17;
        rng ^= rng << 5;
        unsigned s = rng % SLOTS;
        size_t n = 16u << ((rng >> 16) % 11);
        free(slots[s]);
        slots[s] = allocate(n);
        count++;
    }
    work[i] = count;
    for (int j = 0; j < SLOTS; j++)
        free(slots[j]);
    return NULL;
}

static void *periodic(void *unused)
{
    (void)unused;
    struct sched_param param = { .sched_priority = 50 };
    pin();
    require(sched_setscheduler(0, SCHED_FIFO, &param) == 0 &&
            sched_getscheduler(0) == SCHED_FIFO &&
            sched_getparam(0, &param) == 0 && param.sched_priority == 50,
            "FIFO 50 required");
    const unsigned sizes[] = {16,32,64,128,256,512,1024,2048,4096};
    void *blocks[9];
    start = now() + 100 * (uint64_t)PERIOD;
    sync_threads();
    for (unsigned tick = 1; tick <= CYCLES; ) {
        uint64_t target = start + (uint64_t)tick * PERIOD;
        struct timespec t = { target / 1000000000, target % 1000000000 };
        int e;
        do {
            e = clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, &t, NULL);
        } while (e == EINTR);
        require(e == 0, "absolute sleep");
        uint64_t wake = now();
        for (unsigned j = 0; j < 9; j++)
            blocks[j] = allocate(sizes[j]);
        for (unsigned j = 9; j > 0; j--)
            free(blocks[j-1]);
        uint64_t finish = now();
        elapsed[samples] = finish - wake;
        jitter[samples++] = wake - target;
        overruns += finish - wake > PERIOD;
        late += finish - target > PERIOD;
        /* Do not run a backlog at FIFO priority after a long delay. */
        unsigned next = (unsigned)((finish - start) / PERIOD) + 1;
        if (next > CYCLES + 1)
            next = CYCLES + 1;
        missed += next - tick - 1;
        tick = next;
    }
    atomic_store(&stop, 1);
    return NULL;
}

static int cmp(const void *a, const void *b)
{
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}

int main(int argc, char **argv)
{
    if (argc != 2 || (strcmp(argv[1], "free") && strcmp(argv[1], "same"))) {
        fprintf(stderr, "usage: %s free|same\n", argv[0]);
        return 2;
    }
    alarm(85);
    same = !strcmp(argv[1], "same");
    require(!getauxval(AT_SECURE), "secure execution");
    require(sched_getaffinity(0, sizeof allowed, &allowed) == 0 &&
            CPU_COUNT(&allowed) > 1, "multiple CPUs required");
    for (cpu = CPU_SETSIZE - 1; cpu >= 0 && !CPU_ISSET(cpu, &allowed); cpu--) {}
    require(!pthread_barrier_init(&barrier, NULL, WORKERS+1), "barrier init");
    pthread_t rt, workers[WORKERS];
    for (uintptr_t i = 0; i < WORKERS; i++)
        require(!pthread_create(&workers[i], NULL, background, (void *)i), "worker");
    require(!pthread_create(&rt, NULL, periodic, NULL), "RT create");
    require(!pthread_join(rt, NULL), "RT join");
    uint64_t ops = 0;
    for (int i = 0; i < WORKERS; i++) {
        require(!pthread_join(workers[i], NULL) && work[i], "worker join");
        ops += work[i];
    }
    require(samples && samples + missed == CYCLES, "cycle accounting");
    qsort(elapsed, samples, sizeof(*elapsed), cmp);
    qsort(jitter, samples, sizeof(*jitter), cmp);
    printf("{\"placement\":\"%s\",\"cpu\":%d,\"cpus\":%d,\"samples\":%u,"
           "\"over_ms\":%u,\"deadline_late\":%u,\"skipped\":%u,"
           "\"p50_ns\":%" PRIu64 ",\"p99_ns\":%" PRIu64 ",\"p999_ns\":%" PRIu64
           ",\"max_ns\":%" PRIu64 ",\"wake_p99_ns\":%" PRIu64
           ",\"ops\":%" PRIu64 ",\"ops_s\":%.2f}\n",
           argv[1], cpu, CPU_COUNT(&allowed), samples, overruns, late, missed,
           elapsed[(samples-1)/2], elapsed[(99*samples-1)/100],
           elapsed[(999*samples-1)/1000], elapsed[samples-1],
           jitter[(99*samples-1)/100], ops, ops / 60.0);
    return fflush(stdout) == 0 && !ferror(stdout) ? 0 : 2;
}
