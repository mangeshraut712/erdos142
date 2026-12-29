from itertools import combinations
from functools import lru_cache

def solve(A,H,s):
 E=[]
 for h in H:
  for x,z in combinations(A,2):
   for y in A:
    if abs(x+z-2*y)==h:
     E.append((h,x,z,y))
 masks={}
 for i,(h,x,z,y) in enumerate(E):
  for r in [('s',h,v) for v in (x,y,z)]+[('p',u,v) for u,v in combinations(sorted({x,y,z}),2)]+[('c',h)]:
   masks[r]=masks.get(r,0)|(1<<i)
 cost=lambda r:s if r[0]=='c' else 1
 @lru_cache(None)
 def exact(M):
  if not M:return 0
  return min(cost(r)+exact(M&~m) for r,m in masks.items() if m&M&-M)
 def match(ids):
  if not ids:return []
  i,*rest=ids
  a=match(rest)
  if len(a)>=s:return a
  b=[i]+match([j for j in rest if set(E[i][1:3]).isdisjoint(E[j][1:3])])
  return max(a,b,key=len)[:s]
 def base(M):
  return sum(1<<i for h in H for i in match([j for j,e in enumerate(E) if e[0]==h and (M>>j)&1]))
 @lru_cache(None)
 def branch(M):
  W=base(M)
  ans=W.bit_count()
  for r,m in masks.items():
   if r[0]!='c' and (m&W).bit_count()>1:
    ans=min(ans,1+branch(M&~m))
  return ans
 M=(1<<len(E))-1
 b=base(M).bit_count()
 opt=branch(M)
 assert opt==exact(M)
 if opt<b and all(1+base(M&~m).bit_count()>=b for r,m in masks.items() if r[0]!='c'):
  return (A,H,s,b,opt)
count=0
example=None
for n in range(5,11):
 for size in range(n,0,-1):
  rows=[A for A in combinations(range(n),size) if all(x+z!=2*y for x,y,z in combinations(A,3))]
  if rows:break
 for A in rows:
  for H in [(i,j) for i,j in combinations(range(1,15,2),2)]:
   for s in (1,2,3):
    e=solve(A,H,s)
    count+=1
    if e and example is None:example=(n,e)
print(count,'exact comparisons, first collective saving',example)
