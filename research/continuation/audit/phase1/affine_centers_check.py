#!/usr/bin/env python3
"""Exact covariance, conditional completion and tail checks for AFFINE_CENTERS."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from gaussian_check import dot, matmul, mulvec, inv, tr, gram, add, scale, vsub, eye, quad, det
from predictive_check import normalize, expectation
from threshold_check import ln
import json

def tensor(A,B):
    return [[x*y for x in r for y in s] for r in A for s in B]

def block(M,x):
    return [x]+[F(0)]*len(M)

def form(x,A):
    return matmul(matmul(x,A),tr(x))

def basis(m):
    return [F(1)]+[F(0)]*m

def diag(v):
    return [[t if i==j else F(0) for j,t in enumerate(v)]
            for i in range(len(v))]

def comparisons():
    out=Counter()
    for m,n,seed in product((1,2,3),(2,3),(0,2,4)):
        t=F(1,130+seed);ts=F(1,333+seed);a0=F(4,5)
        c=F(1,10**100)
        # Non-coordinate, variable-rank Gaussian support E.
        rot=add(eye(n),scale(-F(2,n),[[F(1)]*n for j in range(n)]))
        assert gram(rot)==eye(n)
        cols=(1 if seed==0 else n-1 if seed==2 else n)
        I=eye(n)
        Emb=[r[:cols] for r in rot]
        S=diag([ts]+[c]*(cols-1))
        bar=form(Emb,S)
        D=diag(basis(m))
        M=[[F(int(i==j))+F((1+seed+i*j)%5,15)
            for j in range(m+1)] for i in range(m+1)]
        C=scale(ts/F(320),gram(M))
        V=add(scale(a0,D),C)
        R=add(scale(F(3,4),D),scale(F(1,2)/ts,C))
        for z in (F(0),c,ts):
            L=add(add(V,scale(-t,D)),scale(z,add(D,scale(-1,R))))
            assert L==add(scale(a0-t+z/4,D),scale(1-z/(2*ts),C))
            assert det(L)>0
            out['positive_blocks']+=1
        Om=add(tensor(add(V,scale(-t,D)),I),tensor(add(D,scale(-1,R)),bar))
        dim=n*(m+1)
        pre=inv(Om)
        for ind in ([1]*m,[0]*m,[2*(-1)**j for j in range(m)]):
            i=[F(1)]+list(map(F,ind))
            a=quad(V,i)-t;r=quad(R,i)
            assert F(3,4)<=r<=F(7,8)
            T=tensor([i],I); U=tensor([[-z for z in i[1:]]]+eye(m),I)
            P=add(scale(a,I),scale(1-r,bar))
            assert form(T,Om)==P
            out['projected_covariances']+=1
            # Check ordinary completion using arbitrary x, centered input, arbitrary y.
            assert matmul(T,U)==[[F(0)]*(m*n) for _ in range(n)]
            cond=form(tr(U),pre)
            assert det(cond)*det(Om)==det(P)
            x=[F(j+seed,5) for j in range(n)]
            x0=x+[F(0)]*(m*n)
            ystar=mulvec(scale(-1,inv(cond)),mulvec(tr(U),mulvec(pre,x0)))
            for shift in (1,10**40):
                y=[F((j+seed)%5+shift,3) for j in range(n*m)]
                z=[a+b for a,b in zip(x0,mulvec(U,y))]
                assert mulvec(T,z)==x
                assert quad(pre,z)==quad(inv(P),x)+quad(cond,vsub(y,ystar))
                out['joint_completions']+=1
            # Check conditional completion when the second summand is supported on E.
            SE=scale(1-r,S)
            HE=add(scale(1/a,eye(cols)),inv(SE))
            assert det(HE)*a**n*det(SE)==det(P)
            w0=mulvec(inv(HE),mulvec(scale(1/a,tr(Emb)),x))
            for shift in (1,10**50):
                w=[F(j+shift,9) for j in range(cols)]
                u=vsub(x,mulvec(Emb,w))
                assert dot(u,u)/a+quad(inv(SE),w)==quad(inv(P),x)+quad(HE,vsub(w,w0))
                out['subspace_completions']+=1
    return out

def tail():
    out=Counter()
    for n,m,k,s in product(range(2,8),range(2,6),range(5),range(4)):
        a=F(101,100)*2**k
        p=normalize(1+(i*i+k)%7 for i in range(n))
        q=normalize(1+(j+s)%5 for j in range(m))
        B=[[F((i+2*j+s)%7,3)*a for j in range(m)] for i in range(n)]
        B[0][-1]=a*2**(k+n)
        avg=[expectation(q,lambda j:B[i][j]) for i in range(n)]
        event=sum(z for z,b in zip(p,avg) if b>=F(999,1000)*a)
        lo=F(998,1000)*a
        trunc=expectation(p,lambda i:expectation(q,
            lambda j:B[i][j] if B[i][j]>=lo else F(0)))
        assert trunc>=event*a/1000>0
        total=F(0);level=lo;candidates=[]
        while level<=max(map(max,B)):
            probs=[sum(p[i] for i in range(n) if B[i][j]>=level) for j in range(m)]
            prob=dot(q,probs)
            assert max(probs)>=prob
            candidates.append(prob*level**2)
            total+=2*level*prob
            level*=2
            out['fixed_tuple_steps']+=1
        assert total>=trunc
        assert max(candidates)>=event*a*a/5000
        out['tail_laws']+=1
    assert ln(F(1000,998))[1]<F(3,1000)
    return out

if __name__ == '__main__':
    print(json.dumps(dict(status='passed',**(comparisons()+tail())),indent=2))

