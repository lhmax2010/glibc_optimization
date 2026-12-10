#define _GNU_SOURCE
#include <dlfcn.h>
#include <elf.h>
#include <errno.h>
#include <fcntl.h>
#include <inttypes.h>
#include <link.h>
#include <poll.h>
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

struct ready { uintptr_t bias, lo, hi; uint64_t startup_ns; char build_id[129]; };
struct sample { unsigned long pd, sc, sd, pss, total; };
struct child {
    pid_t pid;
    int fd, status;
    unsigned shared, priv, hints, hits;
    char reason[40], collision[40];
    struct ready ready;
    struct sample sample;
};
static uint64_t now(void)
{
    struct timespec ts;
    if (clock_gettime(CLOCK_MONOTONIC, &ts)) abort();
    return (uint64_t)ts.tv_sec*1000000000 + ts.tv_nsec;
}
static int segment(struct dl_phdr_info *obj, size_t size, void *arg)
{
    (void)size;
    struct ready *r=arg;
    if (obj->dlpi_addr != r->bias) return 0;
    uintptr_t pg=(uintptr_t)getpagesize();
    for (int i=0;i<obj->dlpi_phnum;i++) {
        const ElfW(Phdr) *p=obj->dlpi_phdr+i;
        if (p->p_type==PT_GNU_RELRO) {
            uintptr_t a=obj->dlpi_addr+p->p_vaddr;
            r->lo=a & ~(pg-1); r->hi=(a+p->p_memsz)& ~(pg-1);
        }
        if (p->p_type==PT_NOTE && p->p_memsz && p->p_memsz<65536) {
            int mapped=0;
            for (int j=0;j<obj->dlpi_phnum;j++) {
                const ElfW(Phdr) *load=obj->dlpi_phdr+j;
                if (load->p_type==PT_LOAD && load->p_flags&PF_R && p->p_vaddr>=load->p_vaddr &&
                    (uint64_t)p->p_vaddr+p->p_memsz<=(uint64_t)load->p_vaddr+load->p_filesz) mapped=1;
            }
            if (!mapped) continue;
            const unsigned char *base=(const void *)(r->bias+p->p_vaddr);
            for (size_t off=0; off+sizeof(ElfW(Nhdr))<=p->p_memsz;) {
                ElfW(Nhdr) h;
                memcpy(&h,base+off,sizeof h);
                uint64_t desc=off+sizeof h+(((uint64_t)h.n_namesz+3)&~UINT64_C(3));
                uint64_t next=desc+(((uint64_t)h.n_descsz+3)&~UINT64_C(3));
                if (next>p->p_memsz) break;
                if (h.n_type==NT_GNU_BUILD_ID && h.n_namesz==4 && h.n_descsz<=64 &&
                    !memcmp(base+off+sizeof h,"GNU",4)) {
                    for (size_t j=0;j<h.n_descsz;j++)
                        snprintf(r->build_id+j*2,3,"%02x",base[desc+j]);
                }
                off=(size_t)next;
            }
        }
    }
    return 1;
}
#ifdef FIXTURE_CLIENT
extern int fixture_check(void);
#endif
static int worker(char **args)
{
    uint64_t start=strtoull(args[3],NULL,10);
    uintptr_t bias;
#ifdef FIXTURE_CLIENT
    Dl_info info;
    if (strcmp(args[0],"fixture") || !fixture_check()) return 11;
    uint64_t completed=now();
    if (!dladdr((const void *)fixture_check,&info)) return 13;
    bias=(uintptr_t)info.dli_fbase;
#else
    void *handle=dlopen(args[1],RTLD_NOW|RTLD_LOCAL);
    if (!handle) { fprintf(stderr,"%s\n",dlerror()); return 10; }
    {
        static const unsigned char expected[32]={0xba,0x78,0x16,0xbf,0x8f,0x01,0xcf,0xea,
            0x41,0x41,0x40,0xde,0x5d,0xae,0x22,0x23,0xb0,0x03,0x61,0xa3,0x96,0x17,
            0x7a,0x9c,0xb4,0x10,0xff,0x61,0xf2,0x00,0x15,0xad};
        const char *(*version)(int)=dlsym(handle,"OpenSSL_version");
        unsigned char *(*digest)(const unsigned char *,size_t,unsigned char *)=dlsym(handle,"SHA256");
        unsigned char output[32];
        if (!version || !digest || !version(0) || !version(0)[0] ||
            !digest((const unsigned char *)"abc",3,output) || memcmp(output,expected,32)) return 12;
    }
    uint64_t completed=now();
    struct link_map *map=NULL;
    if (dlinfo(handle,RTLD_DI_LINKMAP,&map) || !map) return 13;
    bias=map->l_addr;
#endif
    struct ready r={.startup_ns=completed-start,.bias=bias};
    dl_iterate_phdr(segment,&r);
    if ((!strcmp(args[0],"fixture") && !r.build_id[0]) || r.lo>=r.hi || write(atoi(args[2]),&r,sizeof r)!=sizeof r) return 14;
    close(atoi(args[2]));
    struct timespec t={.tv_sec=atoi(args[4])};
    while(nanosleep(&t,&t) && errno==EINTR) {}
    return 0;
}

