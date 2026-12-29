"""Exact arithmetic-progression deletion law. All row maps are affine
permutations. Slots below a move, all other sites are retained."""
from math import gcd
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from collections import Counter
from random import Random
from catalog import bits
from objective import terms
@lru_cache(None)
def pattern(S):
    # For each new position j collect the shortest distance m admitting
    # each reduced denominator d. This also works for nonconsecutive S.
    R=[]
    for h,j in enumerate(S):
        mins={}
        for i in S[:h]:
            for d in range(1,j-i+1):
                if (j-i)%d==0:mins[d]=min(mins.get(d,j-i),j-i)
        R.extend(sorted(mins.items()))
    return tuple(R)
def totient(d):
    return sum(gcd(i,d)==1 for i in range(1,d+1))
@lru_cache(None)
def coef(S):
    return sum((F(totient(d),m) for d,m in pattern(S)),F(0))
@lru_cache(None)
def exact(S,p,a):
    assert 0<a<=p and (not S or (S[-1]-S[0])*(a-1)<p)
    val=len(S)*a*(p-1)
    for d,m in pattern(S):
        val-=2*sum(a-j*(m//d) for j in range(1,(a-1)//(m//d)+1) if gcd(j,d)==1)
    return val
@lru_cache(None)
def direct(S,p,a):
    return sum(len({(j-r*i)%p for i in S for j in range(a)}) for r in range(1,p))
def count_sets():
    C=Counter()
    for p in [3,5,7,11,13,17,23,31,37]:
        for k in range(3,min(p,9)+1):
            for a in range(1,1+(p-1)//(k-1)+1):
                for code in range(1,1<<k):
                    S=tuple(bits(code))
                    w=exact(S,p,a)
                    assert w==direct(S,p,a),(p,k,S,a,w,direct(S,p,a))
                    if len(S)==3 and S==(0,1,2):
                        assert w==3*a*(p-1)-3*a*(a-1)+2*((a-1)**2//4)
                    assert coef(S)<=F(len(S)*(len(S)-1),2)
                    C[k]+=1
    print('Pattern laws',sum(C.values()),C)
    # The small interval assumption matters.
    for p in (3,5,7,11,13,17):
        for k in range(3,p+1):
            for a in range(2,p+1):
                S=tuple(range(k))
                if (k-1)*(a-1)<p:continue
                raw=len(S)*a*(p-1)-2*sum(sum(a-j*(m//d) for j in range(1,(a-1)//(m//d)+1) if gcd(j,d)==1) for d,m in pattern(S))
                if raw!=direct(S,p,a):
                    print('Large interval fails',p,k,a,raw,direct(S,p,a))
                    return
    raise AssertionError
def charge(S,p,a):
    # S is the list of active residues on the word in its given order,
    # encoded as a tuple of (index, residue) pairs.
    if not S:return 0
    if len({r for j,r in S})==1:return a*(p-1)
    return exact(tuple(j for j,r in S),p,a)
def test():
    rng=Random(125)
    cases=hits=inside=0
    for p in (3,5,7,11,13,19):
        for k in range(3,min(p,8)+1):
            for _ in range(120):
                a=rng.randint(1,1+(p-1)//(k-1))
                t=p*rng.randint(1,7)
                x0=rng.randint(-64,64)
                h=rng.randint(-15,15)
                S=[x0]
                for j in range(k-1):S.append(S[-1]+h+t*rng.randint(0,1))
                if len(set(S))!=k:continue
                active=tuple((i,x%p) for i,x in enumerate(S) if rng.randrange(3))
                via=charge(active,p,a)
                direct_count=sum(any((r*z+s)%p<a for i,z in active) for r in range(1,p) for s in range(p))
                assert via==direct_count
                cases+=1;hits+=via;inside+=(h%p==0)
    print('Ordered progression and signed word checks',cases,inside,hits)
if __name__=='__main__':count_sets();test()
