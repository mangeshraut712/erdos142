from itertools import combinations,product
from functools import lru_cache
def words(A,N,h):
 return {(h,tuple(sorted({x,y,z}))) for x,z in combinations(A,2) for y in A if abs(x+z-2*y)==h and ((x+z-2*y==h and 2*y+h<N) or (x+z-2*y==-h and 2*z+h<N))}
def cost(W,pairs=True):
 R=[{('s',h,x) for x in r}|({('p',x,y) for x,y in combinations(r,2)} if pairs else set()) for h,r in W]
 cov={x:sum(1<<i for i,c in enumerate(R) if x in c) for x in set().union(*R)}
 @lru_cache(None)
 def f(m):
  if not m:return 0,()
  i=m.bit_length()-1
  return min((a+1,(p,)+b) for p in R[i] for a,b in [f(m&~cov[p])])
 return f((1<<len(R))-1)
def test(A,N):
 E=[t for t in combinations(A,3) if sum(t)==3*t[1]]
 for H in combinations(range(1,N//2,2),2):
  F=set().union(*(words(A,N,h) for h in H))
  for off in product(*E):
   W={w for w in F if set(off).isdisjoint(w[1])}
   u,p=cost(W)
   s=u//2+1
   if cost(W,False)[0]<2*s or cost(F)[0]<2*s or any(cost({w for w in W if w[0]==h})[0]<s for h in H):continue
   if any(cost({w for w in F if x not in w[1]})[0]<2*s for x in off):continue
   print(A,N,E,H,off,u,p,s,sorted(F));return True
if __name__=='__main__':
 for A,N in [([0,1,3,4,6,7],16),([0,2,3,6,7,13,15,16,18,22,39,43,45,46,48,54,58,59,61,66,67,69],140)]:
  if test(A,N):break
