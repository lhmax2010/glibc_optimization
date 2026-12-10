"""Select the recorded top 30 and extract their actual SONAMEs privately."""
import json
from pathlib import Path
import re
import struct
import sys
import tarfile

def soname(data):
    off=struct.unpack_from('<I',data,28)[0]
    size,num=struct.unpack_from('<HH',data,42)
    headers=[struct.unpack_from('<8I',data,off+i*size) for i in range(num)]
    tags={}
    for ph in headers:
        if ph[0]==2:
            for k,v in struct.iter_unpack('<II',data[ph[1]:ph[1]+ph[4]]):
                if not k:break
                tags[k]=v
    if 14 not in tags:return None
    addr=tags[5]+tags[14]
    for p in headers:
        if p[0]==1 and p[2]<=addr<p[2]+p[4]:
            i=p[1]+addr-p[2]
            end=data.index(b'\0',i,i+161)
            text=data[i:end].decode('ascii')
            assert re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*',text)
            return text
    raise ValueError('unmapped SONAME')
table,aliases,archive,out=map(Path,sys.argv[1:])
names=json.loads(aliases.read_text())
selected=re.findall(r'^\| \d+ \| (B\d+) \|',table.read_text(),re.M)
assert len(selected)==30
records={}
with tarfile.open(archive) as t:
    for name,alias in names.items():
        if alias in selected:
            records[alias]=soname(t.extractfile(name.lstrip('/')).read())
assert len(records)==30
(out/'selection.json').write_text(json.dumps(records,indent=2)+'\n')
(out/'glibc-shared-relro.conf').write_text(''.join(n+'\n' for n in sorted(set(records.values())-{None})))
