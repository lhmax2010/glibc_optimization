"""Run the actual optimized coalescing loop against an injectable mapping backend."""
from pathlib import Path
import subprocess
import sys
import tempfile

PRE = r'''
#include <assert.h>
#include <errno.h>
#include <setjmp.h>
#include <stdbool.h>
#include <stdint.h>
#include <string.h>
#include <sys/mman.h>
enum { page=4096, len=5*page };
enum status { HINT, PUBLISHED, SHARED_OK, RESTORED, RESTORE_FAILED };
struct object { const char *l_name; void *l_sr_view; int l_sr_image_fd; };
static unsigned char data[len], expected[len], image[len];
static unsigned int shared_pages, private_pages, equal_pages, map_calls;
static enum status last_status;
static int fault,closed,errors,producer_case;
static jmp_buf jump;
#define TIMED(which, expression) (expression)
static bool read_at(int fd,void *target,size_t size,size_t offset) {
    assert(fd==42 && producer_case);
    if (fault==3) return false;
    memcpy(target,image+offset,size);
    return true;
}
static void *__mmap(void *target,size_t size,int prot,int flags,int fd,size_t offset) {
    assert((flags & MAP_FIXED) && (flags & MAP_PRIVATE));
    if (fd==42) {
        assert(prot==PROT_READ && target==data+offset);
        if (producer_case) assert(offset==0 && size==len);
        else assert((offset==0 || offset==3*page) && size==2*page);
        memset(target,0,size);
        if (fault) return MAP_FAILED;
        memcpy(target,image+offset,size);
    } else {
        assert(fd==-1 && (flags&MAP_ANONYMOUS) && prot==(PROT_READ|PROT_WRITE));
        if (fault==2) return MAP_FAILED;
    }
    return target;
}
static void __close_nocancel(int fd) { assert(fd==42); closed++; }
static void _dl_sr_release(struct object *l) {
    if (l->l_sr_view) { __close_nocancel(l->l_sr_image_fd); l->l_sr_view=NULL; }
}
static void _dl_signal_error(int err,const char *name,void *unused,const char *message) {
    assert(err==ENOMEM && name && !unused && strstr(message,"restore")); errors++; longjmp(jump,1);
}
static void finish(struct object *l,enum status st,uintptr_t start) {
'''
POST = r'''
}
int main(void) {
    for (producer_case=0; producer_case<2; producer_case++) {
        for (fault=0; fault<(producer_case?4:3); fault++) {
            for (unsigned i=0;i<len;i++) expected[i]=image[i]=(unsigned char)(i*17u);
            if (!producer_case) expected[2*page+1]^=1;
            memcpy(data,expected,len);
            struct object l={"fixture",producer_case?NULL:image,42};
            shared_pages=equal_pages=map_calls=closed=errors=0; private_pages=5;
            if (!setjmp(jump)) {
                finish(&l,producer_case?PUBLISHED:HINT,(uintptr_t)data);
                assert(fault<2 && memcmp(data,expected,len)==0);
                assert(map_calls==(producer_case?1u:2u));
                assert(equal_pages==(producer_case?5u:4u));
                assert(shared_pages==(fault?0:equal_pages));
                assert(private_pages==5-shared_pages);
                if (fault) assert(last_status==RESTORED);
            } else {
                assert(fault>=2 && errors==1);
            }
            assert(closed==1);
        }
    }
}
'''
source,work = map(Path,sys.argv[1:])
s=source.read_text()
start=s.index('  bool producer = st == PUBLISHED;')
end=s.index('\n}',start)
with tempfile.TemporaryDirectory(dir=work) as d:
    c=Path(d)/'recovery.c'
    exe=Path(d)/'test'
    c.write_text(PRE+s[start:end]+POST)
    subprocess.run(['cc','-std=gnu11','-O0','-Wall','-Wextra','-Werror',c,'-o',exe],check=True)
    subprocess.run([exe],check=True)
