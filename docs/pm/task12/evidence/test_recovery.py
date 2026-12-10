"""Exercise the patched replacement loop against a byte-array mapping backend."""
import argparse
from pathlib import Path
import subprocess
import tempfile

PREAMBLE = r"""
#include <assert.h>
#include <errno.h>
#include <setjmp.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
enum status { HINT, PUBLISHED, SHARED_OK, RESTORED, RESTORE_FAILED };
struct object { void *l_sr_view; int l_sr_image_fd; const char *l_name; };
enum { page = 4096, len = page * 2 };
static unsigned char backing[len], original[len], target_bytes[len];
static unsigned int shared_pages, private_pages, equal_pages, calls, releases;
static enum status last_status;
static int fail_file, fail_restore, native_errors;
static jmp_buf error;
static void *_test_map(void *address, size_t size, int prot, int flags, int fd, size_t offset)
{
    assert(size == page && (flags & MAP_FIXED) && (flags & MAP_PRIVATE));
    calls++;
    if (fd >= 0) {
        assert(fd == 42 && prot == PROT_READ && offset == 0);
        /* Model loss of the destination bytes before ENOMEM. */
        memset(address, 0, size);
        if (fail_file) { errno=ENOMEM; return MAP_FAILED; }
        memcpy(address, backing+offset, size);
    } else {
        assert((flags & MAP_ANONYMOUS) && prot == (PROT_READ | PROT_WRITE));
        if (fail_restore) { errno=ENOMEM; return MAP_FAILED; }
        memset(address, 0, size);
    }
    return address;
}
#define __mmap _test_map
static void _dl_sr_release(struct object *l) { assert(l->l_sr_view); l->l_sr_view=NULL; releases++; }
static void _dl_signal_error(int code, const char *name, void *unused, const char *message)
{
    assert(code==ENOMEM && name && !unused && strstr(message,"restore"));
    native_errors++;
    longjmp(error, 1);
}
static void commit(struct object *l, uintptr_t start, enum status st)
{
"""
MAIN = r"""
}
int main(void)
{
    for (int mode=0; mode<3; mode++) {
        for (size_t i=0;i<len;i++) backing[i]=original[i]=(i%251)+1;
        original[page+10]^=1;  /* Control page must never be replaced. */
        memcpy(target_bytes,original,len);
        struct object obj={backing,42,"fixture"};
        calls=releases=native_errors=shared_pages=equal_pages=0;
        private_pages=2;
        fail_file=mode!=0;
        fail_restore=mode==2;
        if (!setjmp(error)) {
            commit(&obj,(uintptr_t)target_bytes,HINT);
            assert(!native_errors && mode!=2);
            assert(memcmp(target_bytes,original,len)==0);
        } else {
            assert(native_errors==1 && mode==2 && last_status==RESTORE_FAILED);
        }
        assert(releases==1 && equal_pages==1);
        assert(shared_pages==(mode==0) && private_pages==2-shared_pages);
        assert(calls==1u+(mode!=0));
        if (mode==1) assert(last_status==RESTORED);
    }
    puts("equal-page replacement, full anonymous reconstruction and loader error: passed");
}
"""

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('patched_source',type=Path)
    p.add_argument('private_scratch',type=Path)
    a=p.parse_args()
    source=(a.patched_source/'elf/dl-shared-relro.c').read_text()
    start=source.index('  last_status = st == PUBLISHED')
    end=source.index('\n}',start)
    with tempfile.TemporaryDirectory(dir=a.private_scratch) as tmp:
        c=Path(tmp)/'recovery.c'
        exe=Path(tmp)/'recovery'
        c.write_text(PREAMBLE+source[start:end]+MAIN)
        subprocess.run(['cc','-std=gnu11','-O0','-Wall','-Wextra','-Werror',c,'-o',exe],check=True)
        subprocess.run([exe],check=True)
