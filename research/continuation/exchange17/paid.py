from itertools import combinations
from fractions import Fraction
from collections import Counter
assert __debug__
counts=Counter()
def check(n):
    I=set(range(n))
    T=[{a,a+d,a+2*d} for d in range(1,n) for a in range(n-2*d)]
    masks=[sum(1<<x for x in t) for t in T]
    R=0
    families=[]
    for mask in range(1<<n):
        ids=[i for i,m in enumerate(masks) if mask&m==m]
        if not ids:
            R=max(R,mask.bit_count())
        elif 3*len(ids)==mask.bit_count():
            U=set().union(*(T[i] for i in ids))
            if len(U)==3*len(ids):
                families.append((U,{x for i in ids for x in (min(T[i]),max(T[i]))}))
    for U,E in families:
        links={y:[t-{y} for t in T if y in t and t-{y}<=E] for y in I-U}
        Y={y for y in links if len(links[y])==1}
        P=[]
        for x,y in combinations(sorted(Y),2):
            charge=links[x][0]&links[y][0]
            if charge and not any({x,y}<=t and t<=(E|{x,y}) for t in T):
                P.append(({x,y},min(charge)))
        if not P:continue
        for order in (P,P[::-1]):
            A=[]
            W=set()
            for pair,v in order:
                if not pair&W:
                    A.append((pair,v))
                    W.update(pair)
            g=len(A)
            edges=set()
            for t in T:
                if not t<=E|W or len(t&W)<2:continue
                ids=[i for i,(pair,v) in enumerate(A) if pair&t]
                assert len(ids)>=2
                edges.add(tuple(ids[:2]))
            counts[g,len(edges)]+=1
            assert len(E)+Fraction(g*g,g+2*len(edges))<=R
            for mask in range(1<<g):
                if any((mask>>a)&(mask>>b)&1 for a,b in edges):continue
                B=E.copy()
                for i,(pair,v) in enumerate(A):
                    if mask>>i&1:
                        B.discard(v)
                        B.update(pair)
                assert len(B)>=len(E)+mask.bit_count() and not any(t<=B for t in T)
for n in range(3,19):check(n)
print(sum(counts.values()),sorted(counts.items()))
