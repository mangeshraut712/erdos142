#!/usr/bin/env python3
"""Exact entropy and cell checks for POSTERIOR_ENERGY.tex."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import prod
from random import Random
import json

def entropy(a):
    """exp(n H(a)) with the empirical law of n entries."""
    v=Counter(a)
    n=sum(v.values())
    return F(n**n,prod(m**m for m in v.values()))

def trees(c):
    rng=Random(23111)
    for p in [3,5,6,8,11,16,31,53]:
        for trial in range(10):
            t=8; xs=[];vs=[[] for i in range(t)]
            for x in range(1,6):
                q=[rng.randrange(p) for j in range(5)]
                for row in vs:
                    rng.shuffle(q)
                    row.extend(q)
                xs.extend([x%p]*len(q))
            d=entropy(xs)
            h=entropy(zip(xs,vs[0]))/d
            signs=[(-1)**j.bit_count() for j in range(t)]
            W=[[(s*v-(s<0)*x)%p for x,v in zip(xs,row)]
                  for row,s in zip(vs,signs)]
            @lru_cache(None)
            def rows(mask):
                return [sum(z for j,z in enumerate(xx) if mask >> j & 1)%p
                        for xx in zip(*W)]
            @lru_cache(None)
            def cond(mask):
                return entropy(zip(xs,rows(mask)))/d
            @lru_cache(None)
            def g(mask,j):
                return entropy((x*j+u)%p for x,u in zip(xs,rows(mask)))/cond(mask)
            s=g(1,0)*g(1,1)
            for i in range(t):
                assert s==g(1<<i,0)*g(1<<i,1)
                c["marginal_identities"]+=1
            def merge(a,b,i,j):
                assert not (a&b)
                m=(a|b).bit_length()
                loss=(h**m/cond((1<<m)-1))**2
                assert g(a|b,i+j)<=g(a,i)*g(b,j)*loss
                assert g(a|b,i+j+1)*d<=g(a,i)*g(b,j)*g(a,i+1)*g(b,j+1)*loss
                c["adjacent_inequalities"]+=1
            for m in range(1,9):
                assert cond((1<<m)-1)<=h**m
                for I in range(1<<m):
                    assert cond((1<<m)-1)<=cond(I)*h**(m-I.bit_count())
                    c["subset_entropies"]+=1
                if m>1:
                    for i in range(10):
                        a=rng.randrange(1,(1<<m)-1)
                        b=a^((1<<m)-1)
                        merge(a,b,rng.randrange(-m,m+1),rng.randrange(-m,m+1))
            def Z(l):
                u=(1<<(2*l))-1
                return g(u,l)**2*g(u,l+1)*g(u,l-1)
            for l in range(1,5):
                m=2*l;L=(h**m/cond((1<<m)-1))**2
                if l==1:
                    assert Z(1)*d**2<=s**6*L**4
                else:
                    assert Z(l)*d**10<=Z(l-1)**3*s**12*L**12
                c["central_recursions"]+=1

def weighted(c):
    rng=Random(3011)
    for p in range(3,11):
        for _ in range(12):
            w=[rng.randrange(3) for j in range(p)]
            w[0]=1
            r=[sum(w[x]*w[(x+v)%p] for x in range(p)) for v in range(p)]
            E=sum(a*a for a in r)
            assert E==sum(sum(w[x]*w[(z-x)%p] for x in range(p))**2 for z in range(p))
            P=[];U=[];V=[]
            for x in range(p):
                for y in range(p):
                    n=w[x]*w[y]*r[(y-x)%p]
                    P.extend([x]*n);U.extend([y]*n);V.extend([(y-x)%p]*n)
            assert len(P)==E and Counter(P)==Counter(U)
            d=entropy(P);e=entropy(V);z=entropy(zip(P,U))
            wgt=prod(w[x] for x in P)
            assert z*z*wgt**4==E**E*e
            h=z/d;s=d*e/h**2
            assert s*E**E==d**3*wgt**4
            c["energy_identities"]+=1

def cells(c):
    for p in range(3,81):
        for q in [2,3,5,12,18,41,127]:
            for i in range(p):
                for j in range(p):
                    out=((i+j)%p)*q//p
                    z=(i*q//p+j*q//p)%q
                    assert out==z or out==(z+1)%q
                    c["cell_pairs"]+=1
    for b in [F(29,12),F(121,50),F(49,20),F(5,2),F(3)]:
        p=4/b
        assert b*(3*p/4-1)==3-b
        c["exponent_identities"]+=1
    for n in range(1,1001):
        assert sum((F(1,3)**j for j in range(min(20,n))))<=F(3,2)
        # Recurrence Z_1=3s-d, Z_n=3 Z_{n-1}+6s-5d.
        a,b=(6*3**(n-1)-3,F(7*3**(n-1)-5,2))
        assert b/a<F(7,12)
        assert F(7,12)-b/a==F(3,4*a)
        c["finite_endpoint_gaps"]+=1

if __name__=='__main__':
    c=Counter()
    trees(c);weighted(c);cells(c)
    print(json.dumps(dict(status="passed",**c),indent=2))
