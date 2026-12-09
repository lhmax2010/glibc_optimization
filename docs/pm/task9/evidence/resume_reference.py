"""Resume an interrupted rotation from the last recorded target exit status."""
import argparse
import json
import re
import shlex
import subprocess
import time
from pathlib import Path
from reference_host import trial_order


def command(args, timeout):
    try:
        return subprocess.run(args, timeout=timeout, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT).stdout.decode(errors="replace").replace("\r","")
    except subprocess.TimeoutExpired:
        return ""


def main(args):
    order_file = args.results / "order.tsv"
    order = order_file.read_text().splitlines()
    plan = list(trial_order())
    for line, params in zip(order,plan):
        if line.split()[1] != "-".join(map(str,params)):
            raise ValueError("saved order differs from the requested rotation")
    adb=["sdb","-s",args.serial,"shell"]
    q=shlex.quote
    if not re.fullmatch(r"/[A-Za-z0-9._/-]+/memory-window\.[A-Za-z0-9]+",args.scratch):
        raise ValueError("unexpected session scratch path")
    events=args.receipts/"resume-events"
    def log(text):
        with events.open("a") as stream:
            print(round(time.time()),text,file=stream)
    def shell(text,timeout=8):
        return command(adb+[text],timeout)
    try:
        while len(order)<len(plan) and time.time()+args.seconds+35<args.deadline:
            uid=shell("id -u").strip()
            if uid not in ("0","5001"):
                command(["sdb","connect",args.serial],7)
                uid=shell("id -u").strip()
            if uid not in ("0","5001"):
                time.sleep(5)
                continue
            ready=shell("test -x "+q(args.scratch+"/lib/ld-linux.so.3")+" && echo READY")
            if "READY" not in ready:
                log("staged loader unavailable")
                time.sleep(5)
                continue
            load,group,rep=plan[len(order)]
            trial_id=f"{load}-{group}-{rep}"
            # Keep every arm within a workload/repetition at one duration.
            # Recoverable transport loss can consume part of the fixed booking.
            same=[f for f in order if f.split()[1].startswith(load+"-") and
                  f.split()[1].endswith("-"+str(rep))]
            if same:
                first_id=same[0].split()[1]
                duration=round(json.loads((args.results/(first_id+".json")).read_text())["elapsed_s"])
            else:
                remaining=plan[len(order):]
                warmups=sum(x[0] not in ("idle","tick","observer") for x in remaining)
                available=args.deadline-time.time()-45-3*warmups-len(remaining)*0.5
                duration=max(3,min(args.seconds,int(available/len(remaining)/3)*3))
            mode={"1":1,"6s":6,"6l":6,"7l":7,"uncounted":6}.get(group,0)
            tune=(f"glibc.malloc.eager_release={mode}:glibc.malloc.eager_stats={int(group!='uncounted')}"
                  f":glibc.malloc.eager_release_interval_ms={250 if group=='6s' else 1000}"
                  ":glibc.malloc.eager_release_budget=1048576:glibc.malloc.eager_release_walk_pages=256")
            if load=="shared":
                tune+=":glibc.malloc.arena_max=1"
            invocation=shlex.join(["env","GLIBC_TUNABLES="+tune,"./lib/ld-linux.so.3",
                                   "--library-path","./lib","./alloc_bench","--window",
                                   "w3" if load=="shared" else load,str(duration),str(int(group=="trim"))])
            text=shell("cd "+q(args.scratch)+" && unset GLIBC_TUNABLES MALLOC_MMAP_THRESHOLD_ "
                       "MALLOC_TRIM_THRESHOLD_ MALLOC_ARENA_MAX && "+invocation+"; echo STATUS=$?",duration+18)
            status=re.search(r"^STATUS=(\d+)$",text,re.M)
            if not status:
                log("transport interruption during "+trial_id)
                # A detached fixture may still be finishing. Avoid overlap.
                time.sleep(args.seconds+3)
                continue
            (args.results/(trial_id+".err")).write_text(text)
            (args.results/(trial_id+".json")).write_text("\n".join(line for line in text.splitlines() if line.startswith("{")))
            order.append(f"{len(order)+1}\t{trial_id}\t{status[1]}")
            order_file.write_text("\n".join(order)+"\n")
            log(f"{trial_id} role={'original' if uid=='0' else 'owner'}")
    finally:
        clean=shell("find "+q(args.scratch)+" -xdev -depth -delete; test ! -e "+q(args.scratch)+" && echo CLEANUP_VERIFIED")
        (args.receipts/"cleanup").write_text(clean)
        (args.receipts/"end-epoch").write_text(str(round(time.time()))+"\n")
        if "CLEANUP_VERIFIED" not in clean:
            raise RuntimeError("cleanup unverified")
    if len(order)!=len(plan):
        raise RuntimeError("device window closed before rotation completed")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("serial");p.add_argument("scratch")
    p.add_argument("results",type=Path);p.add_argument("receipts",type=Path)
    p.add_argument("seconds",type=int);p.add_argument("deadline",type=float)
    main(p.parse_args())
