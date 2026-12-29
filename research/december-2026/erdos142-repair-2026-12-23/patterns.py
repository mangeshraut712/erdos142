from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,product
from math import gcd
from random import Random
from functools import lru_cache
from linear import aps
from catalog import bits

def value(S,t,r):
    x=[j*r-t*a for j,a in enumerate(S)]
    return max(0,t-max(x)+min(x))
@lru_cache(None)
def law(k):
    # Every breakpoint, including those at which the positive part
    # switches sign, has reduced denominator at most k-1.
    cuts=sorted({Q(j,q) for q in range(1,k) for j in range(q+1)})
    pi={}
    for w in product((0,1),repeat=k-1):
        S=tuple(sum(w[:j]) for j in range(k))
        π=sum((value(S,1,x)+value(S,1,y))*(y-x)/2 for x,y in zip(cuts,cuts[1:]))
        pi[S]=π
        if 0<S[-1]<k-1:
            for i,j in combinations(range(k),2):
                assert any((j-i)*(S[l]-S[i])!=(l-i)*(S[j]-S[i]) for l in range(k))
    assert sum(pi.values())==1
    assert pi[(0,)*k]==pi[tuple(range(k))]==Q(1,2*(k-1))
    return pi
@lru_cache(None)
def units(t):
    return tuple(u for u in range(t) if gcd(t,u)==1)
@lru_cache(None)
def rates(k,t,h):
    pi=law(k)
    terms=Counter()
    for u in units(t):
        r=(u*h-h)%t
        for s in range(t):
            S=tuple((s+j*r)//t for j in range(k))
            terms[S]+=1
    assert set(terms)<=set(pi)
    for S,prob in pi.items():
        assert terms[S]==sum(value(S,t,(u*h-h)%t) for u in units(t))
        if not prob:assert not terms[S]
    return terms
def test(U,t,k):
    predicted=0
    for x,y in product(U,repeat=2):
        if x==y:continue
        h=y-x
        for S,mass in rates(k,t,h%t).items():
            g=h-t*S[1]
            X={x+j*g+t*S[j] for j in range(k)}
            if len(X)==k and X<=U:predicted+=mass
    direct=0
    for u,c in product(units(t),range(t)):
        Y={x+((u-1)*x+c)%t for x in U}
        direct+=len(aps(Y,k))
    assert predicted==2*direct
    return t*len(units(t)),direct
if __name__=='__main__':
    print('positive patterns by length',[(k,sum(p>0 for p in law(k).values())) for k in range(3,10)],flush=True)
    total=0
    for k,t in product(range(3,9),range(1,22)):
        for h in range(t):
            rates(k,t,h);total+=1
    print('full carry laws',total,flush=True)
    runs=edges=tests=0
    for k in range(3,7):
        for b in range(256):
            for t in (2,4,6,9,10):
                a,e=test(set(bits(b)),t,k)
                tests+=1;runs+=a;edges+=e
    rng=Random(107)
    for i in range(300):
        U={x for x in range(-16,28) if rng.randrange(5)<3}
        a,e=test(U,rng.randrange(1,22),rng.randrange(3,9))
        tests+=1;runs+=a;edges+=e
    print('target tests, maps, increasing progressions',tests,runs,edges)
