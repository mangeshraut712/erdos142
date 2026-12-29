from itertools import combinations
from random import Random
rng=Random(142)
def cover(E):
    if not E:return 0
    return 1+min(cover([e for e in E if v not in e]) for v in E[0])
def match(E):
    if not E:return 0
    u,v=E[0]
    return max(match(E[1:]),1+match([e for e in E if u not in e and v not in e]))
def row():
    R=set()
    for x in rng.sample(range(11),11):
        if rng.randrange(3) and not any(a+c==2*b for a,b,c in combinations(sorted(R|{x}),3)):R.add(x)
    return R
for trial in range(3000):
    A=row()
    B=row() if trial%2 else A
    h=rng.choice([1,3,5,7,9])
    P={p for p in combinations(range(11),2) if rng.randrange(8)==0}
    X={2*x:x for x in A}|{2*y+h:y for y in B}
    W=[t for t in combinations(sorted(X),3) if t[0]+t[2]==2*t[1] and not P.intersection(combinations(sorted({X[v] for v in t}),2))]
    phys=src=100
    for j in range(len(A)+1):
        for subset in combinations(A,j):
            D=set(subset)
            S=A-D
            F={y for y in B for x,z in combinations(sorted(S),2) if x+z==2*y+h and (2*x,2*y+h,2*z) in W}
            E=[(u,v) for u,v in combinations(sorted(B-F),2) if (2*u+h,u+v+h,2*v+h) in W and (u+v+h)//2 in S]
            phys=min(phys,j+len(F)+match(E))
            src=min(src,j+len(F-D)+match([e for e in E if D.isdisjoint(e)]))
    assert phys==cover(W) and src==cover([set(X[v] for v in t) for t in W])
print('3000 physical and source minima verified')
