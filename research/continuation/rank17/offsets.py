from itertools import product,combinations
from functools import lru_cache
@lru_cache(None)
def E(A,B,C):return {x-2*y+z for x,y,z in product(A,B,C)}
def free(v):return all(a+c!=2*b for a,b,c in combinations(v,3))
for k in [6,7]:
 P=next(v for n in range(12,25) for v in combinations(range(n),k+1) if v[0]==0 and free(v))
 R=E(P,P,P)
 L=[v for v in combinations(range(P[-1]+6),k) if v[0]==0 and v[-1]>=P[-1] and free(v) and R<=E(v,v,v)]
 print(k,P,len(L))
 G=[]
 for x in L:
  if all(R<=E(*v) for v in product(G+[x],repeat=3)):G.append(x)
  if len(G)>=5:break
 print(G)
