#include <grp.h>
#include <iconv.h>
#include <locale.h>
#include <pwd.h>

int dlcycle_step(void)
{
    iconv_t conversion = iconv_open("ISO-2022-JP", "UTF-8");
    if (conversion == (iconv_t) -1 || iconv_close(conversion) != 0)
        return 1;
    if (!getpwnam("root") || !getgrnam("root"))
        return 1;
    locale_t locale = newlocale(LC_ALL_MASK, "C.UTF-8", (locale_t) 0);
    if (!locale)
        return 1;
    freelocale(locale);
    return 0;
}
