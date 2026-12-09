"""Collect product evidence with shipped utilities; launch the fixture normally.

Inputs are the private serial, image manifest, launcher key, product control
assignment and benchmark. Output is private until the conversion step.
"""
import argparse
import os
import re
import shlex
import subprocess
import time
from pathlib import Path


def main(args):
    start = time.monotonic()
    raw = args.raw
    raw.mkdir(parents=True, exist_ok=True)
    base = raw / "result"
    base.mkdir(exist_ok=True)
    stage = args.stage
    adb = ["sdb", "-s", args.serial]

    def shell(cmd, timeout=15):
        r = subprocess.run(adb+["shell", cmd], stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, timeout=timeout)
        return r.stdout.decode(errors="replace").replace("\r","")

    def run(*words, timeout=15):
        return shell(shlex.join(words),timeout)

    def save(name, text):
        (base / name).write_text(text)

    def valid_exe(pid):
        exe = run("readlink", f"/proc/{pid}/exe").strip()
        return exe if exe.startswith("/") and "\n" not in exe else None

    # Read-only host-issued system commands do not require installing a script.
    save("build", run("grep","^BUILD_ID=","/etc/os-release"))
    digests = []
    for line in (stage/"images").read_text().splitlines():
        alias, path = line.split(maxsplit=1)
        sha = run("sha256sum", path, timeout=35).split()
        digests.append(f"{alias} "+(sha[0] if sha and re.fullmatch(r"[0-9a-f]{64}",sha[0]) else "missing"))
    save("digests","\n".join(digests)+"\n")
    ps = run("ps","-e","-o","pid=,ppid=,comm=")
    (raw/"ps").write_text(ps)
    proc = {}
    for line in ps.splitlines():
        fields=line.split(None,2)
        if len(fields)==3 and fields[0].isdecimal() and fields[1].isdecimal():
            proc[fields[0]]=(fields[1],fields[2])
    if not proc:
        raise RuntimeError("process inventory unavailable")
    # Require a readable executable link to exclude kernel threads.
    # Pick evenly spaced ranks and move forward past unreadable or exited PIDs.
    pids=sorted(proc,key=int)
    sample=[]
    for i in range(15):
        start_idx=i*(len(pids)-1)//14
        for j in range(len(pids)):
            pid=pids[(start_idx+j)%len(pids)]
            if pid in sample:continue
            if valid_exe(pid):
                sample.append(pid)
                save(f"sample-{pid}",run("cat",f"/proc/{pid}/maps"))
                break
    save("sample","\n".join(sample)+"\n")
    parent=(stage/"parent").read_text().strip()
    parents=[p for p,(_,comm) in proc.items() if comm==parent or comm[:15]==parent]
    children=[p for p,(ppid,_) in proc.items() if ppid in parents]
    save("parents","\n".join(parents)+"\n")
    save("children","\n".join(children)+"\n")
    records=[]
    for pid in children:
        exe=valid_exe(pid) or ""
        save(f"exe-{pid}",exe)
        save(f"maps-{pid}",run("cat",f"/proc/{pid}/maps"))
        records.append("\t".join((pid,*proc[pid],exe)))
    save("sorted","\n".join(records)+"\n")
    scratch=run("mktemp","-d","/tmp/memory-window.XXXXXXXX").strip()
    if not re.fullmatch(r"/tmp/memory-window\.[a-zA-Z0-9]+",scratch):
        raise RuntimeError("scratch directory unavailable")
    try:
        subprocess.run(adb+["push",str(stage/"alloc_bench"),scratch+"/alloc_bench"],
                       check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=30)
        run("chmod","700",scratch+"/alloc_bench")
        switch=(stage/"switch").read_text().strip()
        order=[]
        for rep in (1,2,3):
            for index,load in enumerate(("idle","w2","sparse","observer")):
                groups=("default","disabled") if (rep+index)%2 else ("disabled","default")
                for group in groups:
                    if time.monotonic()-start > 24*60:
                        raise RuntimeError("device window limit")
                    ident=f"{load}-{group}-{rep}"
                    words=(["env",switch] if group=="disabled" else [])+[scratch+"/alloc_bench","--window",load,"15","0"]
                    # The trailer carries the target's exit status through SDB.
                    command="unset GLIBC_TUNABLES MALLOC_MMAP_THRESHOLD_ MALLOC_TRIM_THRESHOLD_ MALLOC_ARENA_MAX; "+shlex.join(words)+'; echo STATUS=$?'
                    text=shell(command,timeout=35)
                    save(ident+".raw",text)
                    status=re.search(r"^STATUS=(\d+)$",text,re.M)
                    rc=int(status[1]) if status else 2
                    rows=[line for line in text.splitlines() if line.startswith("{")]
                    if not rows:rc=rc or 2
                    save(ident+".json","\n".join(rows))
                    save(ident+".err","")
                    order.append(f"{len(order)+1}\t{ident}\t{rc}")
                    save("order.tsv","\n".join(order)+"\n")
                    if not rows and (rc in (126,127) or re.search(r"signed|permission denied",text,re.I)):
                        (raw/"execution-denied").write_text("normal launch denied\n")
                        return
    finally:
        run("rm","-f",scratch+"/alloc_bench")
        run("rmdir",scratch)
        cleanup=shell("test ! -e "+shlex.quote(scratch)+" && echo CLEANUP_VERIFIED")
        (raw/"cleanup").write_text(cleanup)
        (raw/"session_seconds").write_text(str(round(time.monotonic()-start))+"\n")
        if "CLEANUP_VERIFIED" not in cleanup:
            raise RuntimeError("cleanup unverified")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("serial")
    p.add_argument("stage",type=Path)
    p.add_argument("raw",type=Path)
    main(p.parse_args())
