"""Independent finite certificate. Only Python standard library and exact arithmetic.

Enumerates interval prefixes by incrementing the right endpoint, unlike the
saved checker. Exhausts all labelled 3-uniform simple hypergraphs on five
vertices and all their restrictions. These examples test finite inequalities.
They do not establish any asymptotic claim.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial as fac, comb, prod
from pathlib import Path
from collections import Counter
import json

if not __debug__:
    raise SystemExit("Assertions are required")

BASE = Path(__file__).resolve().parents[4]
COUNTS = Counter()


def falling(n, j):
    return fac(j)*comb(n, j)


def exp_upper(x):
    # 0 <= x <= 1. Sum to order 12, then bound all later ratios by x/14.
    assert 0 <= x <= 1
    return sum(x**j/fac(j) for j in range(13)) + x**13/fac(13)/(1-x/14)


def q_upper(c, k):
    # q >= q(c) whenever H(q)>log(c). Comparing via rational
    # upper bounds for exp((k-1)q/k) makes the test one-sided.
    lo, hi = Q(0), Q(1, k-1)
    for _ in range(14):
        q = (lo+hi)/2
        if (1+q)/c > exp_upper(Q(k-1, k)*q):
            hi = q
        else:
            lo = q
    return hi


def check_stopping(A, m_edges, k):
    """A is the ordered layer count. m_edges[m] minimizes induced edges at size m."""
    n = len(A)-1
    for g in sorted(set(map(Q, (1, Q(33, 32), Q(9, 8), Q(5, 4), Q(3, 2),
                                2, 3, 5, 8, 16, ((2*n-1).bit_length())**4)))):
        t = next(i for i in range(1, n+1) if A[i] <= (g*i)**i)
        F = (g+1)*t
        assert F > max(i for i, a in enumerate(A) if a)
        assert t <= -(-n // g)
        COUNTS["crossings"] += 1
        for m, e in enumerate(m_edges):
            assert F >= m+1-k*e*falling(t-1, k-1)/(g*t)**(k-1)
            COUNTS["linear"] += 1
            c = (m-t+1)/(g*t)
            if c > 1:
                q = q_upper(c, k)
                upper = c**k*q/(k*(1+q)**k)
                assert Q(e)/(g**k*t) > upper, (n,k,g,t,m,e,c,q)
                COUNTS["nonlinear"] += 1
                COUNTS["nonlinear_interior_upper"] += (q < Q(1,k-1))


def check_recurrence(A, m, e, k):
    assert A[0] == 1 and len(A) == m+1
    for i in range(m+1):
        loss = k*e*falling(i,k-1)*A[i-k+1] if i >= k-1 else 0
        actual = (m-i)*A[i] - (A[i+1] if i < m else 0)
        assert 0 <= actual <= loss
        COUNTS["recurrence"] += 1
        if actual and actual == loss:
            COUNTS["tight_positive_loss"] += 1


def all_hypergraphs():
    # Exhaust every restriction using combinations, not the recurrence.
    n, k = 5, 3
    possible = list(map(frozenset, combinations(range(n),k)))
    subsets = [frozenset(B) for m in range(n+1) for B in combinations(range(n),m)]
    for mask in range(1 << len(possible)):
        edges = [e for j,e in enumerate(possible) if 1 << j & mask]
        induced = {B: sum(e <= B for e in edges) for B in subsets}
        m_edges = [min(v for B,v in induced.items() if len(B)==m) for m in range(n+1)]
        for B in subsets:
            C = [0]*(len(B)+1)
            for S in subsets:
                if S <= B and not induced[S]:
                    C[len(S)] += 1
            A = [fac(i)*v for i,v in enumerate(C)]
            check_recurrence(A,len(B),induced[B],k)
            if len(B)==n:
                check_stopping(A,m_edges,k)
        COUNTS["labelled_hypergraphs"] += 1


def intervals(k, end=20):
    """Enumerate each subset of every prefix once. Track all edge counts and degrees."""
    layers = [[0]*(n+1) for n in range(end+1)]
    minima = [[1 << 50]*(n+1) for n in range(end+1)]
    sizes = [[-1]*(end+1) for _ in range(end+1)]
    witnesses = [None]*(end+1)
    in_set = [False]*(end+1)
    degrees = [0]*(end+1)
    def visit(n, m, e, d):
        if not e:
            layers[n][m] += 1
        if minima[n][m] > e:
            minima[n][m] = e
        if sizes[n][d] < m:
            sizes[n][d] = m
            if d == 1:
                witnesses[n] = [i for i,present in enumerate(in_set) if present]
        if n == end:
            return
        # Skip n+1, or add it and test only progressions ending there.
        visit(n+1,m,e,d)
        in_set[n+1] = True
        new_edges = []
        high = d
        for h in range(1,n//(k-1)+1):
            if all(in_set[n+1-j*h] for j in range(1,k)):
                new_edges.append(h)
                for j in range(k):
                    u = n+1-j*h
                    degrees[u] += 1
                    high = max(high,degrees[u])
        visit(n+1,m+1,e+len(new_edges),high)
        for h in new_edges:
            for j in range(k):
                degrees[n+1-j*h] -= 1
        in_set[n+1] = False
    visit(0,0,0,0)
    assert not any(in_set) and not any(degrees)
    saved = json.loads((BASE/"verification/results/OFFICIAL142_CUTOFFS_20261212.json").read_text())["runs"][str(k)]
    records = []
    for n in range(1,end+1):
        r = sizes[n][0]
        m1 = max(sizes[n][:2])
        if len(saved) >= n:
            assert r == saved[n-1]["r"]
            COUNTS["official_prefix_matches"] += 1
        if n == 16:
            assert (r,m1) == {3:(8,8),4:(10,11),5:(13,13)}[k]
        A = [a*fac(i) for i,a in enumerate(layers[n])]
        assert r == max(i for i,a in enumerate(A) if a)
        assert r == max(i for i,v in enumerate(minima[n]) if not v)
        assert minima[n][n] == sum(n-(k-1)*h for h in range(1,(n-1)//(k-1)+1))
        check_recurrence(A,n,minima[n][n],k)
        check_stopping(A,minima[n],k)
        records.append(dict(n=n, r=r, M1=m1, a=layers[n], minimum_edges=minima[n],
                            M1_witness=(witnesses[n] if m1 > r else None)))
    COUNTS["prefix_subsets"] += 2**(end+1)-2
    return records


def complete_examples():
    for k in range(2,8):
        for n in (7,11,14,22,31,44):
            A = [falling(n,i) if i < k else 0 for i in range(n+1)]
            check_recurrence(A,n,comb(n,k),k)
            check_stopping(A, [comb(i,k) for i in range(n+1)], k)


if __name__ == "__main__":
    all_hypergraphs()
    complete_examples()
    report = {str(k):intervals(k) for k in (3,4,5)}
    print(json.dumps({"totals": dict(COUNTS), "intervals":report},indent=2,sort_keys=True))
