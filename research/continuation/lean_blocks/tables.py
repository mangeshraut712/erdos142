from profile import packed,rows
from pathlib import Path
import json
w=json.loads(Path('../audit/geometry/rim_witness.json').read_text())['witness']
s=['namespace Signed.Scalar']
for name,tag,file,n,width in [('G','nested','G',886,500),('L','density','D',443,2000)]:
 a=list(map(int,Path('../fresh_volume/'+file+'.txt').read_text().split()))
 assert len(a)==n and a==w[tag]
 mass=[0];mom=[0]
 for i,y in enumerate(a):
    mass.append(mass[-1]+2*width*y)
    mom.append(mom[-1]+width**2*(2*i+1)*y)
 for f,l,bits in [('val',a,20),('mass',mass,44),('mom',mom,64)]:
    s+=[f'def {name}{f}Data : Nat := {packed(l,bits)}',f'def {name}{f} (i : Nat) : Nat := ({name}{f}Data >>> ({bits}*i)) % {1<<bits}']
Path('Moments.lean').write_text('\n'.join(s+['end Signed.Scalar'])+'\n')
s=['namespace Signed.Profiles']
for idx,a in enumerate(rows[:201]):
 pr=[0]
 for i in range(3001):pr.append(pr[-1]+(0 if i==1000 else a[i]+a[i+1]))
 s+=[f'def data{idx} : Nat := {packed(a,32)}',f'def pref{idx} : Nat := {packed(pr,48)}']
def branch(pre,l,r):
 if r==l+1:return f'{pre}{l}'
 k=(l+r)//2
 return f'(if i < {k} then {branch(pre,l,k)} else {branch(pre,k,r)})'
for name,width in [('data',32),('pref',48)]:
 s.append(f'def {name} (i k : Nat) : Nat := ({branch(name,0,201)} >>> ({width}*k)) % {1<<width}')
Path('Arrays.lean').write_text('\n'.join(s+['end Signed.Profiles'])+'\n')
