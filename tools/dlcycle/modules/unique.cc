inline int &inline_static()
{
    static int value;
    return value;
}

template <unsigned Tag> struct Table {
    static int value;
};
template <unsigned Tag> int Table<Tag>::value;

extern "C" int dlcycle_step()
{
    ++inline_static();
    ++Table<1>::value;
    return 0;
}
