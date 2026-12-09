#ifdef SWITCH
const char *lookup(unsigned n) {
    switch(n) {
    case 0: return "violet";
    case 1: return "indigo";
    case 2: return "blue";
    case 3: return "green";
    case 4: return "yellow";
    default: return "orange";
    }
}
#else
static const char *const colors[] = {"violet","indigo","blue","green","yellow","orange"};
const char *lookup(unsigned n) { return colors[n % 6]; }
#endif
