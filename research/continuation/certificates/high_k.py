#!/usr/bin/env python3
"""Independent finite checks for the growing-k calculation. Python ≥3.10."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from math import comb, factorial
from itertools import combinations
from random import Random
import json

checks = Counter()


def subsets(s):
    ordered = sorted(s)
    for i in range(len(ordered)+1):
        yield from map(frozenset, combinations(ordered, i))


def inverse_switch(vertices, edges):
    # Work backwards, from independent Y with one blocked vertex.
    k = max(map(len, edges), default=2)
    pair_bound = max([sum(i in e and j in e for e in edges)
                      for i,j in combinations(vertices,2)] + [1])
    free = [x for x in subsets(vertices) if all(not e <= x for e in edges)]
    direct = set()
    recovered = set()
    mass = defaultdict(int)
    blocked = defaultdict(int)
    singleton = defaultdict(int)
    energy = defaultdict(int)
    block_size = defaultdict(int)
    for y in free:
        # Definition by membership of H\Y, minimizing under all strict subsets.
        fragments = {e-y for e in edges if not any(f-y < e-y for f in edges)}
        u = {v for v in vertices if all(not e <= (y | {v}) for e in edges)}
        assert y <= u
        assert len(vertices)-len(u) == sum(len(f)==1 for f in fragments)
        assert sum(e <= u for e in edges) <= pair_bound*sum(len(f)>=2 for f in fragments)
        for f in fragments:
            direct.add((y,f))
        for v in vertices-u:
            # Choose the largest edge finishing at v and try every deletion.
            e = max((e for e in edges if e <= (y|{v})), key=lambda e:(len(e), sorted(e)))
            assert v in e
            count = Counter()
            for j in subsets(e-{v}):
                x = y-j
                f = j|{v}
                if min(f)!=v or any(d-x < f for d in edges):
                    continue
                assert e-x == f and x in free
                assert (x,f) not in recovered
                recovered.add((x,f))
                count[len(f)] += 1
            for l,c in count.items():
                assert c <= comb(k-1,l-1)
                checks['inverse_fiber'] += 1
        for a,b in [(1,11),(2,3),(1,1),(11,2)]:
            w=a**len(y)*b**(len(vertices)-len(y))
            mass[a,b]+=w
            singleton[a,b]+=len(y)*w
            block_size[a,b]+=len(u)*w
            energy[a,b]+=w*sum(e<=u for e in edges)
            blocked[a,b]+=w*len(fragments)
        checks['independent_sets']+=1
    assert direct == recovered
    checks['inverse_switch_pairs']+=len(direct)
    for (a,b),z in mass.items():
        assert singleton[a,b]*(a+b)==a*block_size[a,b]
        assert blocked[a,b]*a**(k-1) <= (a+b)**(k-1)*(len(vertices)*z-block_size[a,b])
        assert energy[a,b] <= pair_bound*blocked[a,b]
        checks['exact_derivatives']+=1


def progression_sets(v,k):
    return {frozenset(x+t*(y-x) for t in range(k)) for x in v for y in v
            if x<y and all(x+t*(y-x) in v for t in range(2,k))}


def coefficient_check(v,k):
    edges = progression_sets(v,k)
    n=len(v)
    degmin={}
    sets=Counter()
    for b in subsets(v):
        degree=Counter()
        for e in edges:
            if e<=b:
                degree.update(e)
        d=max(degree.values(),default=0)
        j=len(b)
        if d==0:
            sets[j]+=1
        degmin[j]=min(degmin.get(j,d),d)
    r=max(sets)
    h=k-1
    prev=n
    for j in range(1,r+1):
        m=max(l for l in range(1,n+1) if degmin[l]*j**h<=l**h)
        assert r<=m<=prev and m==max(l for l in range(1,n+1) if degmin[l]*j**h<=m**h)
        if n<k:
            assert m==n and sets[j]==comb(n,j)
        if j>=2:
            assert (factorial(j)*sets[j])**(j-1)<=(factorial(j-1)*sets[j-1])**j
        prev=m
        checks['m_fixed_point']+=1
        checks['coefficient_'+('large' if sets[j]>comb(m,j) else 'small' if sets[j]<comb(m,j) else 'equal')]+=1
        for t in range(j+1,m+1):
            # Double-count lower bound, using exact induced degrees without thinning.
            edge_mean=F(m*degmin[m],k)*F(t,m)**k
            bad=edge_mean/(t-j+1)
            assert F(sets[j]*comb(t,j),comb(m,j))>=1-bad
            checks['double_count']+=1
    for a,b in [(1,20),(1,3),(1,1),(7,2)]:
        z=sum(sets[i]*a**i*b**(n-i) for i in range(n+1))
        m=max(l for l in range(n+1) if degmin[l]*a**h <= (a+b)**h)
        assert z**k >= (a+b)**(h*m)*b**(n*k-h*m)
        checks['pressure_lower']+=1
    checks['arithmetic_inputs']+=1


def verify_series():
    for r in (1,2,4,8):
        nu=F(1,2**r)
        for a in range(1,22):
            u=F(a,21)
            for j in range(1,101):
                diff=u**j*(1/(j-nu)-F(1,j))
                assert diff==u**j*nu/(j*(j-nu))<=u*nu/(1-nu)/j**2
                checks['integral_series_terms']+=1


def run():
    # All 4-site hypergraphs with edges of size >=2.
    vertices = frozenset(range(4))
    candidates = [e for e in subsets(vertices) if len(e)>=2]
    for mask in range(1<<len(candidates)):
        inverse_switch(vertices, [e for i,e in enumerate(candidates) if (mask>>i)&1])
        checks['all_four_site_systems']+=1
    rng=Random(142041)
    for n in (5,7,9):
        v=frozenset(range(n))
        es=[e for e in subsets(v) if 2<=len(e)<=6]
        for _ in range(30):
            inverse_switch(v,rng.sample(es, rng.randrange(len(es)//5+1)))
            checks['larger_systems']+=1
    for v in subsets(frozenset(range(10))):
        if not v:
            continue
        for k in range(3,9):
            coefficient_check(v,k)
    for v in [frozenset(range(14)), frozenset([0,2,5,6,8,11,12,14,24,27,30,33,36]),
              frozenset(i*i for i in range(13))]:
        for k in range(3,15):
            coefficient_check(v,k)
    verify_series()
    return {'scope': 'exact finite components, no limiting estimates certified',
            'tests':dict(checks)}


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))

