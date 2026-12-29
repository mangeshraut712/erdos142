"""Enumerate priority orders on a path. Rows use disjoint closed neighborhoods."""
from itertools import permutations,combinations
from fractions import Fraction as F
from collections import Counter
V=range(9)
N=[{y for y in V if abs(x-y)<=1} for x in V]
rows=[r for r in combinations(V,3) if all(N[x].isdisjoint(N[y]) for x,y in combinations(r,2))]
mass=Counter()
survive=Counter()
total=0
for order in permutations(V):
    total+=1
    S={x for x in V if all(order[x]<=order[y] for y in N[x])}
    survive.update(S)
    for r in rows:
        if S.issuperset(r):
            a,b,c=r
            mass[r]+=len(N[a])*len(N[b])*len(N[c])
for r in rows:
    assert mass[r]==total
    for x in r:
        assert F(mass[r],survive[x])==len(N[x])
print(total,'orders',len(rows),'rows',3*len(rows),'conditional expectations passed')
