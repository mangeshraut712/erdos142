from pathlib import Path
import concurrent.futures as cf
import time,subprocess,sys,hashlib
assert __debug__
def put(name,s):
 p=Path(name+'.lean')
 if not p.exists() or p.read_text()!=s:
    p.write_text(s)
 return name
def build(name):
 path=Path('runs')/(name+'.txt')
 dig=hashlib.sha256(b''.join(Path(n+'.lean').read_bytes() for n in ('Range','Knots','Arrays','Profile','SignedCells','Moments','Numeric','Ordinary',name))).hexdigest()
 if '--fresh' not in sys.argv and path.exists() and Path(name+'.olean').exists() and path.read_text().endswith('ok '+dig+'\n'):return
 t=time.monotonic()
 with path.open('w') as f:
    out=subprocess.run(['sh','lean.sh','-j1','-DwarningAsError=true','-o',name+'.olean',name+'.lean'],stdout=f,stderr=subprocess.STDOUT)
 if out.returncode or 'sorryAx' in path.read_text():
    print(name,'failed',flush=True)
    raise RuntimeError(path.read_text()[:400])
 with path.open('a') as f:f.write('ok '+dig+'\n')
 print(name,round(time.monotonic()-t,2),'s',flush=True)
Path('runs').mkdir(exist_ok=True)
res=[]
for a in range(0,202,6):
 b=min(a+6,202)
 s=['import Range','namespace Signed.Profiles','set_option maxHeartbeats 100000000','set_option maxRecDepth 20000']
 for i in range(a,b):
    s.append(f'theorem row{i} : pass {i} = true := by decide +kernel')
 t=f'endRows {b}'
 for i in reversed(range(a,b)):
    t=f'pop {i} {b} row{i} ({t})'
 s.extend([f'theorem section{a} : Rows {a} {b} := {t}',f'#print axioms section{a}','end Signed.Profiles'])
 res.append((put('Rows%03d'%a,'\n'.join(s)+'\n'),a,b))
t='endRows 202'
for name,a,b in reversed(res):
 t=f'chain {a} {b} 202 section{a} ({t})'
s='\n'.join('import '+n for n,_,_ in res)+'''
namespace Signed.Profiles
theorem allRows : Rows 0 202 := '''+t+'''
theorem knots (i k : Nat) (hi : i < 202) (hk : k < 3002) : covers i k :=
  entryBound (allRows i (Nat.zero_le _) hi) hk
#print axioms knots
end Signed.Profiles
'''
put('AllRows',s)
if '--generate' in sys.argv:sys.exit(0)
with cf.ThreadPoolExecutor(1) as pool:
 list(pool.map(build,[n for n,_,_ in reversed(res)]))
subprocess.run(['sh','build','AllRows'],check=True)
