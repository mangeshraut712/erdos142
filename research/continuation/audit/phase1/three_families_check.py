#!/usr/bin/env python3
"""Exact finite tests for THREE_FAMILIES.tex."""
from fractions import Fraction as R
from itertools import product
from collections import Counter
from gaussian_check import quad, dot, matmul, inv, det
from affine_centers_check import diag
from predictive_check import normalize, expectation
from threshold_check import ln
import json

def covariance():
    c=Counter()
    for mk,mj in product(range(1,4),repeat=2):
        zero=lambda n:[R(0)]*n
        DK=diag([R(4,5)]+[R(1,100)]*mk)
        DJ=diag([R(4,5)]+[R(1,100)]*mj)
        C=diag([R(1,50)]+[R(1,100)]*mj)
        unit=lambda n,p:[R(int(i==p)) for i in range(n)]
        for k in range(-1,mk):
            M=quad(DK,[1]+unit(mk,k))
            for z in (R(-1,5000),R(0),R(1,5000)):
                B=[z*R((i+k)%3-1) for i in range(mj+1)]
                t=R(1,1000)
                block=[[u-4*t*v-2*t*(i==j==0) for j,(u,v)
                       in enumerate(zip(row,vrow))] for i,(row,vrow) in enumerate(zip(C,DJ))]
                S=[[M-2*t]+B]+[[b]+r for b,r in zip(B,block)]
                # Gershgorin test in each coordinate.
                assert all(row[i]-sum(abs(x) for j,x in enumerate(row) if i!=j)
                           >=R(9,1000) for i,row in enumerate(S))
                assert det(S)>0
                c['positive_step_matrices']+=1
                for j in range(-1,mj):
                    r=[R(1)]+unit(mj,j)
                    v=quad(DJ,r)
                    for s in (-1,1):
                        v1=quad(S,[1]+[s*x for x in r])+4*t*(v+1)
                        v2=M+2*s*dot(B,r)+quad(C,r)
                        assert R(3,4)<=v1==v2<=1
                        assert quad(S,[1]+zero(len(r)))+2*t==M
                        c['variance_triples']+=1
    return c

def arithmetic():
    c=Counter()
    for p,h,x,y,z,q in product(range(-2,3),range(-2,3),range(-2,3),
                               range(-2,3),range(-2,3),range(-2,3)):
        # Use a nontrivial affine map to a lattice in Z.
        b=3; f=lambda v:7*v
        U=b+q+f(p+h+2*x+2*y)
        V=b-q+f(p-h-2*x-2*z)
        W=b+f(p+y-z)
        assert U+V==2*W
        assert (U==V)==(2*f(x)==-q-f(h+y+z))
        c['triple_identities']+=1
    for err in (R(0),R(1,10**10)):
        cost=R(1,10**8); v=1+R(1,10**7); a=1-err; lo=R(999,1000)
        bad=(v-a+cost)/(v-lo)
        assert bad<R(12,10**5)
        assert a-2*(bad*v+cost)>lo
        c['error_margins']+=1
    assert ln(1+R(1,10**7)-R(1,10**9))[0]>R(5,10**8)
    for L in range(10,200):
        h=(10*L+2);u=L+10
        assert 2*(16*h+1)*u+L+1<=450*u*u
        assert ln(R(11,10))[0]-450*R(u*u,10**6*L*L)>R(4,100)
        c['score_margins']+=1
    return c

def prune():
    c=Counter()
    for n in range(2,8):
        labels=range(n)
        for seed,mask in product(range(8),range(1,7)):
            p=normalize(1+(abs(2*i+1-n)*seed+1)%7 for i in labels)
            assert p==p[::-1]
            E=[[int((seed+x-y)%7<mask) for y in labels] for x in labels]
            F=[R(((i*i+3*seed)%11)+1,12) for i in labels]
            G=F[1:]+F[:1]
            rows=[dot(x,p) for x in E]
            cols=[dot(y,p) for y in zip(*E)]
            assert rows[::-1]==cols
            m=min(dot(rows,p),dot(F,p),dot(G,p)); th=m+R(1,100)
            excess=lambda xs:dot(p,[max(R(0),x-th) for x in xs])
            loss=lambda xs:dot(p,[int(x< R(999,1000)*m) for x in xs])
            for xs in (F,G):
                assert (th-R(999,1000)*m)*loss(xs)<=th-m+excess(xs)
            w=sum(p[x]*p[y]*E[x][y] for x in labels for y in labels
                  if min(F[x],G[y])>=R(999,1000)*m)
            assert w>=m-th*(loss(F)+loss(G))-2*excess(rows)
            c['pruning_laws']+=1
    return c

if __name__=='__main__':
    print(json.dumps(dict(status='passed',**(covariance()+arithmetic()+prune())),indent=2))

