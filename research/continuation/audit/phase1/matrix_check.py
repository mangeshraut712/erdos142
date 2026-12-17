#!/usr/bin/env python3
"""Finite checks of the integer matrix, row distribution, leaves and contrasts."""
from random import Random
from fractions import Fraction as F
from collections import Counter
import json

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]
def tr(A):
    return list(map(list,zip(*A)))
def dot(a,b):
    assert len(a)==len(b)
    return sum(x*y for x,y in zip(a,b))
def apply(A,b):
    return [dot(row,b) for row in A]
def product(A,B):
    C=tr(B)
    return [[dot(a,b) for b in C] for a in A]
def sub(a,b):
    return [x-y for x,y in zip(a,b)]
def make(n,c):
    H=[[1]]
    while len(H)<n:
        H=[a+a for a in H]+[a+[-v for v in a] for a in H]
    I=eye(n);S=I[1:]+[[0]*n]
    A=product(S,tr(H))
    assert product(A,H)==[[n*u for u in r] for r in S]
    M=[a+b for a,b in zip(I,H)]+[a+b for a,b in zip(A,I)]
    assert set(sum(M,[]))=={-1,0,1}
    P=[[n**(j-i) if j>=i else 0 for j in range(n)] for i in range(n)]
    def solve(a):
        f=a[:n];g=a[n:]
        y=apply(P,sub(g,apply(A,f)))
        return sub(f,apply(H,y))+y
    J=eye(2*n)
    B=tr([solve(v) for v in J])
    assert product(B,M)==J==product(M,B)
    z=B[n];weight=list(map(abs,z));Z=sum(weight)
    assert z[-1]==n**(n-1) and Z>=n**(n-1)
    signs=[1 if x>=0 else -1 for x in z]
    R=[[s*x for x in a] for s,a in zip(signs,M)]
    v=solve(signs)
    assert apply(R,v)==[1]*(2*n)
    assert apply(tr(R),weight)==J[n]
    rng=Random(n)
    for row in R:
        for _ in range(12):
            a=[u if rng.choice([0,1]) else 0 for u in row]
            b=sub(row,a)
            assert dot(v,a)+dot(v,b)==1
            c["span_identities"]+=1
    c["checked_inverse_entries"]+=8*n*n
    c["signed_rows"]+=2*n
    return R,v,weight,Z

def leaves(n,data,c):
    R,v,w,Z=data;d=F(1,Z)
    for j,col in enumerate(tr(R)):
        P=sum(F(a,2*Z) for s,a in zip(col,w) if s==1)
        Q=sum(F(a,2*Z) for s,a in zip(col,w) if s==-1)
        assert P+Q<=F(1,2) and max(P,Q)<=F(9,32)
        assert P-Q==(d/2 if j==n else F(0))
        for i in range(65):
            p=F(15,32)+F(i,1024)
            q=(p-Q)/(1-P-Q)
            assert 0<=q<=1
            assert Q+(1-P-Q)*q==p and P+(1-P-Q)*q==p+P-Q
            c["leaf_laws"]+=1

def contrasts(c):
    rng=Random(1941)
    for h in range(1,12):
        b=2**h
        for _ in range(32):
            v=[rng.randrange(2) for _ in range(b)]
            s=0
            for j in range(h):
                r=2**j
                for l in range(0,b,2*r):
                    d=F(sum(v[l:l+r])-sum(v[l+r:l+2*r]),r)
                    s+=2*r*d*d
                    c["nodes"]+=1
            assert s==4*(sum(v)-F(sum(v)**2,b)) and s<=b
            c["orthogonal_decompositions"]+=1

if __name__=="__main__":
    c=Counter()
    for n in [2,4,8,16,32,64]:
        data=make(n,c)
        if n>=4:
            leaves(n,data,c)
    contrasts(c)
    print(json.dumps(dict(status="passed",**c),indent=2))
