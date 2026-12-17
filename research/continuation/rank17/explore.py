from itertools import product,combinations
from functools import lru_cache
@lru_cache(None)
def shape(p):
 b,t,r=p
 return tuple(x*b+y*t-r for x in range(3) for y in range(2))
@lru_cache(None)
def ok(a,b,c):
 return set(range(-16,17))<={x-2*y+z for x,y,z in product(shape(a),shape(b),shape(c))}
O=[]
for b,t,r in product(range(1,10),range(1,15),range(10)):
 a=b,t,r
 F=sorted(set(shape(a)))
 if len(F)!=6 or sum(x+z==2*y for x,y,z in combinations(F,3))!=2:continue
 if ok(a,a,a):O.append(a)
def extend(L,B):
 if len(L)>=4: print(L);quit()
 for i,p in enumerate(B):
  if any(p[0]==q[0] for q in L):continue
  N=L+[p]
  if all(ok(*v) for v in product(N,repeat=3)):
   extend(N,B[i+1:])
extend([],O)
