"""Finite verification of resistance_real.tex and resistance_transfer.tex.
Standard library, exact integer and rational computations. The estimates at
large k and the asymptotic application are arguments in the manuscript.
"""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from math import comb, factorial
from random import Random
import json

rng=Random(202612141653)
out=Counter()

def partitions(n):
    def rec(path):
        if len(path)==n:
            yield path
        else:
            for h in range(max(path)+2):yield from rec(path+(h,))
    yield from rec((0,))

def dot(a,b):return sum(x*y for x,y in zip(a,b))

def orthogonal(rows,expected):
    base=[]
    for r in rows:
        v=list(map(F,r))
        for u,n in base:
            z=dot(u,v)/n
            v=[b-z*a for a,b in zip(u,v)]
        n=dot(v,v)
        if n:base.append((v,n))
    assert len(base)==expected
    return base

def resistance(v,W):
    n=len(W);m=max(v)+1
    assert n+1==len(v)
    c=[[W[i]*(int(v[i+1]==j)-int(v[i]==j)) for i in range(n)] for j in range(m)]
    base=orthogonal(c,m-1)
    potential=[]
    for z,norm in base:
        p={v[0]:F(0)}
        for i,x in enumerate(z):
            y=p[v[i]]+x/W[i]
            if v[i+1] in p:assert p[v[i+1]]==y
            p[v[i+1]]=y
        potential.append((p,norm))
    R=[[sum((p[a]-p[b])**2/q for p,q in potential) for b in range(m)] for a in range(m)]
    assert sum(W[i]**2*R[v[i]][v[i+1]] for i in range(n))==m-1
    out['weighted Foster identities']+=1
    for i,j,k in product(range(m),repeat=3):
        assert R[i][k]<=R[i][j]+R[j][k]
        out['resistance triangles']+=1
    for ell in range(1,n//2+1):
        total=0
        for i in range(n):
            a=i if i+ell<=n else i+1-ell
            B=range(a,a+ell)
            r=[(F(W[i],ell*W[j]) if j in B else 0) for j in range(n)]
            proj=sum(dot(r,h)**2/q for h,q in base)
            assert proj==F(W[i]**2,ell**2)*R[v[a]][v[a+ell]]
            total+=proj
            out['interval projected norms']+=1
        assert total*ell<=8*(m-1)
        out['trace bounds']+=1

def discrete_energy():
    for n in range(2,28):
        edge=[(i+1)*(n-i-1) for i in range(n)]
        def apply(v):
            return [edge[i]*(v[i]-v[(i+1)%n])+edge[i-1]*(v[i]-v[i-1]) for i in range(n)]
        orth=[]
        for d in range(n):
            b=[comb(i,d) for i in range(n)]
            for i,x in enumerate(apply(b)):
                assert x==d*(d+1)*b[i]-d*(n-d)*(comb(i,d-1) if d else 0)
                out['binomial columns']+=1
            coefs=[F(1)]
            for j in range(d):
                coefs.append(-coefs[-1]*F((d-j)*(d+j+1),(j+1)*(n-j-1)))
                if 2*d<=n:
                    assert abs(coefs[-1])<=F(4*d*d,n)**(j+1)/factorial(j+1)
                    out['binomial coefficient bounds']+=1
            Q=[sum(comb(i,j)*x for j,x in enumerate(coefs)) for i in range(n)]
            assert Q[0]==1 and apply(Q)==[d*(d+1)*x for x in Q]
            for w in orth:assert dot(Q,w)==0
            orth.append(Q)
            assert dot(Q,apply(Q))==sum(edge[i]*(Q[i]-Q[i+1])**2 for i in range(n-1))
            out['discrete orthogonal vectors']+=1
            if 2*d<=n:
                for u in [1,2,3,5,10,100]:
                    left=sum((-1)**j*comb(u+j-1,j)*x for j,x in enumerate(coefs))
                    right=sum(comb(n-1+u,j)*x for j,x in enumerate(coefs))
                    assert left==(-1)**d*right
                    out['reflected extrapolations']+=1

def transfer():
    for k in range(8,99):
        for D in range(2,min(13,k//2)+1):
            L=D-1
            for b in [1,2,5,11,15]:
                # A degree-D real polynomial equals a higher degree
                # rational polynomial plus a small error modulo one.
                q=2*k**(2*D+5)*b
                P=[F(rng.randrange(-99,99),b)+F(rng.randrange(-3,3),q) for _ in range(D+1)]
                H=[F(round(x*b),b) for x in P]+[F(rng.randrange(-4,5)) for _ in range(L)]
                y=lambda C,t:sum(comb(t,j)*x for j,x in enumerate(C))
                vals=[y(H,t)+round(y(P,t)-y(H,t)) for t in range(D+1)]
                a=[]
                while vals:
                    a.append(vals[0])
                    vals=[v-u for u,v in zip(vals,vals[1:])]
                assert len(a)==D+1
                for t in [0,D,k-1]:
                    assert (b*y(a,t)).denominator==1
                    assert (y(a,t)-y(H,t)).denominator==1
                    assert abs(y(a,t)-y(P,t))<F(1,2*b)
                    out['degree reduction sites']+=1

if __name__=='__main__':
    for n in range(2,7):
        for v in partitions(n):
            for W in [[1]*(n-1),[rng.choice([2,3,4]) for _ in range(n-1)]]:
                resistance(v,W)
    for _ in range(28):
        n=rng.randrange(8,14)
        v=list(range(n));rng.shuffle(v)
        resistance(v,[rng.choice([2,3,4]) for _ in range(n-1)])
    discrete_energy()
    transfer()
    print(json.dumps(out,sort_keys=True,indent=2))
