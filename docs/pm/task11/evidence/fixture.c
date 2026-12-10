/* 51,200 ARM32 pointer slots, or 200 KiB before linker alignment. */
static const char data[] = "abcd";
#define FOUR data, data+1, data+2, data+3
/* Use distinct named repetition stages to avoid macro argument expansion. */
#define A FOUR,FOUR,FOUR,FOUR
#define B A,A,A,A
#define C B,B,B,B
#define D C,C,C,C
#define E D,D,D,D
#define F E,E,E,E
static const char *const table[] __attribute__((used)) = {F,F,F,D,D};
_Static_assert(sizeof(table)/sizeof(table[0]) == 51200, "wrong table length");
int fixture_check(void)
{
    const char *const *base = table;
    __asm__ ("" : "+r"(base));
    for (unsigned i=0; i<sizeof(table)/sizeof(table[0]); ++i)
        if (*base[i] != data[i%4]) return 0;
    return 1;
}
