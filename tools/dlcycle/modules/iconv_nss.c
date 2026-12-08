#include <dirent.h>
#include <grp.h>
#include <iconv.h>
#include <locale.h>
#include <pwd.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char *setting(const char *key, const char *fallback)
{
    const char *value = getenv(key);
    return value && *value ? value : fallback;
}

static locale_t try_locale(const char *name)
{
    if (!name || !*name || strcmp(name, "C") == 0 || strcmp(name, "POSIX") == 0)
        return (locale_t) 0;
    return newlocale(LC_ALL_MASK, name, (locale_t) 0);
}

static locale_t installed_locale(void)
{
    const char *requested = getenv("DLCYCLE_LOCALE");
    if (requested && *requested)
        return try_locale(requested);
    const char *candidates[] = {getenv("LC_ALL"), getenv("LANG"), "en_US.UTF-8", "C.UTF-8"};
    for (size_t i = 0; i < sizeof(candidates) / sizeof(candidates[0]); ++i) {
        locale_t locale = try_locale(candidates[i]);
        if (locale)
            return locale;
    }
    DIR *dir = opendir("/usr/lib/locale");
    if (!dir)
        return (locale_t) 0;
    locale_t locale = (locale_t) 0;
    struct dirent *entry;
    while (!locale && (entry = readdir(dir)))
        if (entry->d_name[0] != '.')
            locale = try_locale(entry->d_name);
    closedir(dir);
    return locale;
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
    locale_t locale = installed_locale();
    if (!locale) {
        fputs("newlocale: no usable non-C locale found\n", stderr);
        return 5;
    }
    freelocale(locale);
    return 0;
}
