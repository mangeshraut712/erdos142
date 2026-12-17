"""Rational and integer checks for the spectral conditioning argument."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt,prod
import json


def walsh(u):
    return tuple(sum((-1)**((i&j).bit_count())*x for i,x in enumerate(u))
                 for j in range(len(u)))


def entropy_counts(c):
    # exp(T H) for integer masses summing to T.
    T=sum(c.values())
    return F(T**T,prod(v**v for v in c.values()))


def xor(xs):
    r=0
    for x in xs:r^=x
    return r


def physical_size(u,A):
    P=len(u)
    return min(len({i^j for i,j in product(X,X)})
               for s in range(1,1<<P)
               if (X:=[i for i in range(P) if s>>i&1])
               and 2*sum(u[i] for i in X)>=A)


def check(u,A,t,e,out):
    a=walsh(u);P=len(u);D=sum(u)
    delta=F(A,D)
    assert t%e==0
    eps=F(1,e)
    G=[i for i,v in enumerate(a) if abs(v)>=A]
    m=len(G)
    threshold=delta**(t+t//e)
    B=[i for i,v in enumerate(a) if F(abs(v),D)>=threshold]
    K=physical_size(u,D*threshold)
    c=K*(threshold/2)**4
    W=Counter()
    for xs in product(G,repeat=t):
        y=xor(xs)
        if y in B:W[y,xs[-1]]+=1
    n=sum(W.values())
    assert F(n,m**t)>=delta**t*eps/(1+eps)
    U=Counter();X=Counter();V=Counter()
    for (y,x),w in W.items():
        U[y]+=w;X[x]+=w;V[y^x]+=w
    HU,HX,HV,HW=map(entropy_counts,(U,X,V,W))
    IU=HU*HX/HW;IV=HV*HX/HW
    # exp(n*D_total)
    Q=F(m**t,n)**n
    assert HX**t*Q>=m**(n*t)
    assert IV<=Q
    assert IU**(t-1)*m**n<=len(B)**n*Q
    assert IU**(t-1)*m**n<=HU*Q
    out['conditional_entropy_identities']+=1
    h=F(0)
    prec=2**80
    for x in range(P):
        sums=[U[y]*V[y^x] for y in range(P)]
        up=sum(isqrt(z*prec*prec)+1 for z in sums if z)
        h+=F(up,n*prec)**4
        if not X[x]:continue
        lo=sum(isqrt(z*prec*prec) for z in sums)
        rz=prod(F(sums[y]*X[x]**2,n*n*W[y,x]**2)**W[y,x]
                for y in range(P) if W[y,x])
        if F(lo,n*prec)**(2*X[x])<rz:
            # Exact equality in the geometric-mean test, where radicals
            # can be evaluated by their common ratio before squaring.
            assert all((W[y,x]>0)==(sums[y]>0) for y in range(P))
            vals={F(sums[y],W[y,x]**2) for y in range(P) if W[y,x]}
            assert len(vals)==1
            assert (vals.pop()*F(X[x],n)**2)**X[x]==rz
            out['equal_geometric_means']+=1
        out['hellinger_tests']+=1
    assert c*h<=P
    assert HX<=(P/c)**n*(IU*IV)**2
    out['operator_applications']+=1


def schedules(out):
    for j in range(1,65):
        T=2**(j*(j+1)//2)
        q=F(1);p=1;u=F(1);s=F(0);z=F(0)
        for i in range(1,j+1):
            v=2**(j-i+1)
            s+=q*v*u
            z+=q*i
            q*=F(2,v+1)
            p*=v;u*=F(i*i+1,i*i)*v
            assert q<=F(2,3)**i and q*p<=2**i
            assert u<=4*p
        assert p==T and q<=F(2**j,T)
        assert s<=4*j*2**j and z<=9
        assert 2**(j+1)*T==2**((j+1)*(j+2)//2)
        for h in range(1,20):
            assert 2**(j+h)*T*2**(h*(h-1)//2)<=2**((j+h)*(j+h+1)//2)
            out['mixed_scales']+=1
        out['schedules']+=1


def main():
    out=Counter();schedules(out)
    for u in product(range(3),repeat=4):
        if not any(u):continue
        for A in sorted(set(map(abs,walsh(u)))-{0}):
            for t,e in ((2,1),(2,2),(4,1),(4,2),(4,4)):
                check(u,A,t,e,out)
    for mask in range(1,1<<3):
        u=tuple(1 if (x&mask)==x else 0 for x in range(8))
        for A in (1,sum(u)):
            check(u,A,4,4,out)
    print(json.dumps(dict(out),indent=2,sort_keys=True))


if __name__=='__main__':main()

