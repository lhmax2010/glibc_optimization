#include <pthread.h>
#include <stdlib.h>
#include <string.h>

static void *thread_step(void *unused)
{
    (void) unused;
    volatile unsigned char *memory = malloc(32768);
    if (!memory)
        return (void *) 1;
    for (size_t i = 0; i < 32768; i += 4096)
        memory[i] = 1;
    free((void *) memory);
    return NULL;
}

int dlcycle_step(void)
{
    pthread_t thread;
    void *result;
    if (pthread_create(&thread, NULL, thread_step, NULL) ||
        pthread_join(thread, &result))
        return 1;
    return result != NULL;
}
