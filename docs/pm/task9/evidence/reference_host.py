"""Stream each reference trial to the host while respecting an absolute deadline."""
import argparse
import json
import re
import shlex
import subprocess
import time
from pathlib import Path

def trial_order():
    for rep in range(1,4):
        for index,load in enumerate(("idle","tick","w2","sparse","w3","w4","shared","observer")):
            groups=["0","1","6s","6l","7l"]
            if load in ("idle","tick"):groups.append("trim")
            if load=="w2":groups.append("uncounted")
            if load=="shared":groups=["0","1","6l"]
            if load=="observer":groups=["0"]
            i=(rep+index-1)%len(groups)
            for group in groups[i:]+groups[:i]:
                yield load,group,rep

def run(args):
    raw=args.raw;raw.mkdir(exist_ok=True)
    result=raw/"result";result.mkdir(exist_ok=True)
    adb=["sdb","-s",args.serial]
    def shell(s,seconds=12):
        resp=subprocess.run(adb+["shell",s],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=seconds)
        return resp.stdout.decode(errors="replace").replace("\r","")
    def push(src,dst):
        subprocess.run(adb+["push",str(src),dst],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=45)
    ident=shell("id -u").strip()
    start=time.time()
    (raw/"user").write_text(ident)
    loc=shell("mktemp -d "+shlex.quote(args.parent+"/memory-window.XXXXXXXX")).strip()
    if not re.fullmatch(re.escape(args.parent)+r"/memory-window\.[A-Za-z0-9]+",loc):
        raise RuntimeError("scratch creation failed")
    (raw/"scratch").write_text(loc)
    prefix="cd "+shlex.quote(loc)+" && "
    clean_env="unset GLIBC_TUNABLES MALLOC_MMAP_THRESHOLD_ MALLOC_TRIM_THRESHOLD_ MALLOC_ARENA_MAX; "
    def bench(words,timeout):
        return shell(prefix+clean_env+shlex.join(words)+'; echo STATUS=$?',timeout)
    order=[]
    try:
        push(args.archive,loc+"/fixtures.tar")
        if "STAGED" not in shell(prefix+"tar -xzf fixtures.tar && echo STAGED",35):
            raise RuntimeError("fixture staging failed")
        for mode in [4,6,7]:
            for name in ["forward","backward","top","align","arenas"]:
                label=f"bitmap-{mode}-{name}"
                tune=f"glibc.malloc.eager_release={mode}:glibc.malloc.eager_stats=2:glibc.malloc.eager_release_interval_ms=1"
                text=bench(["env","GLIBC_TUNABLES="+tune,"./lib/ld-linux.so.3","--library-path","./lib","./bitmap",name],8)
                (result/(label+".err")).write_text(text)
                (result/(label+".xml")).write_text(text)
                if "MINCORE marked=" not in text:raise RuntimeError("bitmap preflight failed")
        for mode in [6,7]:
            for name in ["backward","top"]:
                tune=f"glibc.malloc.eager_release={mode}:glibc.malloc.eager_stats=2:glibc.malloc.eager_release_interval_ms=1:glibc.malloc.eager_release_budget=0:glibc.malloc.top_pad=262144"
                text=bench(["env","GLIBC_TUNABLES="+tune,"./lib/ld-linux.so.3","--library-path","./lib","./bitmap",name],8)
                (result/f"control-{mode}-{name}.err").write_text(text)
        for load,group,rep in trial_order():
            if time.time()+args.seconds+35>=args.deadline:break
            ident=f"{load}-{group}-{rep}"
            mode={"1":1,"6s":6,"6l":6,"7l":7,"uncounted":6}.get(group,0)
            tune=(f"glibc.malloc.eager_release={mode}:glibc.malloc.eager_stats={int(group!='uncounted')}"
                  f":glibc.malloc.eager_release_interval_ms={250 if group=='6s' else 1000}"
                  ":glibc.malloc.eager_release_budget=1048576:glibc.malloc.eager_release_walk_pages=256")
            if load=="shared":tune+=":glibc.malloc.arena_max=1"
            text=bench(["env","GLIBC_TUNABLES="+tune,"./lib/ld-linux.so.3","--library-path","./lib",
                        "./alloc_bench","--window","w3" if load=="shared" else load,str(args.seconds),str(int(group=="trim"))],args.seconds+18)
            status=re.search(r"^STATUS=(\d+)$",text,re.M)
            if not status:raise RuntimeError("transport interrupted before target exit status")
            (result/(ident+".err")).write_text(text)
            (result/(ident+".json")).write_text("\n".join(line for line in text.splitlines() if line.startswith("{")))
            order.append(f"{len(order)+1}\t{ident}\t{status[1]}")
            (result/"order.tsv").write_text("\n".join(order)+"\n")
    finally:
        outcome=shell("find "+shlex.quote(loc)+" -xdev -depth -delete; test ! -e "+shlex.quote(loc)+" && echo CLEANUP_VERIFIED")
        (raw/"cleanup").write_text(outcome)
        (raw/"session_seconds").write_text(str(round(time.time()-start))+"\n")
        if "CLEANUP_VERIFIED" not in outcome:raise RuntimeError("scratch cleanup unverified")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("serial");p.add_argument("parent");p.add_argument("archive",type=Path);p.add_argument("raw",type=Path)
    p.add_argument("seconds",type=int);p.add_argument("deadline",type=float,help="absolute Unix time")
    run(p.parse_args())
