"""Convert private product captures into an aliased experiment receipt."""
import json,re,sys
from collections import Counter
from pathlib import Path
r=Path('temp/private/task9');raw=Path(sys.argv[1]);out=Path('docs/pm/task9/evidence')
j=lambda p:json.loads(Path(p).read_text())
base=next(raw.rglob('digests')).parent
release=lambda x:next((s.split('=',1)[1].strip('"\r ') for s in x.splitlines() if s.startswith('BUILD_ID=')),None)
old=release(Path('temp/task2/tv/identity.raw').read_text(errors='replace'))
new=release((base/'build').read_text())
assert old and new
reference=j(r/'image-reference.json')
actual=dict(line.split() for line in (base/'digests').read_text().splitlines())
matches={k:'missing' if actual.get(k,'missing')=='missing' else 'same' if actual[k]==h else 'different' for k,h in reference.items()}
def maps(path):
 if not path.exists():return []
 result=[]
 for line in path.read_text(errors='replace').splitlines():
  s=line.split(None,5)
  if len(s)<5 or not re.fullmatch(r'[0-9a-f]+-[0-9a-f]+',s[0]):continue
  a,b=map(lambda x:int(x,16),s[0].split('-'))
  result.append((a,b,s[1],s[4],s[5] if len(s)>5 else ''))
 return result
def shapes(rows):
 count=0
 for i,(a,b,prot,inode,path) in enumerate(rows):
  if prot!='---p' or path or inode!='0':continue
  end=a
  for lo,hi,flags,ino,name in rows[i:]:
   if lo!=end or name or ino!='0' or flags not in ('rw-p','---p') or hi>a+132*1024:break
   end=hi
   if end==a+132*1024:
    count+=flags=='---p';break
 return count
samples=[]
for pid in (base/'sample').read_text().split():
 rows=maps(base/f'sample-{pid}')
 samples.append({'sample':len(samples)+1,'read':bool(rows),'reservations':shapes(rows) if rows else None})
arch=j('temp/task4/process_metadata.private.json')
join=j('temp/task4/joined.private.json')
dirty=j('temp/private/task7/dirty.json')
hyd=j('temp/private/task7/a.json')
old_kids=[pid for pid,row in arch.items() if row['PPid']==str(join['launcher'])]
process={s[0]:s for line in (base/'sorted').read_text(errors='replace').splitlines() if len(s:=line.split('\t'))==4}
# The archived launcher is the inner member of a same-comm parent/child
# pair. Apply that structural test before selecting the direct children.
parent_candidates=set((base/'parents').read_text().split())
inner={pid for pid in parent_candidates if pid in process and process[pid][1] in parent_candidates}
parents=inner or parent_candidates
kids=[];coh={'common':[],'hw':[]}
for pid in (base/'children').read_text().split():
 if pid not in process or process[pid][1] not in parents:continue
 exe=(base/f'exe-{pid}').read_text(errors='replace').strip()
 paths={z[4] for z in maps(base/f'maps-{pid}') if 'x' in z[2]}
 typ='unresolved'
 if exe and exe in paths:
  name=Path(exe).name
  typ='hw' if re.search(r'(?:^|[-_])hw[-_]loader(?:$|[-_])',name) else 'common' if re.search(r'(?:^|[-_])common[-_]loader(?:$|[-_])',name) else 'other'
 current=process.get(pid,[])
 ids=[oldpid for oldpid in old_kids if current and arch[oldpid]['Name']==current[2]]
 if typ in coh and len(ids)==1:coh[typ].append(ids[0])
 kids.append({'child':len(kids)+1,'type':typ,'archived_name_match':len(ids)==1})
gross=[0,0]
for typ,pids in coh.items():
 for k in hyd[typ]:
  for i in range(2):
   vals=[sum(dirty[p].get(k,[0,0])[:i+1]) for p in pids]
   gross[i]+=sum(vals)-max(vals,default=0)
model=j(out/'bounds.json')
report=dict(image_id='TV-B' if old!=new or any(v!='same' for v in matches.values()) else 'TV-A',
            build_id_same=old==new,artifacts=matches,distinct_files=len(set(reference.values())),
            sample=samples,children=kids,parents=len(parents), parent_candidates=len(parent_candidates),
            inferred_gross_kib=gross,archives_used={k:len(v) for k,v in coh.items()},
            session_s=int((raw/'session_seconds').read_text()),cleanup='CLEANUP_VERIFIED' in (raw/'cleanup').read_text())
report['stock_execution']={'completed_trials':0 if (raw/'execution-denied').exists() else None,
                           'normal_launch_denied':(raw/'execution-denied').exists()}
if (raw/'mounts').is_file():
 for l in (raw/'mounts').read_text().splitlines():
  f=l.split()
  if len(f)>3 and f[1]=='/tmp':
   report['stock_execution']['scratch_mount_noexec']='noexec' in f[3].split(',')
(out/'product-checks.json').write_text(json.dumps(report,indent=1)+'\n')
