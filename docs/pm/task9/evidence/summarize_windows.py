"""Summarize complete rotated triplets; keep failed windows visible."""
import json
import sys
from pathlib import Path
from statistics import median

def summarize(trials):
    groups = {}
    by_id = {}
    for t in trials:
        key = (t["load"],t["group"])
        groups.setdefault(key,[]).append(t)
        by_id[key+(t["rep"],)]=t
    summary = {}
    for (load,group),rows in groups.items():
        key = f"{load}/{group}"
        if any(r["status"]!="ok" for r in rows):
            summary[key]={"status":"failed","valid":sum(r["status"]=="ok" for r in rows)}
            continue
        out = summary[key]={"status":"ok" if len(rows)==3 else "incomplete", "completed":len(rows),
                            "window_seconds":[round(r["elapsed_s"]) for r in rows]}
        for name in ("user_us","sys_us","minflt","ops","elapsed_s","rss_mean_kib"):
            out[name]=median(r[name] for r in rows)
        for name in ("free_ns","valley_kib"):
            out[name]=[median(r[name][i] for r in rows) for i in range(3)]
        for name in ("walks","advised_bytes"):
            if all(name in r for r in rows):
                out[name]=median(r[name] for r in rows)
        out["minor_per_s"]=median(r["minflt"]/r["elapsed_s"] for r in rows)
        if load=="observer":continue
        reference="disabled" if group in ("disabled","default") else "0"
        raw,work,rate,retained,avoided=[],[],[],[],[]
        out["paired_deltas"]=[]
        raw_rates=[]
        def cpu(r):return r["user_us"]+r["sys_us"]
        def rss(r):return r["valley_kib"][-1] if r["valleys"] else r["rss_mean_kib"]
        for r in rows:
            rep=r["rep"]
            b=by_id.get((load,reference,rep))
            obs=by_id.get(("observer",group if reference=="disabled" else "0",rep))
            ob=by_id.get(("observer",reference,rep))
            if not b or b["status"]!="ok":continue
            d=r["minflt"]-b["minflt"]
            raw_rates.append(r["minflt"]/r["elapsed_s"]-b["minflt"]/b["elapsed_s"])
            cpu_delta=cpu(r)-cpu(b)
            out["paired_deltas"].append(dict(rep=rep, raw_cpu_us=cpu_delta,
                raw_minor=d, signed_raw_us_per_minor=cpu_delta/d if d else None,
                low_denominator=abs(d)<32))
            if d>0:raw.append(cpu_delta/d)
            m=by_id.get((load,"1",rep))
            if m and m["status"]=="ok" and rss(b)>rss(m):
                retained.append(100*(rss(b)-rss(r))/(rss(b)-rss(m)))
            if not obs or not ob or any(x["status"]!="ok" for x in (obs,ob)):continue
            def corrected(x,observer,field):
                v=cpu(x) if field=="cpu" else x[field]
                overhead=cpu(observer) if field=="cpu" else observer[field]
                return v-overhead*x["elapsed_s"]/observer["elapsed_s"]
            if not b["ops"] or not r["ops"]:continue
            scale=r["ops"]/b["ops"]
            faults=corrected(r,obs,"minflt")-scale*corrected(b,ob,"minflt")
            rate.append(faults/r["elapsed_s"])
            if faults>=32:
                work.append((corrected(r,obs,"cpu")-scale*corrected(b,ob,"cpu"))/faults)
            if m and m["status"]=="ok" and m["ops"]:
                denom=corrected(m,ob,"minflt")/m["ops"]-corrected(b,ob,"minflt")/b["ops"]
                if denom>0:
                    avoided.append(100*(1-faults/r["ops"]/denom))
        for name,values in (("raw_us_per_extra_minor",raw),("raw_extra_minor_per_s",raw_rates),("work_us_per_extra_minor",work),
                            ("extra_minor_per_s",rate),("retained_pct",retained),
                            ("avoided_pct",avoided)):
            out[name+"_valid_pairs"]=len(values)
            out[name]=median(values) if values else None
    return summary

if __name__=="__main__":
    rows=json.loads(Path(sys.argv[1]).read_text())
    Path(sys.argv[2]).write_text(json.dumps(summarize(rows),indent=1)+"\n")
