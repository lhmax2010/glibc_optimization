#include <grp.h>
#include <iconv.h>
#include <locale.h>
#include <pwd.h>
#include <stdio.h>
#include <stdlib.h>

static const char *setting(const char *key, const char *fallback)
{
    const char *value = getenv(key);
    return value && *value ? value : fallback;
}

int dlcycle_step(void)
{
    iconv_t conversion = iconv_open("UTF-8", setting("DLCYCLE_ENCODING", "ISO-8859-1"));
    if (conversion == (iconv_t) -1) {
        perror("iconv_open");
        return 1;
    }
    if (iconv_close(conversion) != 0) {
        perror("iconv_close");
        return 2;
    }
    if (!getpwnam(setting("DLCYCLE_USER", "root"))) {
        fputs("getpwnam failed\n", stderr);
        return 3;
    }
    if (!getgrnam(setting("DLCYCLE_GROUP", "root"))) {
        fputs("getgrnam failed\n", stderr);
        return 4;
    }
    locale_t locale = newlocale(LC_ALL_MASK, setting("DLCYCLE_LOCALE", "C"), (locale_t) 0);
    if (!locale) {
        perror("newlocale");
        return 5;
    }
    freelocale(locale);
    return 0;
}
