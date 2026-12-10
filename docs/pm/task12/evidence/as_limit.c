/* Exercise only the preparation step using a private, already-live page. */
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <sys/mman.h>
#include <sys/resource.h>
#include <sys/syscall.h>
#include <string.h>
#include <unistd.h>

static int
apply_limit (const struct rlimit *limits, int legacy)
{
  if (legacy)
    {
      unsigned long args[2] = { limits->rlim_cur, limits->rlim_max };
      return syscall (SYS_setrlimit, RLIMIT_AS, args);
    }
  return setrlimit (RLIMIT_AS, limits);
}

int
main (int argc, char **argv)
{
  int legacy = argc == 2 && strcmp (argv[1], "legacy") == 0;
  size_t page = (size_t) sysconf (_SC_PAGESIZE);
  int fd = open ("/dev/zero", O_RDONLY);
  volatile unsigned char *original = mmap (NULL, page, PROT_READ | PROT_WRITE,
                                          MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
  struct rlimit before;
  if (fd < 0 || original == MAP_FAILED || getrlimit (RLIMIT_AS, &before))
    return 2;
  original[0] = 123;
  struct rlimit limited = before;
  limited.rlim_cur = 1;
  if (apply_limit (&limited, legacy))
    return 3;
  struct rlimit effective;
  if (getrlimit (RLIMIT_AS, &effective)) return 5;
  void *temporary = mmap (NULL, page, PROT_READ, MAP_PRIVATE, fd, 0);
  int saved_errno = errno;
  if (apply_limit (&before, legacy))
    return 4;
  int ok = temporary == MAP_FAILED && saved_errno == ENOMEM && original[0] == 123;
  if (temporary != MAP_FAILED)
    munmap (temporary, page);
  munmap ((void *)original, page);
  close (fd);
  printf ("{\"limit_read_back_as_one\":%s,\"temporary_map_errno\":%d,\"safe_preparation_failure\":%s}\n",
          effective.rlim_cur == 1 ? "true" : "false", saved_errno, ok ? "true" : "false");
  return ok ? 0 : 1;
}
