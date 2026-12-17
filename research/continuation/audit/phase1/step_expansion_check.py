#!/usr/bin/env python3
"""Finite edge-cut transfer checks for STEP_EXPANSION.tex."""
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
import json

def subset(Y,j):
    return map(frozenset,combinations(Y,j))

def check(Y,k,P,lam,c):
    n=len(Y)
    edges=[(frozenset(x+i*d for i in range(k)),d)
            for x in Y for d in range(1,P) if all(x+i*d in Y for i in range(k))]
    if not edges:return
    def cuts(S):
        return sum(bool(S & e) and bool(e-S) for e,d in edges)
    assert all(cuts(S)>=lam*len(S) for j in range(1,int(lam*n)+1) for S in subset(Y,j))
    c['cut_hypotheses']+=1
    for j in range(1,5):
        for B in subset(range(P),j):
            cost=sum(sum((x-d)%P not in B for x in B) for e,d in edges)
            good=[]
            for sign in (-1,1):
                parts=[Y & {(t-sign*x)%P for x in B} for t in range(P)]
                assert sum(map(len,parts))==n*j
                raw=sum(map(cuts,parts))
                g=sum(len(S) for S in parts if len(S)<=lam*n)
                assert lam*g<=raw<=2*(k-1)*cost
                c['translated_systems']+=1
                good.append(g)
            if max(good)*4>=n*j:
                assert 8*(k-1)*cost>=lam*n*j
                c['expansions']+=1
            if min(good)*4<n*j<=max(good)*4:c['orientation_needed']+=1
            if good[0]!=good[1]:c['different_orientations']+=1

if __name__=='__main__':
    count=Counter()
    for P in (13,16,17):
        check(frozenset(range(5)),3,P,F(1,4),count)
        check(frozenset((0,1,2,4,6)),3,P,F(2,5),count)
        check(frozenset(range(6)),4,P,F(2,5),count)
    print(json.dumps(dict(status="passed",**count),indent=2))

