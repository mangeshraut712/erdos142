#!/usr/bin/env python3
"""Exact checks for polynomial comparison, affine thinning, and short-list recovery.
All arithmetic is integer or rational. Small numerical scales test finite identities.
They do not assert that an asymptotic error is small at the tested lengths.
"""
from itertools import combinations, product
from fractions import Fraction as F
from collections import Counter
from math import prod, comb
from random import Random
import json

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

stats = Counter()
rng = Random(142_20261214)

def sets(n):
    for mask in range(1<<n):
        yield frozenset(i for i in range(n) if mask>>i&1)

def aps(n,k):
    return tuple(frozenset(a+j*d for j in range(k)) for a in range(n)
                 for d in range(1,1+(n-1-a)//(k-1)))

def eval_masses(A, z):
    return sum(prod(z[i] for i in e) for e in A)

def determinant_tests():
    # Costs are clearing-denominator multiples, not floating point values.
    n = 5
    all_edges = tuple(combinations(range(n), 3))
    subsets = tuple(sets(n))
    bits = [sum(1<<i for i,e in enumerate(all_edges) if set(e)<=v) for v in subsets]
    vectors = []
    for entries in product(range(3),repeat=n):
        s, q = sum(entries), sum(x*(2-x) for x in entries)
        assert 2*s >= q
        vectors.append((s,q,tuple(prod(entries[i] for i in e) for e in all_edges)))
    for mask in range(1<<len(all_edges)):
        ind = max(len(v) for v,b in zip(subsets,bits) if not b&mask)
        chosen = tuple(i for i in range(len(all_edges)) if mask>>i&1)
        for s,q,p in vectors:
            e = sum(p[i] for i in chosen)
            # m=s/2, slack=q/4, P=e/8.
            assert 4*s-e <= 8*ind
            stats["alterations"]+=1
            if e>2*q or not s:
                continue
            # t = 1 + 3q/(8s), G=16. Check feasibility after rescaling.
            a,b = 8*s+3*q, 8*s
            assert b<=a<=2*b
            # t^3*e/8 <= 16*t*(s/2-t*(2s-q)/4)
            assert a*a*e <= 32*b*(2*b*s-a*(2*s-q))
            # 3*(t*m-alpha) <= 7*(t*m-m)
            assert 3*(a*s-2*b*ind) <= 7*(a*s-b*s)
            stats["scaled_feasible"]+=1
        stats["graphs_on_five_sites"]+=1

def cap_tests():
    for n in range(4,11):
        for k in range(3,min(n,6)+1):
            E = aps(n,k)
            degree=[]
            for B in sets(n):
                ee=[e for e in E if e<=B]
                d=max((sum(x in e for e in ee) for x in B),default=0)
                degree.append((d,len(B)))
            M=[max(size for d,size in degree if d<=D) for D in range(len(E)+1)]
            for _ in range(96):
                z=[F(rng.randrange(11),8) for _ in range(n)]
                s=sum(z); q=sum(t*(1-t) for t in z)
                P=eval_masses(E,z)
                ps=[min(1,2*t) for t in z]
                assert sum(ps)>=s+q
                assert eval_masses(E,ps)<=2**k*P
                if q>0:
                    G=P/q if P else F(1,4)
                    D=int(2**k*G)
                    assert s<=M[min(D,len(E))]
                    stats["degree_caps"]+=1
                for G in (F(1,12),F(1,2),F(1),F(9)):
                    R=sum(t*t for t in z)+P/G
                    a=min(F(1), s/R) if R else F(0)
                    y=[a*t for t in z]
                    assert eval_masses(E,y)<=G*sum(t*(1-t) for t in y)
                    assert sum(y)<=M[min(int(2**k*G),len(E))]
                    stats["rescaled_candidates"]+=1
            # Exercise the nontrivial terminal deletion cost for every small set.
            for B in sets(n):
                ee=[e for e in E if e<=B]
                for D in range(max(1,min(3,len(ee)+1))):
                    edges=ee[:]
                    kept=set(B)
                    while edges:
                        counts=Counter(i for e in edges for i in e)
                        x=max(counts, key=lambda i:(counts[i],i))
                        if counts[x]<=D: break
                        edges=[e for e in edges if x not in e]
                        kept.remove(x)
                    assert (len(B)-len(kept))*(D+1)<=len(ee)-len(edges)
                    assert len(kept)<=M[D]
                    stats["degree_deletions"]+=1

def simplex_tests():
    for k in range(3,10):
        h=k-1
        for m in range(2,11):
            units=[(2*h+1)**i for i in range(m)]
            corners={h*x for x in units}
            expected={tuple((h-j)*x+j*y for j in range(k)) for x,y in combinations(units,2)}
            V={x for e in expected for x in e}
            assert len(V)==m+comb(m,2)*(k-2)
            seen=set()
            for x,y in combinations(sorted(V),2):
                if (y-x)%h:
                    continue
                E=tuple(x+i*((y-x)//h) for i in range(k))
                if all(t in V for t in E):
                    seen.add(E)
            assert seen==expected
            assert all(e[0] in corners and e[-1] in corners for e in seen)
            assert len({x for e in seen for x in e[1:-1]})==(k-2)*len(seen)
            if len(V)<=15:
                rank=max(len(S) for S in sets(len(V))
                         if all(not set(e)<={sorted(V)[i] for i in S} for e in seen))
                assert rank==len(V)-m+1
                stats["simplex_ranks"]+=1
            stats["simplex_segments"]+=len(seen)
            stats["simplex_hypergraphs"]+=1

def sampling_tests():
    for k in range(3,6):
        for n in range(k,10):
            E=aps(n,k)
            for _ in range(3):
                z=[F(rng.randrange(0,9),8) for _ in range(n)]
                rho=F(2,3); g=2; h=k-1; G=g**h
                probs=[t*rho for t in z]
                counts=[Counter() for _ in range(n)]
                noedge=F(0)
                for T in sets(n):
                    prob=prod(probs[i] if i in T else 1-probs[i] for i in range(n))
                    if not any(e<=T for e in E):
                        noedge+=prob
                    for x in range(n):
                        y=sum(1 for e in E if x in e and (e-{x})<=T)
                        counts[x][y]+=prob
                    stats["sampling_outcomes"]+=1
                assert noedge >= prod(1-prod(probs[i] for i in e) for e in E)
                stats["harris_tests"]+=1
                for x in range(n):
                    b=sum((prod(z[i] for i in e-{x}) for e in E if x in e),F(0))/G
                    L=(g*rho)**h
                    assert sum(counts[x].values())==1
                    assert sum(t*q for t,q in counts[x].items())==b*L
                    var=sum((t/L-b)**2*q for t,q in counts[x].items())
                    assert var<=(1+h*comb(k,2))*b/L
                    stats["link_variances"]+=1
                # Direct enumeration of the rational score candidates at a small grid.
                best=F(0)
                for T in sets(n):
                    if len(T)>(n+1)//2: continue
                    for lam4 in (8,4*k-1,4*k):
                        w=[]
                        for x in range(n):
                            t=sum(x in e and (e-{x})<=T for e in E)
                            w.append(max(F(0),(F(lam4,4)-t/L)/2))
                        R=sum(t*t for t in w)+eval_masses(E,w)/G
                        a=min(F(1),sum(w)/R) if R else F(0)
                        y=[a*t for t in w]
                        assert eval_masses(E,y)<=G*sum(t*(1-t) for t in y)
                        best=max(best,sum(y))
                        stats["score_trials"]+=1
                assert 0<best<=n

def affine_tests():
    # Finite field analogues of the circle marginal, label, and forbidden-cell checks.
    P=101
    for k in range(3,9):
        intervals=range(3)
        D=set()
        for i,j in combinations(range(k),2):
            for s in range(k):
                if s in (i,j): continue
                D.update(((j-s)*x+(s-i)*y)*pow(j-i,-1,P)%P
                         for x in intervals for y in intervals)
        tables={(i,j):Counter() for i,j in combinations(range(k),2)}
        for a,b in product(range(P),repeat=2):
            values=[(a*i+b)%P for i in range(k)]
            if sum(x in intervals for x in values)>=2:
                assert all(x in D for x in values)
                stats["forbidden_cell_events"]+=1
            for i,j in tables:
                tables[i,j][values[i],values[j]]+=1
        assert all(len(T)==P*P and max(T.values())==1 for T in tables.values())
        stats["affine_pair_images"]+=sum(len(T) for T in tables.values())
        # Use 2 distinct labels. All valid triples of selected positions coincide.
        n=3; labels={0,2}
        for i,j,l in combinations(range(k),3):
            for x,y,z in product(labels,repeat=3):
                for u,v,w in product((0,1,2),repeat=3):
                    d=6*k
                    error=(l-j)*u+(j-i)*w-(l-i)*v
                    lin=(l-j)*x+(j-i)*z-(l-i)*y
                    assert abs(error)<d
                    if (d*lin+error)%(2*k*n*d)==0:
                        assert lin==0 and x==y==z
                    stats["three_position_labels"]+=1

def main():
    determinant_tests()
    cap_tests()
    simplex_tests()
    sampling_tests()
    affine_tests()
    print(json.dumps(dict(stats),sort_keys=True,indent=2))
if __name__=="__main__": main()
