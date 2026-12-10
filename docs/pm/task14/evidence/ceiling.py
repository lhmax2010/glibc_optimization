"""Reproduce the three dedicated-board ceilings using verified ELF identities."""
from collections import Counter, defaultdict
import base64
import json
import os
from pathlib import Path
import struct
from statistics import median
import sys
import tarfile

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT/'docs/pm/task13/evidence'))
import baseline
from baseline import scan

PAGE = 4096


def self_pages(data):
    if data[:6] != b'\x7fELF\x01\x01' or struct.unpack_from('<H', data, 18)[0]!=40:
        raise ValueError('expected ARM32 little-endian ELF')
    off = struct.unpack_from('<I',data,28)[0]
    size,n = struct.unpack_from('<HH',data,42)
    assert size == 32
    ph = [struct.unpack_from('<8I',data,off+i*size) for i in range(n)]
    relro = [(p[2]//PAGE,(p[2]+p[5])//PAGE) for p in ph if p[0]==0x6474e552]
    if not relro:
        return 0
    (lo,hi), = relro
    tags = {}
    for p in ph:
        if p[0]==2:
            for tag,val in struct.iter_unpack('<II',data[p[1]:p[1]+p[4]]):
                if tag==0: break
                tags[tag]=val
    if any(x in tags for x in (0x6000000f,0x60000011,0x6fffe000)):
        raise ValueError('unhandled packed relocation format')
    def chunk(va,length):
        for p in ph:
            if p[0]==1 and p[2]<=va and va+length<=p[2]+p[4]:
                start=p[1]+va-p[2]
                result=data[start:start+length]
                if len(result)==length: return result
        raise ValueError('relocation table outside file')
    relative,other=set(),set()
    def add(addr,typ,sym):
        if typ==0: return
        # RELATIVE writes a word. Conservatively exclude its pages if unaligned.
        page=addr//PAGE
        if typ==23 and sym==0 and addr%4==0:
            relative.add(page)
        else:
            width=8 if typ==13 else 4  # ARM TLS descriptor holds two words.
            if typ==20:  # R_ARM_COPY uses the dynamic symbol size.
                if not sym or tags.get(11)!=16:
                    raise ValueError('invalid COPY relocation symbol')
                width=max(1,struct.unpack_from('<I',chunk(tags[6]+16*sym,16),8)[0])
            other.update(range(max(lo,page),min(hi,(addr+width-1)//PAGE+1)))
    def table(va,length,rela):
        width = 12 if rela else 8
        if length%width: raise ValueError('partial relocation')
        raw=chunk(va,length)
        for i in range(0,length,width):
            addr,info=struct.unpack_from('<II',raw,i)
            add(addr,info&255,info>>8)
    for va,size,ent,rela in ((17,18,19,False),(7,8,9,True)):
        if tags.get(size):
            assert tags[ent]==(12 if rela else 8)
            table(tags[va],tags[size],rela)
    if tags.get(2):
        assert tags[20] in (7,17)
        table(tags[23],tags[2],tags[20]==7)
    if tags.get(35):
        assert tags[37]==4
        base=None
        for word, in struct.iter_unpack('<I',chunk(tags[36],tags[35])):
            if not word&1:
                add(word,23,0)
                base=word+4
            else:
                assert base is not None
                for bit in range(1,32):
                    if word & (1<<bit): add(base+4*(bit-1),23,0)
                base+=124
    return sum(lo<=page<hi for page in relative-other)


def run(raw, collection, output):
    objects=baseline.read_headers(raw/'headers')
    aliases=json.loads((raw/'aliases.json').read_text())
    prefixes={}
    with (raw/'headers').open() as f:
        for line in f:
            if line.startswith('%ELF '):
                name=line.rstrip().split(' ',3)[3]
                prefixes[name]=base64.b64decode(''.join(baseline.iter_until(f,'%END_ELF')))
    identities={}
    for line in (collection/'identities').read_text().splitlines():
        dev,ino,length,path=line.split(' ',3)
        dev=int(dev,16)
        identities[path]=(os.major(dev),os.minor(dev),int(ino),int(length))
    pages={}
    with tarfile.open(collection/'objects.tar','r|') as tar:
        for entry in tar:
            name='/'+entry.name.lstrip('/')
            if name not in aliases: continue
            # tar may represent hard links by reference to an earlier member.
            dev,minor,ino,length=identities[name]
            if (dev,minor,ino,name) not in objects:
                continue
            if entry.islnk():
                target='/'+entry.linkname.lstrip('/')
                if target in pages and prefixes[target]==prefixes[name] and identities[target]==identities[name]:
                    pages[name]=pages[target]
            else:
                data=tar.extractfile(entry).read()
                if len(data)==length and data.startswith(prefixes[name]):
                    pages[name]=self_pages(data)
    per_snapshot=[]
    baseline_data=json.loads((ROOT/'docs/pm/task13/evidence/baseline.json').read_text())
    for seq in range(1,4):
        budgets=defaultdict(list)
        for file in sorted((raw/f'maps-{seq}').glob('*.smaps')):
            paths={}
            for v in scan.read_smaps(file):
                if v.path not in aliases: continue
                ma,mi=[int(x,16) for x in v.device.split(':')]
                key=ma,mi,v.inode,v.path
                if key in objects: paths[v.path]=key
            stats,_=scan.account(objects,paths,[file])
            for key,s in stats.items():
                budgets[key[3]].append(s['RELRO']['Private_Dirty'])
        rows={}
        for name,arr in budgets.items():
            n=pages.get(name)
            cap=None if n is None else min(4*n*(len(arr)-1),sum(min(x,4*n) for x in arr))
            rows[aliases[name]]=dict(self_pages=n,processes=len(arr),private_dirty_kib=sum(arr),
                                      capped_ceiling_kib=cap,dirty_kib_histogram=dict(sorted(Counter(arr).items())))
        expected=baseline_data[seq-1]['libraries']
        assert rows.keys()==expected.keys()
        assert all(r['processes']==expected[k]['processes'] and r['private_dirty_kib']==expected[k]['RELRO_Private_Dirty'] for k,r in rows.items())
        missing=[v for v in rows.values() if v['self_pages'] is None]
        known=sum(x['capped_ceiling_kib'] for x in rows.values() if x['self_pages'] is not None)
        per_snapshot.append(dict(sequence=seq,total_kib=None if missing else known,
                                 verified_ceiling_kib=known,unclassified_libraries=len(missing),
                                 unclassified_private_dirty_kib=sum(x['private_dirty_kib'] for x in missing),
                                 libraries=rows))
    output.write_text(json.dumps(per_snapshot,indent=1)+'\n')

    aliases=sorted(set().union(*(snapshot['libraries'] for snapshot in per_snapshot)))
    table=[]
    for alias in aliases:
        entries=[snapshot['libraries'].get(alias) for snapshot in per_snapshot]
        present=[r for r in entries if r]
        n=present[0]['self_pages']
        if n is None: continue
        caps=[r['capped_ceiling_kib'] if r else 0 for r in entries]
        counts=[r['processes'] if r else 0 for r in entries]
        table.append((median(caps),alias,n,counts,caps))
    lines=['| Rank | Dedicated alias | Self-relative pages | Mappers (captures 1 / 2 / 3) | Capped ceiling (KiB, captures 1 / 2 / 3) |',
           '| ---: | --- | ---: | --- | --- |']
    triple=lambda xs:' / '.join(str(x) for x in xs)
    for rank,(_,alias,n,counts,caps) in enumerate(sorted(table,key=lambda row:(-row[0],row[1]))[:30],1):
        lines.append(f'| {rank} | {alias} | {n} | {triple(counts)} | {triple(caps)} |')
    lines+=['','| Capture | Verified subtotal (KiB) | Unclassified libraries | RELRO Private_Dirty of unclassified libraries (KiB) |',
            '| ---: | ---: | ---: | ---: |']
    for r in per_snapshot:
        lines.append('| {} | {} | {} | {} |'.format(r['sequence'],r['verified_ceiling_kib'],
                     r['unclassified_libraries'],r['unclassified_private_dirty_kib']))
    output.with_suffix('.md').write_text('\n'.join(lines)+'\n')


if __name__=='__main__':
    run(*(Path(x) for x in sys.argv[1:]))
