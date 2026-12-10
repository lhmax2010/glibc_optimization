/* The stock image boots its ext4 root read-only. The watchdog needs a
   working mount syscall even when the newly installed loader cannot exec. */
#define _GNU_SOURCE
#include <errno.h>
#include <linux/magic.h>
#include <sys/mount.h>
#include <sys/stat.h>
#include <sys/vfs.h>
#include <unistd.h>

int main(int argc,char **argv)
{
    (void)argv;
    if (argc != 1 || geteuid() != 0) return 2;
    struct stat st;
    if (lstat("/var/lib/glibc-trial/armed",&st) || !S_ISREG(st.st_mode) ||
        st.st_uid != 0 || lstat("/var/lib/glibc-trial/confirmed",&st)==0 || errno!=ENOENT)
        return 1;
    struct statfs fs;
    if (statfs("/",&fs) || fs.f_type != EXT4_SUPER_MAGIC) return 1;
    if (!(fs.f_flags & MS_RDONLY)) return 0;
    unsigned long keep = MS_NOSUID | MS_NODEV | MS_NOEXEC | MS_SYNCHRONOUS |
                         MS_DIRSYNC | MS_NOATIME | MS_NODIRATIME | MS_RELATIME;
    return mount(NULL,"/",NULL,MS_REMOUNT | (fs.f_flags & keep),NULL) ? 1 : 0;
}