static int observe(struct child *c)
{
    char path[80],line[1024],perm[5]; unsigned long a,b,kib,covered=0;
    snprintf(path,sizeof path,"/proc/%ld/smaps",(long)c->pid);
    FILE *f=fopen(path,"r");
    if (!f) return 0;
    int inside=0,ok=1,fields=0;
    while (fgets(line,sizeof line,f)) {
        if (sscanf(line,"%lx-%lx %4s",&a,&b,perm)==3) {
            if(inside && fields!=15) ok=0;
            inside=a<c->ready.hi && b>c->ready.lo;
            fields=0;
            if (inside) {
                if (a<c->ready.lo || b>c->ready.hi || strcmp(perm,"r--p")) ok=0;
                covered+=b-a;
            }
        } else if (sscanf(line,"Pss: %lu",&kib)==1) {
            c->sample.total+=kib;
            if (inside) {c->sample.pss+=kib;fields|=1;}
        } else if (inside && sscanf(line,"Private_Dirty: %lu",&kib)==1) {c->sample.pd+=kib;fields|=2;}
        else if (inside && sscanf(line,"Shared_Clean: %lu",&kib)==1) {c->sample.sc+=kib;fields|=4;}
        else if (inside && sscanf(line,"Shared_Dirty: %lu",&kib)==1) {c->sample.sd+=kib;fields|=8;}
    }
    ok &= !ferror(f) && (!inside || fields==15) && covered==c->ready.hi-c->ready.lo && c->sample.total>0;
    fclose(f);return ok;
}
static int launch(struct child *c, char **arg, int index, const int gate[2])
{
    int pipefd[2]; if (pipe(pipefd)) return 0;
    c->pid=fork();
    if (c->pid==0) {
        close(pipefd[0]);
        char log[48],fd[16],timebuf[32],tunables[4096];
        snprintf(log,sizeof log,"debug.%d",index);
        int out=open(log,O_WRONLY|O_CREAT|O_TRUNC,0600);
        if (out<0 || dup2(out,2)<0) _exit(20);
        close(out);
        if (snprintf(tunables,sizeof tunables,"glibc.rtld.shared_relro=%s:glibc.rtld.shared_relro_dir=%s:glibc.rtld.shared_relro_list=%s",arg[2],arg[3],arg[1])>=(int)sizeof tunables) _exit(21);
        if (setenv("GLIBC_TUNABLES",tunables,1) || setenv("LD_DEBUG","statistics",1)) _exit(22);
        snprintf(fd,sizeof fd,"%d",pipefd[1]);
        if (gate) {
            char unused;
            close(gate[1]);
            if (read(gate[0], &unused, 1) != 0) _exit(24);
            close(gate[0]);
        }
        snprintf(timebuf,sizeof timebuf,"%"PRIu64,now());
        execl("./lib/ld-linux.so.3","ld-linux.so.3","--library-path","./lib:.",
              (!strcmp(arg[0],"fixture")?"./fixture-client":"./measure"),"worker",arg[0],arg[1],fd,timebuf,arg[5],(char*)0);
        _exit(23);
    }
    close(pipefd[1]);c->fd=pipefd[0];
    return c->pid>0;
}
static int wait_ready(struct child *c)
{
    struct pollfd p={.fd=c->fd,.events=POLLIN};
    int ok=poll(&p,1,5000)>0 && read(c->fd,&c->ready,sizeof c->ready)==sizeof c->ready;
    close(c->fd);return ok;
}
static int collect_debug(struct child *c,int i)
{
    char path[48],line[1024];snprintf(path,sizeof path,"debug.%d",i);
    FILE *f=fopen(path,"r");if (!f) return 0;
    int found=0;
    while(fgets(line,sizeof line,f)) {
        char *p=strstr(line,"SR11 shared=");
        if (!p) p=strstr(line,"SR12 shared=");
        if (p && sscanf(p+5,"shared=%u private=%u hints=%u hits=%u reason=%39s",
                        &c->shared,&c->priv,&c->hints,&c->hits,c->reason)==5) {
            found++;
            const char *field=strstr(p," collision=");
            if (field && sscanf(field," collision=%39[a-z-]",c->collision)!=1) return 0;
        }
    }
    fclose(f);return found==1;
}
static int batch(char **args)
{
    int n=atoi(args[4]),started=0,ok=1;
    if (n<1 || n>30 || atoi(args[5])<1 || atoi(args[5])>20) return 30;
    int simultaneous = getenv("SR_COHORT_BARRIER") != NULL;
    int gate[2];
    if (simultaneous && (strcmp(args[2], "0") || pipe(gate))) return 30;
    struct child c[30]={0};
    for (int i=0;i<n && ok;i++) {
        ok=launch(c+i,args,i,simultaneous ? gate : NULL);
        if (ok) {started++; if (i==0 && !simultaneous) ok=wait_ready(c);}
    }
    if (simultaneous) { close(gate[1]); close(gate[0]); }
    for (int i=simultaneous ? 0 : 1;i<started && ok;i++) ok=wait_ready(c+i);
    for (int i=0;i<started && ok;i++) ok=!strcmp(c[i].ready.build_id,c[0].ready.build_id) && observe(c+i);
    if (!ok) for (int i=0;i<started;i++) kill(c[i].pid,SIGTERM);
    for (int i=0;i<started;i++) {
        int status=0;
        if (waitpid(c[i].pid,&status,0)!=c[i].pid || !WIFEXITED(status) || WEXITSTATUS(status)!=0) {
            fprintf(stderr,"worker %d wait status %d\n",i,status);
            ok=0;
        }
        if (!collect_debug(c+i,i)) ok=0;
    }
    if (!ok) {fprintf(stderr,"incomplete cohort (%d started)\n",started);return 31;}
    printf("{\"target_build_id\":");
    if (c[0].ready.build_id[0]) printf("\"%s\"",c[0].ready.build_id);
    else printf("null");
    printf(",\"workers\":[");
    for (int i=0;i<n;i++) {
        const struct sample *s=&c[i].sample;
        printf("%s{\"index\":%d,\"startup_ns\":%"PRIu64",\"target_pages\":%lu,"
               "\"private_dirty_kib\":%lu,\"shared_clean_kib\":%lu,\"shared_dirty_kib\":%lu,"
               "\"target_pss_kib\":%lu,\"process_pss_kib\":%lu,\"shared\":%u,\"private\":%u,"
               "\"hints\":%u,\"hits\":%u,\"reason\":\"%s\",\"correct\":true",
               i?",":"",i,c[i].ready.startup_ns,(unsigned long)((c[i].ready.hi-c[i].ready.lo)/getpagesize()),
               s->pd,s->sc,s->sd,s->pss,s->total,c[i].shared,c[i].priv,c[i].hints,c[i].hits,c[i].reason);
        if (c[i].collision[0]) printf(",\"collision\":\"%s\"",c[i].collision);
        putchar('}');
    }
    puts("]}");return ferror(stdout)?32:0;
}
int main(int argc,char **argv)
{
    if (argc==3 && !strcmp(argv[1],"record-sha256")) {
        /* Record v2 stores 36 boot bytes, six 32-bit fields, then the
           identity length, identity kind and the digest. */
        unsigned char bytes[34];
        int fd=open(argv[2],O_RDONLY|O_NOFOLLOW);
        uint32_t version;
        if (fd<0 || pread(fd,&version,sizeof version,36)!=sizeof version) return 42;
        if (version==3) {
            if (pread(fd,bytes+2,32,92)!=32) return 42;
        } else if (version!=2 || pread(fd,bytes,sizeof bytes,60)!=sizeof bytes ||
                   bytes[0]!=33 || bytes[1]!=2) return 42;
        close(fd);
        for (unsigned i=2;i<sizeof bytes;i++) printf("%02x",bytes[i]);
        return puts("")<0 || ferror(stdout);
    }
    if (argc==3 && !strcmp(argv[1],"flip")) {
        if (chmod(argv[2],0600)) return 40;
        int fd=open(argv[2],O_RDWR|O_NOFOLLOW);
        unsigned char v;
        int ok=fd>=0 && pread(fd,&v,1,0)==1;
        if (ok) { v^=1; ok=pwrite(fd,&v,1,0)==1; }
        if (fd>=0) close(fd);
        return chmod(argv[2],0400) || !ok ? 41 : 0;
    }
    if (argc==7 && !strcmp(argv[1],"worker")) return worker(argv+2);
    if (argc==8 && !strcmp(argv[1],"batch")) return batch(argv+2);
    return 2;
}
