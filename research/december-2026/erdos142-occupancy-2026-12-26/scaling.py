from fractions import Fraction as F
from math import isqrt
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys
exec(Path('price_check.py').read_text().split('for k in range(3,8):')[0])
for k in range(3,8):
    row.cache_clear()
    G=[[]];M=[[]]
    sources=[Path('base'+str(k))]
    if '--extended' in sys.argv and k in (3,4):sources.append(Path('additional'+str(k)))
    for path in sources:
        for line in path.read_text().splitlines():
            kk,n,j,e,X=map(int,line.split())
            if n==len(G):G.append([]);M.append([])
            G[n].append(e);M[n].append(X)
    for n in range(k,len(G)):
        full=hull(G[n])
        for q in range(2,n+1):
            rh=row(n,q)
            V=joins(rh)
            for u in V:
                d=value(full,q*u)-value(rh,u)
                C['breaks']+=1
                if d>0:
                    if C['strict']<7:print('strict',k,n,q,u,d)
                    C['strict']+=1
                C['equal']+=d==0
            # minimum internal row cost / global cost
            for j,e in full[1:]:
                eh=reduced_cost(rh,j,F(10**6))
                C['sizes']+=1
                if q*eh>e:
                    C['higher']+=1
                    if C['higher']<7:print('higher',k,n,q,j,eh,e)
                record('max_ratio_'+str(k),q*eh/e,n,q,j,e,eh)
                ep=sum(steps(n,k,M[n][j])[q::q])
                if q*ep>e:C['raw_large']+=1
                record('raw_ratio_'+str(k),F(q*ep,e),n,q,j,e,ep)
print(C)
for tag,(x,case) in sorted(best.items()):print(tag,float(x),x,case)
assert C["strict"]==C["higher"]==0
