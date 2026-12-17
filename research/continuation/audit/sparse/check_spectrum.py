"""Exact Walsh-group tests for the weighted Fourier estimate."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
import json


def conv(u,v):
    return tuple(sum(u[i]*v[i^j] for i in range(len(u))) for j in range(len(u)))


def fourier(u):
    return tuple(sum((-1)**((i&j).bit_count())*u[i] for i in range(len(u)))
                 for j in range(len(u)))


@lru_cache(None)
def masks(P):
    out=[]
    for mask in range(1,1<<P):
        S=tuple(i for i in range(P) if mask>>i&1)
        out.append((S,len({i^j for i,j in product(S,S)})))
    return out


def check(u,rng,out):
    P=len(u);D=sum(u);a=fourier(u)
    assert fourier(a)==tuple(P*t for t in u)
    for A in sorted(set(map(abs,a))-{0}):
        delta=F(A,D)
        Gamma=[i for i,v in enumerate(a) if abs(v)>=A];m=len(Gamma)
        K=min(k for S,k in masks(P) if 2*sum(u[i] for i in S)>=A)
        c=K*(delta/2)**4
        h=tuple(rng.randint(1,3) if i in Gamma else 0 for i in range(P))
        f=fourier(tuple(t*(1 if v>=0 else -1) for t,v in zip(h,a)))
        S=[i for i,w in enumerate(f) if 2*D*abs(w)>=A*sum(h) and u[i]]
        assert 2*sum(u[i] for i in S)>=A
        SS={i^j for i,j in product(S,S)}
        assert len(SS)>=K
        w=[rng.randint(1,7) for _ in range(P)]
        r=conv(tuple(x*x for x in h),tuple(x*x for x in h))
        assert c*sum(h)**4<=P*sum(w)*sum(F(i,j) for i,j in zip(r,w))
        out['weighted_estimates']+=1
        B=tuple(int(i in Gamma) for i in range(P))
        t=conv(B,B);E=sum(x*x for x in t)
        assert c*E*E<=P*m**5
        assert sum(x**4 for x in fourier(B))==P*E
        out['spectral_energies']+=1
        for g in (t,tuple(rng.randint(0,5) for _ in range(P))):
            C=conv(B,g)
            assert c*sum(x**4 for x in C)<=P*m*m*sum(x*x for x in g)**2
            g2=tuple(x*x for x in g);om=conv(g2,g2)
            assert sum(om)==sum(g2)**2
            for i,j in product(Gamma,Gamma):
                assert sum(g2[i^v]*g2[j^v] for v in range(P))==om[i^j]
                out['omega_translates']+=1
            out['restriction_tests']+=1
        for s in (2,4,6):
            H=sum(F(abs(x),D)**(2*s) for x in a)
            assert (m*delta**s)**4<=E*H
            assert c*m**3*delta**(8*s)<=P*H**2
            out['moment_transfers']+=1


def zcmp(a,b):
    # z=(sqrt(13)−1)/2, exactly compare z^b with 2^a.
    x,y=1,0
    for _ in range(b):x,y=3*y,x-y
    p=2*x-y-2**(a+1)
    if p>=0 and y>=0:return 1
    if p<=0 and y<=0:return -1
    return 1 if (p>0)==(p*p>13*y*y) else -1


def main():
    out=Counter();rng=Random(142)
    for P in (2,4):
        for u in product(range(3),repeat=P):
            if any(u):check(u,rng,out)
    for u in product(range(2),repeat=8):
        if any(u):check(u,rng,out)
    for _ in range(80):check(tuple(rng.randint(1,8) for _ in range(8)),rng,out)
    for A in (1,3,17,56,10000):
        b=4*(A+2)
        for M in range(2*b,2*b+20003):
            s=2*((3*M-4*A)//8);j=M//2
            assert 2<=s<M and 4*s+4*A<=3*M
            assert 4*(s+b)>=3*(M+b)
            assert 2*(j+b)>=M+b
            out['endpoint_roundings']+=1
    for a,b,sign in ((3816,10000,-1),(3815,10000,1),
                     (6170,16170,1),(6171,16171,-1)):
        assert zcmp(a,b)==sign
        out['band_exponents']+=1
    assert 4**10000>3**10000*2**4150
    assert 4**10000<3**10000*2**4151
    assert 3**24094>2**10000*4**14094
    assert 3**24095<2**10000*4**14095
    out['new_exponents']+=4
    print(json.dumps(dict(out),indent=2,sort_keys=True))


if __name__=='__main__':main()

