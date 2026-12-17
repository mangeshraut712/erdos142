#!/usr/bin/env python3
"""Exact polynomial-budget, scale, and candidate-list checks, private 2026-12-14."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb, prod
import json

def power(u, d):
    return tuple(v**d for v in u)

def poly(z, edges):
    return sum((prod(z[i] for i in e) for e in edges), F(0))

def all_graphs(n, k):
    available = tuple(combinations(range(n), k))
    for mask in range(2**len(available)):
        yield tuple(e for i, e in enumerate(available) if mask >> i & 1)

def rescale_checks(totals):
    grid = [F(i, 3) for i in range(5)]
    for n, k in [(4, 3), (5, 4), (5, 5)]:
        for u in combinations_with_replacement(grid, n):
            for d in (1, 2, 7):
                z = power(u, d)
                mass = sum(z)
                root_cost = sum(v*w for v,w in zip(z, u))
                q = d*(mass-root_cost)
                for edges in all_graphs(n,k):
                    edge = poly(z,edges)
                    for G in (F(1,2), F(1), F(2**(k-1))):
                        cost = root_cost + edge/(d*G)
                        assert (cost <= mass) == (edge <= q*G)
                        root_scale = min(1, mass/cost) if cost else F(0)
                        scaled_u = tuple(root_scale*x for x in u)
                        scaled_z = power(scaled_u, d)
                        assert sum(scaled_z) == mass*root_scale**d
                        assert poly(scaled_z, edges) <= G*d*sum(x*(1-y) for x,y in zip(scaled_z, scaled_u))
                        assert sum(scaled_z) <= n
                        totals["rational_score_rescalings"] += 1
                    if d == 1 and max(u) <= 1 and mass and edge <= q:
                        G = 2**(k-1)
                        t = 1+(1-F(1,G))*q/mass
                        new = tuple(t*x for x in z)
                        assert poly(new, edges) <= G*sum(x*(1-x) for x in new)
                        totals["sharp_quadratic_comparisons"] += 1

def convex_checks(totals):
    for h in range(1, 17):
        for G in (2**h, 2**h+1, 10**h):
            for i in range(201):
                slope=1-F(1,G)
                u=F(i,200)
                assert (1+slope*u)**h <= G*(1-slope+slope*u)
                totals["endpoint_convexity_checks"] += 1
    for d in range(1,24):
        for i in range(41):
            r=F(i,20)
            # Compare at z=r^{d(d+1)}, making both roots rational.
            assert d*(1-r**(d+1)) <= (d+1)*(1-r**d)
            totals["adjacent_budget_checks"] += 1

def link_checks(totals):
    for n in range(1,9):
        for k in range(3,6):
            g=3
            G=g**(k-1)
            rho=F(1,5)
            edges=tuple(tuple(i+j*step for j in range(k))
                        for i in range(n) for step in range(1,n)
                        if i+(k-1)*step < n)
            for d in (1,3):
                u=tuple(F((7*i+2)%5,4) for i in range(n))
                z=power(u,d)
                for x in range(n):
                    links=tuple(tuple(y for y in e if y!=x) for e in edges if x in e)
                    b=poly(z,links)/G
                    moment=F(0)
                    square=F(0)
                    for mask in range(1<<n):
                        prob=prod((rho*z[i] if mask>>i&1 else 1-rho*z[i]) for i in range(n))
                        count=sum(all(mask>>i&1 for i in link) for link in links)
                        val=count/(rho*g)**(k-1)
                        moment+=prob*val
                        square+=prob*val**2
                    assert moment == b
                    assert square-b*b <= (1+(k-1)*comb(k,2))*b/(rho*g)**(k-1)
                    totals["sampled_link_first_and_second_moments"] += 1

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    totals=Counter()
    convex_checks(totals)
    rescale_checks(totals)
    link_checks(totals)
    print(json.dumps(dict(totals),indent=2,sort_keys=True))

