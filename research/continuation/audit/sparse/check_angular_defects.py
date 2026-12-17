"""Exact polygon integration and multiscale checks. No external dependencies."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
import json

out = Counter()
ties = {}


def polygons():
    for h in range(2,15):
        target=F(1,4*(h-1)) if h%2==0 else (F(1,h)+F(1,h-2))/8
        mass = F(1,h)
        best = []
        # Integrate the common envelope by retaining for each slope the
        # tightest intercept. A linear piece can change at another pair
        # of coordinates, whose differences have slope at most h.
        breaks=sorted({F(a,b) for b in range(1,h+1) for a in range(0,b+1)})
        for bits in product((0,1),repeat=h):
            if len(set(bits))==1: continue
            out['bit vectors']+=1
            n=[0]
            for bit in bits: n.append(n[-1]+bit)
            intervals=[(s,min(1+n[i]-n[i-s] for i in range(s,h+1)),
                          min(1-n[i]+n[i-s] for i in range(s,h+1))) for s in range(1,h+1)]
            low=max(F(-c,s) for s,c,_ in intervals)
            high=min(F(c,s) for s,_,c in intervals)
            # This labels L(v)=min(1+n_i-n_j+(j-i)v).
            if low>=high: continue
            # low,high were calculated in the reflected -v coordinate.
            low,high=-high,-low
            lines=[(i,n[i]) for i in range(h+1)]
            ts=[t for t in breaks if low<=t<=high]
            assert ts[0]==low and ts[-1]==high
            values=[]
            for t in ts:
                f=[i*t-c for i,c in lines]
                values.append(1-max(f)+min(f))
            area=sum((q-p)*(a+b)/2 for p,q,a,b in zip(ts,ts[1:],values,values[1:]))
            assert area>0 and area<=target
            peak=ts[values.index(max(values))]
            assert 2<=peak.denominator<=h and max(values)==F(1,peak.denominator)
            mass+=area
            if area==target: best.append(''.join(map(str,bits)))
            out['positive polygons']+=1
        assert mass==1 and len(best)>=2
        if h>=6: assert len(best)==2
        assert all(''.join(str((i+b)%2) for i in range(h)) in best for b in (0,1))
        ties[str(h)]={'weight':str(target),'attainers':best}


def primepow(p,K):
    n=p
    while n<K: n*=p
    return n


def multiscale():
    for K in range(2,16):
        primes=[p for p in range(2,K+1) if all(p%i for i in range(2,p))]
        M=prod(primepow(p,K) for p in primes)
        for q in list(range(1,250))+[d*M**j for j in range(K) for d in range(1,2*K)]:
            Q=[q//gcd(q,M**j) for j in range(K)]
            assert sum(1<x<K for x in Q)<=1
            for j in range(1,K):
                if 1<Q[j]<K: assert Q[j-1]>=K*Q[j]
            out['denominator windows']+=1
        for d in (1,2,5,17):
            for n in range(1,2*K+7):
                for r in range(-3,4):
                    s=d*K**n+r
                    if s<=0: continue
                    assert sum(d*K**(3+2*i)<s<d*K**(5+2*i) for i in range(K))<=1
                    out['slope windows']+=1
        for q in range(1,110):
            for j in range(K):
                L=gcd(q,M**j)
                Q=q//L
                assert {u for u in range(q) if gcd(u,q)==1 and (u-1)%L==0}=={
                         (1+L*z)%q for z in range(Q) if gcd(1+L*z,Q)==1}
                out['constrained unit grids']+=1


if __name__=='__main__':
    polygons()
    multiscale()
    print(json.dumps({'checks':dict(out),'sharp':ties},indent=2,sort_keys=True))
