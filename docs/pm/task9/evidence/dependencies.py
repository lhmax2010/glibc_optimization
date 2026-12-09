"""Summarize static dependency evidence in an archived image and smaps snapshot."""
import json
import re
import subprocess
from collections import defaultdict, deque
from pathlib import Path

def read(path):
    return json.loads(Path(path).read_text())

def symbols(path):
    defs, und = set(), set()
    text = subprocess.check_output(["readelf","--dyn-syms","--wide",str(path)],text=True)
    for line in text.splitlines():
        fields = line.split()
        if len(fields) < 8 or not fields[0].rstrip(":").isdigit():
            continue
        name = fields[7]
        if fields[6] == "UND":
            und.add(name)
        elif fields[4] in ("WEAK","GLOBAL","UNIQUE") and fields[5] in ("DEFAULT","PROTECTED"):
            defs.add(name.replace("@@","@"))
            if "@@" in name:
                defs.add(name.partition("@")[0])
    return defs, und

def analyze():
    j = read("temp/task4/joined.private.json")
    dirty = read("temp/private/task7/dirty.json")
    root = Path("temp/task3c/mirror")
    ali = j["alias"]
    libs = {v["path"]:v for v in read("temp/task5/round2-scan.private.json")["libraries"]}
    links = read("temp/task2/tv/path_aliases_elf.json") | read("temp/task3c/verified_aliases.private.json")
    data, keys = {}, {}
    for alias in ("L1253","L1252"):
        target = next(p for p,a in ali.items() if a == alias)
        soname = libs[target]["soname"]
        defs, _ = symbols(root/target[1:])
        imports = {}
        for p,v in libs.items():
            if soname not in v["needed"] or p not in ali:
                continue
            local = root/p[1:]
            if local.is_file():
                _, und = symbols(local)
                imports[p] = sorted(und & defs)
        keys[alias] = {ali[p]:z for p,z in imports.items()}
        byproc = {}
        for pid, proc in sorted(j["pid_alias"].items(),key=lambda t:t[1]):
            if target not in dirty.get(pid,{}):
                continue
            mapped = dirty[pid]
            handles = {p:len(z) for p,z in imports.items() if p in mapped}
            # A unique executable-looking file mapping is an inferred root.
            # Images without a retained root cannot establish absence of imports.
            text = Path("temp/task4/smaps", pid+".smaps").read_text(errors="replace")
            paths = {m[1].removesuffix(" (deleted)") for m in re.finditer(
                r"^\w+-\w+ [r-][w-]x[p-s] \w+ \S+ \d+\s+(/[^\n]+)$",text,re.M)}
            roots = {links.get(p,p) for p in paths if
                     re.search(r"/(?:s?bin|libexec)/",p) and ".so" not in Path(p).name}
            exe = next(iter(roots)) if len(roots)==1 else None
            seen = {exe} if exe in libs else set()
            queue = deque([[exe]] if seen else [])
            path = None
            byson = defaultdict(list)
            for p in mapped:
                if p in libs:
                    byson[libs[p]["soname"]].append(p)
            while queue and path is None:
                chain = queue.popleft()
                for n in libs[chain[-1]]["needed"]:
                    candidates = byson[n]
                    if len(candidates)!=1:
                        continue
                    nxt = candidates[0]
                    if nxt == target:
                        path = [ali.get(x,"EXEC") for x in chain+[nxt]]
                        break
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append(chain+[nxt])
            active = [p for p,n in handles.items() if n]
            category = "a" if exe in active else "b" if active else "c"
            byproc[proc] = dict(group=j["group"][pid], category=category,
                executable_archived=exe in libs, needed_path=path,
                importers={ali[p]:n for p,n in handles.items()},
                unique_imports=len(set().union(*(imports[p] for p in active))),
                dirty_kib=sum(mapped[target]),relro_kib=mapped[target][0])
        data[alias]=byproc
    for k,procs in data.items():
        other=data["L1252" if k=="L1253" else "L1253"]
        for p,row in procs.items():
            row["dual"]=p in other
    Path("temp/private/task9/imports.json").write_text(json.dumps(keys))
    Path("docs/pm/task9/evidence/dependencies.json").write_text(json.dumps(data,indent=1)+"\n")

if __name__=="__main__":
    analyze()
