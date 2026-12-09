/* Run each case in a fresh ARM process with eager_stats=2, mode 4.
   Retain guards and park workers to preserve marked pages at the snapshot. */
#define _GNU_SOURCE
#include <malloc.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

static pthread_barrier_t gate;
static const char *test;
static void *checked(size_t n)
{
    void *p = malloc(n);
    if (!p) _Exit(2);
    memset(p, 17, n);
    __asm__ volatile("" : : "r"(p) : "memory");
    return p;
}

/* Aged-mode candidates need two timer-driven passes. Use a real small
   free in the arena under test before and after reusing the larger span. */
static void tick(void)
{
    for (int i = 0; i < 4; ++i) {
        usleep(3000);
        free(checked(48));
    }
}

static void exercise(void)
{
    void *a = checked(32768), *b = checked(32768);
    void *c = checked(32768);
    if (strcmp(test,"top"))
        checked(256);
    if (!strcmp(test,"forward")) {
        free(b);
        tick();
        free(a);
    } else if (!strcmp(test,"backward")) {
        free(a);
        tick();
        free(b);
    } else if (!strcmp(test,"top")) {
        free(c);
        tick();
        free(b);
    } else {
        free(b);
        tick();
        void *v = NULL;
        if (posix_memalign(&v,8192,12288)) _Exit(2);
        memset(v, 91, 12288);
        __asm__ volatile("" : : "r"(v) : "memory");
        free(a);
    }
    tick();
}

static void *worker(void *unused)
{
    (void)unused;
    exercise();
    pthread_barrier_wait(&gate);
    for (;;) pause();
    return NULL;
}

int main(int argc,char **argv)
{
    if (argc != 2) return 2;
    test = argv[1];
    if (!strcmp(test,"arenas")) {
        pthread_t t;
        if (pthread_barrier_init(&gate,NULL,2) || pthread_create(&t,NULL,worker,NULL))
            return 2;
        exercise();
        pthread_barrier_wait(&gate);
        /* malloc_info provides an independent count of actually created arenas. */
        if (malloc_info(0,stdout)) return 2;
    } else {
        exercise();
    }
    return 0;
}
