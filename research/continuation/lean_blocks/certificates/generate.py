from pathlib import Path
import re
from itertools import accumulate
p=[262,324,390,461,534,608,682,753,822,890,951,1005,1053,1094,1129,1159,1184,1205,1223,1239,1243,1243]
def term(k):
 j,t=divmod(k,100)
 return 10*((100-t)*p[j]+t*p[j+1])
def ps(v): return list(accumulate(v,initial=0))
def packed(v):
 assert 0<=min(v)<=max(v)<1<<32
 return '0x'+''.join(f'{i:08x}' for i in reversed(v))
def prefix(v):return ps(v+[1420000]*2000)
def line(j):return [(1999-j)*(1999-k)//50 for k in range(2000)]
def interval(i,j):
 return max(0,(15*j+24-i)//10-980),min(3772,(10200+15*j-i-1)//10)
def cap(j): return max(888+3*j//2,(2846000+4300*j)//3000)
def cost(x):return max(0,x//2252-1)
def tree(v,l,r):
 if r==l+1:return v[l]
 mid=(l+r)//2
 return f'(if k < {mid} then {tree(v,l,mid)} else {tree(v,mid,r)})'
def emit(name,txt):
 dest=Path(name+'.lean')
 if not dest.exists() or dest.read_text()!=txt: dest.write_text(txt)
head='namespace Signed.Fast\nset_option maxRecDepth 22000\nset_option maxHeartbeats 50000000\n'
tail='end Signed.Fast\n'
def data(name,arr,offset):
 keys={i+offset:f'{name}{i+offset}' for i in range(len(arr))}
 s=''.join(f'def {keys[i+offset]} : Nat := {packed(row)}\n' for i,row in enumerate(arr))
 return s+f'def {name} (k : Nat) : Nat := '+tree(keys,offset,offset+len(arr))+'\n'
fixed=[term(k) for k in range(2000)]
lin=ps([1999-k for k in range(2000)])
res=[ps([x+y for x,y in zip(fixed,line(1999-i))]) for i in range(50)]
emit('Residues','import Fast\n'+head+data('coeff',res,0)+'def slope : Nat := '+packed(lin)+'\n'+tail)
def getB(j,k):
 d,r=divmod(1999-j,50)
 t=min(2000,k)
 return res[r][t]+d*lin[t]+1420000*(k-t)
def inn(i,j):
 if i<200 and j>=1320:return 0
 l,u=interval(i,j)
 return cost(getB(j,min(u,cap(j)))-getB(j,l))
def bill(v,i,j):
 l,u=interval(i,j)
 return cost(v[u]-v[l])
m=[[0]*178]
ee={}
for g in range(28,400):
 v=prefix([inn(5*g,j) for j in range(2000)])
 ee[g]=packed(v[:2001])
 for j in range(5*g,5*g+5):
  m.append([b+bill(v,5*q,j) for q,b in enumerate(m[-1])])
emit('Sums','import Fast\n'+head+data('acc',m,140)+tail)
x=int(re.search(r'def GvalData : Nat := (0x\w+)',Path('../Moments.lean').read_text()).group(1),16)
G=[]
for i in range(886):
 l=max(140,(43*(i+1)+29-26960)//30)
 u=min(2000,991+3*i//2)
 b=cost(m[u-140][i//5]-m[l-140][i//5])
 assert b==((x>>(20*i))%1048576),(i,b)
 G.append(b)
print(len(G),sum(G))
for a in range(28,400,12):
 s='import Residues\nimport Sums\n'+head
 for i in range(a,min(a+12,400)):
  s+=f'def e{i} : Nat := {ee[i]}\ntheorem b{i} : block coeff slope acc {i} e{i} = true := by decide +kernel\n'
 emit(f'Group{a:03d}',s+f'#print axioms b{a}\n'+tail)
