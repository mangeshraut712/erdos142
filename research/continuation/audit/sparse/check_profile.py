#!/usr/bin/env python3
"""Exact arithmetic reproducibility checks for the profile and linear score method."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import prod
from collections import Counter
import json


def layer_counts():
    I=(0,1,2,5,6,7)
    unweighted=[sum((2*j-i+r)%15 in I for i in I for j in I) for r in (-1,0,1)]
    total=unweighted[0]+2*unweighted[1]+unweighted[2]
    assert total==42
    beta=F(15*total,4*6**3)
    assert beta==F(35,48)
    assert 8*beta==F(35,6)
    assert F(85)-9*F(35,6)>0
    assert (F(85)-9*F(35,6))**2 < 1105
    R=F(71,40)
    assert (R-1)**2>F(3,5)
    bounds=[R**3,2*R*F(41,25),2*(R*F(17,10)-F(13,108)*F(256,225)**2),2*(R**2-F(13,108)*F(49,30)**2)]
    assert all(t<F(35,6) for t in bounds)
    grid=[F(i,48) for i in range(61)]
    events=[]
    for z in grid:
        p=z*(2-z) if z<=1 else F(1)
        m=min(p,2*(1-p)/3)
        low,high=p-m,p+m*F(3,2)
        assert 0<=low<=high<=1
        assert F(3,5)*low+F(2,5)*high==p
        assert p>=z*(2-z) and p<=2*z
        events.append((z,p,m))
    cnt=0
    for edge in combinations_with_replacement(events,3):
        joint=prod(y for x,y,t in edge)-F(13,48)*prod(t for x,y,t in edge)
        assert 0<=joint<=F(35,6)*prod(x for x,y,t in edge)
        cnt+=1
    return dict(layer_counts=unweighted,triple_weight=total,beta=str(beta),interpolation_bounds=[str(t) for t in bounds],triple_grid_checks=cnt)


def linear_checks():
    totals=Counter()
    n=5
    sites=range(n)
    for k in (3,4,5):
        all_edges=[sum(2**i for i in e) for e in combinations(sites,k)]
        for mask in range(2**len(all_edges)):
            edges=tuple(e for j,e in enumerate(all_edges) if mask>>j&1)
            subsets=list(range(1<<n))
            count={s:sum(e&s==e for e in edges) for s in subsets}
            degree={s:max([count[s]-count[s&~(1<<i)] for i in sites]) for s in subsets}
            alpha=max(s.bit_count() for s in subsets if count[s]==0)
            for G in [F(1,2),F(1),F(2),F(4),F(13,5)]:
                maxdeg=max(s.bit_count() for s in subsets if degree[s]<=G)
                score={s:s.bit_count()-count[s]/G for s in subsets}
                best=max(subsets,key=lambda s:(score[s],-s.bit_count()))
                C=score[best]
                assert F(k-1,k)*maxdeg<=C<=maxdeg and alpha<=C
                assert degree[best]<G
                lam=C/best.bit_count()
                assert count[best]*lam**k <= G*best.bit_count()*lam*(1-lam)
                totals["linear_score_graph_tests"]+=1
    return dict(totals)


def grid_checks():
    counts=0
    # f(y)=e^{-t}, t=log b, y=b^h log b.  Rational lower bounds for
    # log b bound the negative slope term from below in magnitude.
    for k in (3,4,5,8):
        h=k-1
        for L in range(2,22):
            for j in range(L*L+1):
                E=F(L,L+1)**j
                v=F(j,L+1)
                a=E*(1+k*v)/(1+h*v)
                b=E**k/(1+h*v)
                c=a/b
                assert c>=1
                if c>L:
                    continue
                for i in range(0,37):
                    y=F(i+12,12)
                    t=(y-1)/(y+1)
                    # The lower bound on log must be fine enough at
                    # equality, handled exactly for j=i=0.
                    low=2*sum(t**(2*s+1)/F(2*s+1) for s in range(32))
                    assert a-b*y**h*low<=1/y
                    counts+=1
    return dict(supporting_line_checks=counts)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    result=layer_counts()
    result.update(linear_checks())
    result.update(grid_checks())
    print(json.dumps(result,indent=2,sort_keys=True))

