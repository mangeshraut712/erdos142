"""Small exact tests for the deterministic parts of the affine partition proof."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
import json
import math

stats = Counter()
def push(law, coefficient, H, P):
    out = Counter()
    for m, count in law.items():
        for i in range(1,H+1):
            mr = m*(coefficient**i)
            if P:
                mr %= P
            assert mr
            out[mr] += count
    return out

def box(P, k, forms, H):
    law = Counter({1:1})
    factors = []
    for a,b in forms:
        row = [(b-i*a)%P if P else b-i*a for i in range(k)]
        if 0 in row: continue
        factors.append(row)
        for x in row:
            law = push(law,x,H,P)
    size = H**(k*len(factors))
    assert sum(law.values())==size
    stats['boxes'] += 1
    stats['product_collisions'] += size-len(law)
    for row in factors:
        for c,d in product(row, repeat=2):
            other = Counter()
            for m,p in law.items():
                key = (m*d*pow(c,-1,P))%P if P else F(m*d,c)
                other[key] += p
            d1=sum(abs(other[m]-law[m]) for m in set(law)|set(other))
            # Coupling by shifting one or two exponents.
            assert H*d1<=4*size
            assert 2*sum((law-other).values())==d1
            stats['frequency_ratios'] += 1
    return law

def single_trial(P,Y,A):
    # Sum over the multiplier and use exact character orthogonality.
    for m,m2 in [(1,2),(5,1),(P-1,1)]:
        assert m!=m2
        for pair in [False,True]:
            diffs = Counter((m*x-m2*z)%P for x in Y for z in (Y if pair else (x,)))
            for d in range(1,A):
                assert sum(count for u,count in diffs.items() if (d*u)%P==0)==diffs[0]
                stats['orthogonality_tests'] += 1
            double = sum(count for u,count in diffs.items()
                         for i,j in product(range(1,A+1),repeat=2)
                         if ((i-j)*u)%P==0)
            n = sum(diffs.values())
            assert double==n*A+A*(A-1)*diffs[0]
            assert diffs[0]*len(Y) <= n
            stats['gram_tests'] += 1
    # Pigeonhole the multipliers, allowing repeated multipliers in the
    # product list only once.
    for row in [(1,3,5),(1,2,2),(7,7),(P-1,4)]:
        for r in [2,3,5]:
            boxes=Counter(tuple((a*q%P)*r//P for a in row) for q in range(P))
            good=[q for q in range(P) if all(min(q*a%P,(-q*a)%P)*r<P for a in row)]
            assert len(good)>=max(boxes.values())
            assert len(good)*r**len(set(row))>=P
            stats['boxes_of_phases'] += 1

for p in [0,5,7,11,31,101]:
    for H in [2,3,5]:
        for k in [3,4]:
            for forms in [[(0,1)],[(1,-1)],[(1,1),(2,3)],[(1,-1),(-1,-5)]]:
                box(p,k,forms,H)
            for a,b in product(range(-2,3),repeat=2):
                if a==b==0: continue
                for x,d in product(range(-2,4),range(1,4)):
                    for i,j in combinations(range(k),2):
                        s=(b-a*i)*(x+j*d)-(b-a*j)*(x+i*d)
                        assert s==(j-i)*(a*x+b*d)
                        if p and (b-a*i)%p and (b-a*j)%p:
                            inv = pow(b-a*i,-1,p)
                            for f in (-1,1,3):
                                g=f*(b-a*j)*inv
                                assert (f*(x+j*d)-g*(x+i*d)-f*inv*s)%p==0
                                stats['field_alignments'] += 1
                        stats['affine_identities'] += 1
    if p:
        for y in [{0},{0,1,3},set(range(0,p,2))]:
            single_trial(p,sorted(y),min(7,p-1))

# Real frequencies first, then round, including phases crossing an endpoint.
def dist(x):
    return abs(x-round(x))
for a,b in [(F(2,7),F(-8,9)),(F(-2,3),F(4,5)),(F(6,5),F(1,8))]:
    for i,j in combinations(range(5),2):
        c,d = b-a*i, b-a*j
        for m,M in product([F(1,7),F(-2,5),F(2,3)],[1,41,130,178,7890]):
            f=M*m
            g=f*d/c
            p,q=round(f),round(g)
            for u,v in product([F(0),F(1,7),F(4,5),F(11,13)],repeat=2):
                s=f*(j-i)*(a*u+b*v)/c
                error=(p*(u+j*v)-q*(u+i*v))-s
                assert abs(error)<=5*(abs(f-p)+abs(g-q))
                assert dist(p*((u+j*v)%1)-q*((u+i*v)%1)-s)<=abs(error)
                stats['real_rounding_tests'] += 1

# Coarsen an ordered list of small parts.
for bound in range(1,6):
    for lengths in product(range(1,bound+1),repeat=6):
        sz=[0]
        for t in lengths:
            if sz[-1]+t>bound: sz.append(0)
            sz[-1]+=t
        assert all(x+y>bound for x,y in zip(sz,sz[1:]))
        assert len(sz)*bound<=2*sum(sz)+bound
        stats['greedy_partitions']+=1
print(json.dumps(stats,sort_keys=True,indent=2))
