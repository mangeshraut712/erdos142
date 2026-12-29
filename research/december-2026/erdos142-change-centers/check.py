from collections import Counter
from itertools import product
from math import gcd
C=Counter()
for h in range(1,32,2):
 for k in range(4,16):
    counts=Counter()
    for t in range(1,2*h):
        for s in range(2*h):
            offsets=[(s+j*t)%(2*h) for j in range(k)]
            bits=tuple(int(x+t>=2*h) for x in offsets[:-1])
            changes=[j for j in range(1,k-1) if bits[j]!=bits[j-1]]
            if len(set(bits))==1:continue
            assert len(set(x//h for x in offsets))==2
            for j in changes:
                assert offsets[j]//h==bits[j]
            C['words']+=1
            if len(changes)==1:
                C['single']+=1
                assert changes[0] in (1,k-2)
                j=changes[0]
                assert min(offsets[j],2*h-1-offsets[j])<(2*h)/(k-2)
                counts[bits]+=1
    M=sum(max(0,min(t,2*h-(k-2)*t)) for t in range(1,2*h))
    for b in (0,1):
        for L in [(b,)*(k-2)+(1-b,),(1-b,)+(b,)*(k-2)]:
            assert counts[L]==M
    l=k-2
    a=2*h%l
    b=2*h%(l+1)
    assert 2*M*l*(l+1)==4*h*h+a*(l-a)*(l+1)-b*(l+1-b)*l
    assert 8*M*(k-1)*(k-2)<=16*h*h+(k-2)**2*(k-1)
print(C)

# DJ
from itertools import combinations
from fractions import Fraction as F
for r in range(4,11):
    groups={}
    for e in product(range(2),repeat=r):
        if not 0<sum(e)<r:continue
        d=tuple(x-2*y+z for x,y,z in zip(e,e[1:],e[2:]))
        a=next(v for v in d if v)
        key=tuple(F(x,abs(a)) for x in d)
        groups.setdefault(key,[]).append(e)
    for L in groups.values():
        assert len(L)==1 or (r==4 and len(L)==2 and all(sum(e)==2 for e in L))
        if any(all(x!=y for x,y in zip(e,e[1:])) for e in L):
            assert all(2<=sum(e)<=r-2 for e in L)
def words(A,k):
    return {tuple(x+i*(y-x) for i in range(k)) for x,y in combinations(sorted(A),2)
            if all(x+i*(y-x) in A for i in range(2,k))}
tests=0
for k in range(4,7):
 for n in range(k+1,14):
    for g in range(n,0,-1):
        M=[set(t) for t in combinations(range(n),g) if not words(t,k)]
        if M:break
    for A in M:
        for q in (5,7,11):
            if q<k           or len({x%q for x in A})<g or n<=q:continue
            for r in range(4,k+1):
                seen=set()
                L=0
                for h in range(q,n,q):
                    Y={x+e*h:x for x in A for e in (0,1)}
                    L+=sum((x+h<n)+(x>=h) for x in A)
                    for w in words(Y,k):
                        for j in range(k-r+1):
                            t=w[j:j+r]
                            if len({v in A for v in t})==2:
                                s=tuple(Y[v] for v in t)
                                seen.add(min(s,s[::-1]))
                assert len(seen)>=L
                tests+=1
print("DJ",tests)
