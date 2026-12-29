"""Exact check for the shift law with disjoint base rows and changing signs."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict, Counter
A=range(1,241)
bases=range(7,32,6)
indices=(1,3)
b=9
J=len(bases)
blocks=defaultdict(list)
for e in product((-1,1),repeat=2):
    for x,y in product(A,repeat=2):
        blocks[e,x%6,e[1]*3*x-e[0]*y,x//50].append((x,y))
def packing(q,t):
    rows=[]
    used=set()
    for y in A:
        e=(-1)**(len(rows)+q//6)
        for x in range(1,241):
            z=e*t*q+2*y-x
            if z in A and len({x,y,z})==3 and not used.intersection((x,y,z)):
                rows.append((x,y,z,e))
                used.update((x,y,z))
                break
        if len(rows)==b:return rows
    raise ValueError
atoms=Counter()
sites=Counter()
U=3
for q in bases:
    for p in product(*(packing(q,t) for t in indices)):
        e=tuple(row[3] for row in p)
        x,y=(row[0] for row in p)
        block=blocks[e,x%6,e[1]*3*x-e[0]*y,x//50]
        if len(block)<U:continue
        for v in block:
            new=q+(v[0]-x)*e[0]
            weight=F(1,J*b*b*len(block))
            atoms[new,v]+=weight
            for i,(_,center,z,sign) in enumerate(p):
                assert v[i]+z-2*center==sign*indices[i]*new
                for u in set((v[i],center,z)):
                    sites[new,i,u]+=weight
assert max(atoms.values())<=F(4,J*b*b)
assert max(sites.values())<=F(4,b*U)
print(len(atoms),len(sites),max(atoms.values()),max(sites.values()))
