#!/usr/bin/env python3
"""Exact replay for nested interval tests and rectified low alphabets."""
from fractions import Fraction as F
from collections import Counter
from itertools import product,combinations
import json
from math import ceil
from pathlib import Path
assert __debug__
S=Counter()
def edge(X):
    return sum(2*y-x in X for x,y in combinations(sorted(X),2))
def check_rectification(q):
    # Translate minimum to zero. Failure means 2y-x has a different
    # representative inside the set. Allow equal endpoints in all tests.
    pairs = [(j,q-j) for j in range(1,(q+1)//2)]
    assert len(pairs)==(q-1)//2
    opt=0
    for p in product((0,1,2),repeat=len(pairs)):
        X={0}|{A[v-1] for v,A in zip(p,pairs) if v}
        if any(((2*y-x)%q) in X and not 0<=2*y-x<q for x in X for y in X):
            continue
        m=len(X)
        assert m<=(q+1)//2
        e=edge(X)
        assert sum((2*y-x)%q in X for y in X for x in X)==2*e+m
        S["rectified_normalized"]+=1
        opt=max(opt,q*m-2*e)
        assert e>=F(q*q,16)-F(q,2)*(F(q,2)-m)-2*q
        if q%2:
            U=X-{0}
            for a,b in pairs:
                if b not in U: U.add(a)
            s=len(U)
            assert s==(q-1)//2
            T=0
            for y in range(q):
                B=sum((2*y-x)%q in U for x in U)
                R=sum((2*x-y)%q in U for x in U)
                D=sum((x-2*y)%q in U for x in U)
                Rn=sum((2*x+y)%q in U for x in U)
                assert B in (s-D,s-D-1)
                assert abs(Rn-R)<=1 and R+Rn<=s+D
                assert B+2*R<=q+1
                if y in U:T+=B
                S["odd_incidence"]+=1
            assert T==s*(s+1)//2-sum((2*x)%q in U for x in U)
        else:
            U=set(X)
            assert all((x+q//2)%q not in X for x in X)
            for a in range(q//2):
                b=a+q//2
                if not U.isdisjoint((a,b)):continue
                counts=Counter(x%2 for x in U)
                U.add(min((a,b),key=lambda x:counts[x%2]))
            s0=sum((x%2)==0 for x in U); s1=len(U)-s0
            assert abs(s0-s1)<=1 and len(U)==q//2
            T=0
            for y in range(q):
                B=sum((2*y-x)%q in U for x in U)
                R=sum((2*x-y)%q in U for x in U)
                if y in U:T+=B
                assert R==(s0,s1)[y%2] and B+2*R<=q+1
                S["even_incidence"]+=1
            assert T==s0*s0+s1*s1
        if len(X)==(q+1)//2 and q%2==1 and q>=3:
            S['maximal_odd']+=1
            assert X==set(range((q+1)//2)) or X==set(range(0,q,2))
    return [q,opt]
def transition(j):
    return 7/(3**j*(6+F(2,9)**j))
def formula(j,lam):
    X=3**j*lam
    tau=F(2,9)**j
    return F(2,3)**j*(7+(1-tau)*X-7/(4*X))/(8-tau)
def calc(j,lam):
    X=3**j*lam
    tau=F(2,9)**j
    w=(7+2*X*(1-tau))/(8-tau)
    K=sum(F(9,2)**i for i in range(j))
    Z=[(w-1)/K*F(3,2)**i for i in range(j)]
    B=[F(1)]
    for z in Z:B.append((B[-1]+z)/3)
    assert 3**j*B[-1]==w and B[0]==1
    assert all(0<=z<=B[-1] for z in Z)
    assert all(2*y<=x<=3*y for x,y in zip(B,B[1:]))
    area=F(2**j,4)*B[-1]**2+sum(F(2**i,2)*z*z for i,z in enumerate(Z))
    p=2**j*B[-1]
    D=p-area/lam
    assert D==formula(j,lam) and D>0 and 1<=X<=F(7,2)
    if lam<1:
        if lam>=F(3,4):
            assert D>1-1/(4*lam)
        else:
            assert D*D>F(16,27)*lam
    S['rational_shapes']+=1
    return B,area,D
def mask_check(j,lam,l):
    B,area,D=calc(j,lam)
    def cuts(left,right,i):
        L=ceil(l*left);U=ceil(l*right)
        if i>j:
            return set(range(L,U)),max(0,U-L-1)**2//4
        x=left+B[i];y=right-B[i]
        A,m=cuts(left,x,i+1);C,n=cuts(y,right,i+1)
        M=ceil(l*x);W=ceil(l*y)
        # Start-middle on left then next on right, and the reverse in
        # coordinates measured from the right endpoint.
        h0=sum(max(0,2*r-W-L+1) for r in range(L,M))
        h1=sum(max(0,M+U-2-2*r+1) for r in range(W,U))
        assert not A&C
        S['interval_nodes']+=1
        return A|C,m+n+h0+h1
    X,formula_count=cuts(F(0),F(1),1)
    real=edge(X)
    assert real<=formula_count
    # The rounded lengths can differ by at most one. Near the endpoints
    # the bound need not give the exact answer.
    assert abs(F(real)-l*l*area) <= 8*(2**j)*l
    assert abs(len(X)-2**j*l*B[-1])<=2**j
    S["label_sizes"]+=len(X)
    S["label_triples"]+=real
    if real==formula_count:S["exact_split_counts"]+=1
    S["label_masks"]+=1
    # Tiny full product retaining actual high/low labels.
    if j<=2 and l<100:
        for q in (2*l-1,2*l):
            A={0,1,3,4}
            Y={q*a+b for a in A for b in X}
            assert len(Y)==len(A)*len(X)
            assert edge(Y)==len(A)*real
            S['full_products']+=1
def main():
    opt=[check_rectification(q) for q in range(1,22)]
    samples=[]
    for j in range(1,35):
        a,b=transition(j),transition(j-1)
        assert a<b
        assert formula(j,b)==formula(j-1,b)
        S["boundary_matches"]+=1
        if j<=5:samples.append([j,str(b),str(formula(j,b))])
        last=None
        for i in range(21):
            lam=a+(b-a)*i/20
            B,area,D=calc(j,lam)
            scaled=D**2/lam
            if last is not None:assert scaled<last
            last=scaled
            if j<=4 and i%4==0:
                for l in (37,94,625,2187):mask_check(j,lam,l)
    print(json.dumps({"scope":"Exact finite low columns and formulas. No assumption on the profile.",
                      "stats":dict(S),"score_opt_qm_minus_two_e":opt,
                      "thresholds_level_lambda_D":samples},indent=1,sort_keys=True))
if __name__=='__main__':main()

