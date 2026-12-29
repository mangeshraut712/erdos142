"""Verify (113), the carries and the affine projection for each pair."""
from patterns import law,value,aps
from itertools import product,combinations
from collections import Counter
from functools import lru_cache
from random import Random
from math import gcd

@lru_cache(None)
def increments(p,a):
    return [l for l in range(p) if (1+a*l)%p]
@lru_cache(None)
def masses(p,a,k,h):
    return {S:sum(value(S,p,(l*h)%p) for l in increments(p,a)) for S in law(k)}
def verify(U,k,p,a):
    t=a*p
    lifts=active=pairs=0
    for l,c in product(increments(p,a),range(p)):
        I={x+a*((l*x+c)%p):x for x in U}
        assert len(I)==len(U)
        lifts+=len(aps(I,k))
    for x,y in product(U,repeat=2):
        if x==y:continue
        for S,count in masses(p,a,k,(y-x)%p).items():
            if not count:continue
            d=y-x-t*S[1]
            word=tuple(x+j*d+t*S[j] for j in range(k))
            if len(set(word))!=k or not set(word)<=U:continue
            active+=count
            if 0<S[-1]<k-1:
                for i,j in combinations(range(k),2):
                    l=next(l for l in range(k) if (j-i)*(S[l]-S[i])!=(l-i)*(S[j]-S[i]))
                    coeff=(j-i)*(S[l]-S[i])-(l-i)*(S[j]-S[i])
                    const=(j-i)*word[i]+(l-i)*(word[j]-word[i])
                    assert (j-i)*word[l]==const+t*coeff
                    step=(j-i)//gcd(coeff,j-i)
                    assert (const+(t+step)*coeff)%(j-i)==0
                    pairs+=1
    assert 2*lifts==active
    return lifts,pairs
if __name__=='__main__':
    rng=Random(113);num=total=pairs=0
    for k,p,a in product(range(3,9),[2,3,5,7,11],[1,2,3,5,7]):
        for _ in range(5):
            U={x for x in range(-13,27) if rng.randrange(4)!=0}
            L,H=verify(U,k,p,a)
            num+=1;total+=L;pairs+=H
    print('local tests, target progressions and pair projections',num,total,pairs)

