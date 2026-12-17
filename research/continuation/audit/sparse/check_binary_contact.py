"""Exact checks for two translates and score derivatives, using integers only."""
from collections import Counter
from itertools import product, combinations
from fractions import Fraction as F
from random import Random
import json

counts=Counter()


def aps(B,k):
    for x,y in combinations(sorted(B),2):
        w=tuple(x+i*(y-x) for i in range(k))
        if all(a in B for a in w[2:]):yield w


def overlap(B,a,b=1):
    if a%b:return 0
    return sum(x+a//b in B for x in B)


def check(T,d,k):
    h=k-1
    R=overlap(T,d)
    mm=Counter()
    rep=Counter()
    const=Counter()
    for xi in product((0,1),repeat=k):
        if len(set(xi))==1:continue
        for x,y in product(T,repeat=2):
            s=y-x+(xi[1]-xi[0])*d
            a=tuple(x+i*s+(xi[0]-xi[i])*d for i in range(k))
            if any(u not in T for u in a):continue
            if not s:
                const[xi]+=1
                assert len(set(a))<k
            elif len(set(a))==k:
                mm[xi]+=1
            else:
                rep[xi]+=1
                i,j=next((i,j) for i in range(k) for j in range(i+1,k) if a[i]==a[j])
                ell=next(u for u in range(k) if a[u]!=a[i])
                num=(ell-i)*(xi[j]-xi[i])+(j-i)*(xi[i]-xi[ell])
                assert 1<=abs(num)<=2*h
                assert (a[ell]-a[i])*(j-i)==d*num
                counts['repeated witnesses']+=1
        assert const[xi]==R
        counts['binary patterns']+=1
    if k==3:
        raw=Counter(abs(x-2*y+z) for x,y,z in product(T,repeat=3) if len({x,y,z})==3)
        assert sum(mm.values())==2*raw[d]+raw[2*d]
        assert sum(rep.values())==4*(R+overlap(T,d,2)+overlap(T,2*d))
        counts['sharp three-term coefficients']+=1
    if not list(aps(T,k)):
        assert h*R<=(h-1)*len(T)
        counts['free run tests']+=1
    # Compare the exact expected ordered image count to the representation
    # upper bound simultaneously at several rational probabilities.
    e=sum(1 for _ in aps(T,k))
    for a,b in [(1,3),(2,5),(1,1)]:
        total=0
        for sign in (-1,1):
            U=T|{x+sign*d for x in T}
            for edge in aps(U,k):
                w=sum(x not in T for x in edge)
                total+=2*a**w*b**(k-w)
        bound=4*(b**k+a**k)*e
        for xi in set(mm)|set(rep):
            i=sum(xi)
            bound+=(mm[xi]+rep[xi])*(a**i*b**(k-i)+a**(k-i)*b**i)
        assert total<=bound
        if R==0: assert total==bound
        counts['expected double-shift counts']+=1


def overlap_list(B,L,s,d):
    M=len(B)
    adj=Counter((x%s,x//s//L) for x in B)
    sumsq=sum(v**2 for v in adj.values())
    rr=[overlap(B,s*j) for j in range(1,L+1)]
    assert 2*sum(rr)<=3*sumsq
    lhs=sum(overlap(B,d+i*s) for i in range(L))
    rhs=M*(M*L+2*sum((L-j)*v for j,v in enumerate(rr,1)))
    assert lhs**2<=rhs
    counts['Cauchy lists']+=1


def run():
    for n in range(1,9):
        for mask in range(1<<n):
            T={x for x in range(n) if mask>>x&1}
            for d in range(1,4):
                for k in [3,4]:
                    check(T,d,k)
    seed=Random(142)
    for _ in range(120):
        T={x for x in range(18) if seed.randrange(4)}
        check(T,seed.randint(1,7),seed.randint(4,7))
        for L,s in product(range(1,13),range(1,7)):
            overlap_list(T,L,s,seed.randint(1,8))
    print(json.dumps(dict(counts),sort_keys=True,indent=2))


if __name__=='__main__':run()
