static volatile int calls;

struct Counter {
    volatile int value;
    ~Counter() { calls = calls + value; }
};
thread_local Counter counter;

extern "C" int dlcycle_step()
{
    counter.value = 1;
    return 0;
}
