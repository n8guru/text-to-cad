import json,hashlib,subprocess,sys,re
from pathlib import Path
prov=json.load(open('step27/out/PROVENANCE.json'))['outputs']
res={'identical':0,'reorder_only':[],'header_only':[],'other':[],'missing':[]}
def orig(rel):
    b=subprocess.run(['git','show','HEAD:models/r1t_topper/'+rel],capture_output=True).stdout
    if b.startswith(b'version https://git-lfs'):
        b=subprocess.run(['git','lfs','smudge'],input=b,capture_output=True).stdout
    return b
for rel,h in prov.items():
    p=Path(rel)
    if not p.exists(): res['missing'].append(rel); continue
    new=p.read_bytes()
    if hashlib.sha256(new).hexdigest()==h: res['identical']+=1; continue
    old=orig(rel)
    if not old: res['other'].append(rel+' (untracked, hash differs)'); continue
    if sorted(old.splitlines())==sorted(new.splitlines()): res['reorder_only'].append(rel); continue
    strip=lambda b:[l for l in b.splitlines() if not l.startswith(b'FILE_NAME') and not re.match(rb"^\s*/\* time_stamp",l)]
    if strip(old)==strip(new): res['header_only'].append(rel); continue
    d=[l for l in set(old.splitlines())^set(new.splitlines())][:4]
    res['other'].append((rel,len(old),len(new),[x[:120].decode('latin1') for x in d]))
print(json.dumps(res,indent=1))
