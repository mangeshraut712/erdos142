"""Arithmetic non-overlap check for FJ."""
from functools import lru_cache
@lru_cache(None)
def cover(rows):
    if not rows:return frozenset()
    return min((cover(tuple(e for e in rows if u not in e))|{u} for u in rows[0]),key=len)
from itertools import combinations, product
from collections import Counter
counts=Counter()
def check(A,h):
    P=set()
    O=[]
    H=[]
    for x,z in combinations(A,2):
        for y in A:
            d=x+z-2*y
            i=int(d<0)
            if abs(d)==h:
                P.add((y,1-i))
                O.append(((x,i),(z,i)))
            if abs(d)==2*h:
                H.append(((x,i),(y,1-i),(z,i)))
    if len(set(sum(O,())))!=2*len(O):return
    H=[e for e in H if not P.intersection(e)]
    if not H or not O:return
    edges={frozenset([a[0],b[0]]) for a,b in O}
    counts["sources"]+=1
    for x,y,z in H:
        hit=sum(frozenset([v[0],y[0]]) in edges for v in (x,z))
        assert hit<=1
        counts["rows"]+=1
        counts["forced"]+=hit
for h in (7,9,11):
    for tail in combinations(range(1,2*h+3),6):
        A=(0,)+tail
        if len({v%h for v in A})==7 and all((x+z)%2 or (x+z)//2 not in A for x,z in combinations(A,2)):
            check(A,h)
print(dict(counts))
