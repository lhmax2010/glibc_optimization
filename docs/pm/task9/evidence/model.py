"""Calculate snapshot-specific alternatives with a per-process, per-image cap."""
import json
import re
from pathlib import Path
from collections import defaultdict

def read(p):
    return json.loads(Path(p).read_text())

def save(p, d):
    Path(p).write_text(json.dumps(d, indent=1)+"\n")

def main():
    out = Path("docs/pm/task9/evidence")
    pages, deps = read(out/"pages.json"), read(out/"dependencies.json")
    j=read("temp/task4/joined.private.json")
    dirty=read("temp/private/task7/dirty.json")
    a=read("temp/private/task7/a.json")
    services=read("temp/private/task6/services.json")
    chosen=read("temp/private/task6/report-summary.json")["groups"][0]["processes"]
    ids={v:k for k,v in j["pid_alias"].items()}
    member={p for p,_,_,_,_,_,_ in a["observed"]} | set(services)
    old=read("temp/private/task7/d.json")
    bykey=defaultdict(dict)
    def add(pid,k,kind,value):
        if value:
            bykey[pid,k][kind]=value
    # Keep the maximum copy for each image. Tie-breaking only assigns the
    # model saving to PIDs and can affect overlap with other alternatives.
    def consolidate(group, rel_only=False, emit=False):
        total=0
        for k in set().union(*(services[p].keys() for p in group)):
            v={p:sum(services[p].get(k,[0,0])[:1 if rel_only else 2]) for p in group}
            keep=max(v,key=lambda p:(v[p],p))
            total+=sum(v.values())-v[keep]
            if emit:
                for p in group:
                    if p!=keep:add(p,k,"service",v[p])
        return total
    data={"service":{"all_relro":consolidate(list(services),True),"group":chosen,
                     "group_relro":consolidate(chosen,True),"group_combined":consolidate(chosen,emit=True)}}
    caps={}
    for k in ("L1253","L1252","L2118","L1530","L02"):
        caps[k]=pages[k]["all_clear"] if k in pages else old[k]["caps"][2 if k=="L2118" else 1]
    amounts={}
    for p in member:
        amounts[p]={j["alias"][path]:v for path,v in dirty[ids[p]].items() if path in j["alias"]}
        for k,cap in caps.items():
            add(p,k,"layout",min(amounts[p].get(k,[0])[0],4*cap))
    data["layout_caps_pages"]=caps
    for k,pr in deps.items():
        for p,row in pr.items():
            if p not in member:continue
            if row["category"]=="b" and len(row["importers"])==1:
                add(p,k,"lazy",row["dirty_kib"])
            if k=="L1252" and row["dual"]:
                add(p,k,"migration",row["dirty_kib"])
    totals=defaultdict(int)
    total=0
    for (p,k),v in sorted(bykey.items()):
        cap=sum(amounts[p].get(k,[0,0]))
        for opt,n in v.items():totals[opt]+=min(cap,n)
        # Distinct partial-page interventions can cover different private pages.
        # Whole-image elimination already covers every byte on the same key.
        total+=min(cap,sum(v.values()))
    data.update(union_ceiling_kib=total, individual_kib=dict(totals), population=len(member))
    unresolved=[ids[p] for p,role,*_ in a["observed"] if role=="Unresolved application"]
    parent=ids["P196"]
    rss=sum(map(int,re.findall(r"^Rss:\s+(\d+) kB",Path("temp/task4/smaps",parent+".smaps").read_text(),re.M)))
    hyd={}
    for typ in ("common","hw"):
        gross=[]
        for limit in (1,2):
            n=0
            for path in a[typ]:
                vals=[sum(dirty[p].get(path,[0,0])[:limit]) for p in unresolved]
                n+=sum(vals)-max(vals,default=0)
            gross.append(n)
        hyd[typ]=dict(gross_kib=gross,net_kib=[x-rss for x in gross])
    data.update(parent_proxy_rss_kib=rss,hydra=hyd)
    save(out/"bounds.json",data)

if __name__=="__main__":
    main()
