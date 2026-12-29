import hashlib,pathlib,collections
from pathlib import Path
for d in sorted(Path('..').glob('erdos142-*')):
 if d.resolve()==Path.cwd():continue
 files=sorted(f for f in d.rglob('*') if f.is_file())
 check=d/'SHA256SUMS'
 expected={}
 if check.is_file():
  for row in check.read_text().splitlines():
   h,n=row.split(maxsplit=1)
   expected[d/n.lstrip('*')]=h
 errors=[]
 with open('inventory.tsv','a') as out:
  for f in files:
   with f.open('rb') as stream:h=hashlib.file_digest(stream,'sha256').hexdigest()
   val=expected.pop(f,None)
   if val and val!=h:errors.append(str(f))
   print(h,f.stat().st_size,str(f),sep='\t',file=out)
 print(d.name,len(files),len(check.read_text().splitlines()) if check.is_file() else '-',len(errors),len(expected),errors[:2],list(expected)[:2],flush=True)
