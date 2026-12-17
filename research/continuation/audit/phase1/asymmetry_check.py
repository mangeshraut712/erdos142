#!/usr/bin/env python3
"""Exact finite checks of ASYMMETRY.tex. Compare logs by rational products."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations, product, combinations_with_replacement
from math import prod, comb, isqrt
from random import Random
import json
from shannon_check import conv, den, entropy_power, law, reverse, exponent

c=Counter()


def entropy_checks(n):
    def check(q,p,flat=False):
        a=conv(q,p)
        b=conv(q,reverse(p))
        r=conv(a,reverse(p))
        assert r==conv(b,p)
        D=den(p)*den(q)
        eq=entropy_power(q,D)
        e=entropy_power(a,D)/eq
        k=prod((x/y)**exponent(x,D) for x,y in zip(q,r) if x)
        assert e>=k>=1
        c['reverse_kl']+=1
        for l in (2,3,4):
            assert e**l*eq**(l-1)*sum(y**l for y in b)**D>=1
            c['renyi']+=1
        if flat:
            S=[i for i,x in enumerate(q) if x]
            m=sum(r[i] for i in S)
            assert e*m**D>=1
            D*=den(p)
            assert F(n,len(S))**exponent(m,D) <= (2*n)**D/entropy_power(b,D)
            c['flat']+=1
    for i in range(3):
        p=law(n,i)
        for j in range(3):
            check(law(n,j+1),p)
        for m in range(1,n):
            for S in combinations(range(n),m):
                if 0 not in S: continue
                check([F(1,m) if j in S else F(0) for j in range(n)],p,True)


def prime(x):
    return x>=2 and all(x%j for j in range(2,isqrt(x)+1))


def nextprime(x):
    while not prime(x): x+=1
    return x


def comp(n,t):
    for a in combinations_with_replacement(range(n),t):
        yield tuple(a.count(j) for j in range(n))


def Hcounts(values):
    # exp(L H), with L samples.
    w=Counter(values)
    L=sum(w.values())
    return F(L**L,prod(k**k for k in w.values()))


def project(n,t,lift=False):
    rng=Random(n*1000+t)
    V=list(comp(n,t))
    m=len(V); L=m*n
    assert m==comb(n+t-1,t)
    Q=nextprime(L+1)
    assert L<Q<2*L
    C=[tuple(x-(i==j) for j,x in enumerate(v)) for v in V for i in range(n)]
    assert sum(min(w)>=0 for w in C)*(n+t-1)==t*n*m
    assert sum(min(z)<0 for z in set(C))==sum(min(z)<0 for z in C)
    c['negative_uniqueness']+=len(C)
    for rep in range(15000):
        a=rng.sample(range(Q//3),n)
        if len({(x+y)%Q for x,y in combinations_with_replacement(a,2)})<n*(n+1)//2: continue
        ph=lambda v:sum(x*y for x,y in zip(a,v))%Q
        images={ph(v):v for v in V}
        r=len(images)
        if n*(m-r)>8*m: continue
        cnt=Counter(map(ph,set(C)))
        cost=sum(cnt[ph(z)] for z in C)
        if cost>20*n*m: continue
        break
    else:
        raise AssertionError('Sidon projection search')
    e=sum(v[i]>0 for v in images.values() for i in range(n))
    z=[(x-y)%Q for x in images for y in a]
    w=[(x+y)%Q for x in images for y in a]
    assert len(set(w))*(t+1)<=m*(n+t)
    assert Hcounts(z)*n**e*F(20*m,r)**(n*r)>=(n*r)**(n*r)
    c['coarse_entropy']+=1
    if not lift: return
    for B0 in (16,23):
        P=nextprime(B0*Q)
        B=P//Q; N=P//2
        T=max((T for j in range(B//4+1) for T in combinations(range(B//4),j)
             if all(2*y not in {x+z for x,z in combinations(T,2)} for y in T)),key=len)
        A=[B*i+f for i in a for f in T]
        V=[B*x+j for x in images for j in range(B)]
        assert max(A)<N and len(set(A))==len(a)*len(T)
        assert not ({x+z for x,z in combinations(A,2)} & {2*y for y in A})
        assert len({x+y for x,y in product(A,repeat=2)})<=n*n*B
        assert N<=4*Q*(B//4)
        L=len(V)*len(A)
        assert Hcounts((x-y)%P for x in V for y in A)*2**L>=Hcounts(z)**(B*len(T))*B**L
        assert Hcounts((x+y)%P for x in V for y in A)<=Hcounts(w)**(B*len(T))*(4*B)**L
        c['fine_lifts']+=1


def dilution(n):
    x=law(n,2)
    v=[F(i<2,2) for i in range(n)]
    for e in (F(1,2),F(1,3),F(1,7)):
        q=[(1-e)/n+e*y for y in v]
        D=den(v)*den(x)*n*e.denominator
        b=exponent(e,D)
        h=entropy_power([1-e,e],D)
        d=F(n**D,entropy_power(q,D))
        d0=F(n**b,entropy_power(v,b))
        assert d<=d0<=h*d
        assert F(n**D,entropy_power(conv(q,reverse(x)),D))<=F(n**b,entropy_power(conv(v,reverse(x)),b))
        assert entropy_power(conv(q,x),D)/entropy_power(q,D)<=h*entropy_power(conv(v,x),b)/entropy_power(v,b)
        c['dilutions']+=1


if __name__=='__main__':
    for j in range(3,10):
        entropy_checks(j)
        dilution(j)
    for n,t in [(4,3),(5,3),(5,4),(6,3),(7,3),(7,4),(8,3),(8,4),(9,3),(10,4)]:
        project(n,t,n<=5)
    print(json.dumps(c,sort_keys=True,indent=2))

