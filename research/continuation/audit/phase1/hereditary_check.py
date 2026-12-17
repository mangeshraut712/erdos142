#!/usr/bin/env python3
"""Eligible greedy coupling, rank average, and lifting checks for HEREDITARY.tex."""
from fractions import Fraction as F
from math import prod
from collections import defaultdict,Counter
from random import Random
from shannon_check import den,exponent,entropy_power
import json

def greed(p,G,Q,c):
    n=len(p);z=den(p)
    R=p.copy()
    coupling=defaultdict(F)
    P=1;rank=prod((j+1)**exponent(u,z) for j,u in enumerate(sorted(p,reverse=True)))
    cost=F(1);bound=1
    while any(R):
        S=[j for j,q in enumerate(R) if q]
        a=[(i,j,(i-j)%n) for i in S for j in S if (i-j)%n in G]
        C={d for i,j,d in a}
        i,j,d=min(a,key=lambda t:(Q[t[2]],t))
        w=min(R[i],R[j])
        coupling[i,j]+=w;R[i]-=w
        count=exponent(w,z)
        if i!=j:
            coupling[j,i]+=w;R[j]-=w
            count*=2
        assert Q[d]==Q[(-d)%n]
        assert Q[d]*len(C)<=1
        P*=len(S)**count
        bound*=len(C)**count
        cost/=Q[d]**count
        c["greedy_steps"]+=1
    assert P>=rank and cost>=bound
    assert entropy_power(p,z)>=rank
    for i,q in enumerate(p):
        assert sum(w for (a,b),w in coupling.items() if a==i)==q
        assert sum(w for (a,b),w in coupling.items() if b==i)==q
    assert all((i-j)%n in G and w>0 for (i,j),w in coupling.items())
    c["eligible_laws"]+=1
    return coupling

def cases(c):
    rng=Random(194)
    for n in range(2,17):
        for _ in range(50):
            p=[rng.randrange(5) for _ in range(n)]
            p[0]+=1
            p=[F(w,sum(p)) for w in p]
            G={0}
            for d in range(1,n):
                if rng.randint(0,1):G.update((d,(-d)%n))
            W=[int(j in G)*rng.randrange(1,8) for j in range(n)]
            Q=[F(W[j]+W[-j],2*sum(W)) for j in range(n)]
            greed(p,G,Q,c)

def lifts(c):
    rng=Random(195)
    for n in range(2,8):
        for _ in range(12):
            weights=[rng.randrange(3) for _ in range(n)]
            weights[0]+=1
            q=[F(w,sum(weights)) for w in weights]
            p=q.copy()
            law={(i,(i,)):w for i,w in enumerate(p) if w}
            signs=[1]
            for r in range(1,4):
                W=[rng.randrange(1,8) for _ in range(n)]
                Q=[F(W[j]+W[-j],2*sum(W)) for j in range(n)]
                pair=greed(p,set(range(n)),Q,c)
                # Lift by sampling independently from each child conditional on its output.
                conditional=defaultdict(list)
                for (a,x),w in law.items():
                    conditional[a].append((x,w/p[a]))
                new=defaultdict(F)
                for (a,b),w in pair.items():
                    for x,u in conditional[a]:
                        for y,v in conditional[b]:
                            new[(a-b)%n,x+y]+=w*u*v
                law=new;signs=signs+[-x for x in signs]
                p=[F(0)]*n;rows=[[F(0)]*n for s in signs]
                assert sum(signs)==0
                for (a,x),w in law.items():
                    assert a==sum(v*s for s,v in zip(signs,x))%n
                    p[a]+=w
                    for row,j in zip(rows,x):row[j]+=w
                    c["lifted_atoms"]+=1
                assert sum(p)==1 and all(row==q for row in rows)
                c["lifted_rows"]+=len(rows)
                c["compatible_lifts"]+=1

if __name__=="__main__":
    c=Counter()
    cases(c);lifts(c)
    print(json.dumps(dict(status="passed",**c),indent=2))
