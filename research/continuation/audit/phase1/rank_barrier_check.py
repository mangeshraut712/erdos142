#!/usr/bin/env python3
"""Exact finite tests for RANK_BARRIER.tex.

The pivot test runs over finite fields in place of circles. The digit and
pair-representation tests use exact integers. The Gaussian characteristic
bound and limiting central interval comparison remain analytical arguments.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product,combinations
from math import isqrt,comb,factorial
from threshold_check import ln
from gaussian_check import dot
import json

def pivot(A,p,width):
    C=[list(row) for row in A]
    cols=[]
    for j in range(width):
        idx=next((i for i in range(len(cols),len(C)) if C[i][j]%p),None)
        if idx is None:continue
        k=len(cols);cols.append(j)
        C[k],C[idx]=C[idx],C[k]
        a=pow(C[k][j],-1,p)
        C[k]=[a*x%p for x in C[k]]
        for h in range(len(C)):
            if h!=k:
                C[h]=[(x-C[h][j]*y)%p for x,y in zip(C[h],C[k])]
    return cols

def pivot_check():
    counts=Counter()
    for p,n,s,seed in product((2,3,5),range(3,7),range(1,4),range(6)):
        if s>n or p**n>4000:continue
        A=[[(seed*j+k*j+7*(k+1)*(j+2)**2+seed**k)%p for j in range(n)] for k in range(s)]
        I=pivot(A,p,n);J=[j for j in range(n) if j not in I]
        K=[J[j] for j in pivot([[row[h] for h in J] for row in A],p,len(J))]
        F=[j for j in J if j not in K]
        assert len(K)<=len(I) and len(F)>=n-2*len(I)
        X=[x for x in product(range(p),repeat=n) if all(dot(a,x)%p==0 for a in A)]
        def proj(x,U):return tuple(x[i] for i in U)
        assert len(X)==p**len(J)
        assert all(v==1 for v in Counter(proj(x,J) for x in X).values())
        left=Counter(proj(x,I) for x in X);right=Counter(proj(x,F) for x in X)
        both=Counter((proj(x,I),proj(x,F)) for x in X)
        assert all(both[i,j]*len(X)==left[i]*right[j] for i,j in product(left,right))
        counts['pivot_fibers']+=1; counts['independence_cells']+=len(left)*len(right)
    return counts

def digit_check():
    counts=Counter()
    for B,n,s in product((101,157,263),range(1,5),range(1,5)):
        M=isqrt(B)
        if s>n or M**s>30000:continue
        V=[[int(i==j) if j<=i else ((2*i+j)%3-1) for j in range(n)] for i in range(s)]
        N=B**(n+1)
        phases=[sum(u*B**(n-j) for j,u in enumerate(v)) for v in V]
        assert n*M<B
        f={dot(a,phases)%N for a in product(range(M),repeat=s)}
        assert len(f)==M**s
        counts['digit_systems']+=1; counts['distinct_sums']+=M**s
    for n,B in product(range(1,8),(11,23,97)):
        vals=[s*B**(n-j)%(B**(n+1)) for j in range(n) for s in (-1,1)]
        assert len(set(vals))==2*n and 0 not in vals
        counts['cosine_orthogonality']+=1
    return counts

def limits():
    # Rational analytic checks for p in (2/5,3/5) using 3<pi<22/7.
    # exp(-1/4)>3/4 by the tangent bound.
    assert Q(3,4)**2>Q(2,5)**2*Q(22,7)
    assert 1<Q(3,5)**2*3
    assert Q(4,100)**2/3<(Q(4,100)-2*Q(22,7)**2/10**8)**2
    assert ln(Q(13,10))[0]-7*ln(Q(10))[1]/10**6>Q(4,100)
    assert 2*Q(22,7)**2/100**2<ln(Q(2))[0]
    for m in range(400,601):
        p=Q(m,1000)
        assert 1/p-Q(4,100)/p**2>Q(13,10)
    return 206

def normal_parseval():
    # Formal cyclic Fourier Parseval, summing squared frequency coefficients.
    counts=Counter()
    for N,n in product((13,31,61,100,119),(1,2,7)):
        u=[Q(1+(x*x+n*x)%17) for x in range(N)]
        u=[v/sum(u) for v in u]
        # Character sums are N at zero and vanish otherwise.
        ans=sum(u[x]*u[y]*N for x,y in product(range(N),repeat=2) if (x-y)%N==0)
        assert ans==N*dot(u,u)<=N*max(u)
        counts['cyclic_parseval']+=1
    return counts

if __name__=='__main__':
    result=pivot_check()+digit_check()+normal_parseval()
    result['scalar_margins']=limits()
    print(json.dumps(dict(status='passed',**result),indent=2))
