"""Exact checks for the two finite constructions and the autocorrelation identity."""
from collections import Counter
from itertools import product
from json import dumps


def all_subsets(U):
    U = tuple(sorted(U))
    for mask in range(1 << len(U)):
        yield {x for i, x in enumerate(U) if mask >> i & 1}


def free(X):
    return not any(y > x and 2*y-x in X for x, y in product(X, repeat=2))


counts = Counter()
N = 8
for A in all_subsets(range(N)):
    if not free(A):
        continue
    counts['ambient'] += 1
    for B in all_subsets(A):
        counts['inclusions'] += 1
        S = {x+y for x, y in product(B, repeat=2)}
        for d in range(1, 5):
            pair = [x + d*(s > 0) for s in [-1, 1] for x in B
                    if 2*x+s*d not in S and 2*x+2*s*d not in S]
            counts['pairs'] += 1
            assert free(set(pair)) and len(set(pair)) == len(pair)
            assert set(pair) <= set(range(N+d))
            for p, q in [(1, 2), (2, 3), (1, 1), (3, 2), (2, 1)]:
                # Every residue decision changes only at a multiple of 1/(2q).
                # Midpoint quadrature is therefore exact.
                weight = 0
                for step in range(2*q*d):
                    b = 2*step+1  # scaled by 4q
                    Ys = []
                    for x in B:
                        start = 4*p*x+b
                        first = x + d*((start-4*q*x+4*q*d-1)//(4*q*d))
                        for y in (first, first+d):
                            v = 4*q*y-start
                            assert v >= 0
                            if v >= 4*p*d:
                                continue
                            sgn = 1 if v >= 2*p*d else -1
                            if 2*x + sgn*d not in S:
                                Ys.append(y)
                    Y = set(Ys)
                    assert free(Y) and len(Y) == len(Ys)
                    assert Y <= set(range((p*N+q-1)//q+3*d))
                    counts['scaled_lists'] += 1
                    weight += len(Y)
                errors = sum(2*x + s*d in S for x, s in product(B, (-1, 1)))
                assert weight == d*p*(2*len(B)-errors)
                counts['exact_averages'] += 1
        for H in (4, 7):
            for i in (0, 1):
                D = [d for d in range(1, H+1) if d % 2 == i]
                for s, l in product((-1, 1), (1, 2)):
                    marks = sum(2*x+s*l*d in S for x, d in product(A, D))
                    by_sum = 0
                    for z in S:
                        T = {x for x in A if (z-2*x) % l == 0
                             and s*(z-2*x)//l in D}
                        if T:
                            assert z % 2 == (l*i) % 2
                            assert max(T)-min(T) <= (H-1)*l//2
                            if l == 2:
                                assert {x % 2 for x in T} == {(z//2-i) % 2}
                        by_sum += len(T)
                    assert marks == by_sum
                    counts['parity_counts'] += 1

for T in all_subsets(range(N)):
    for H in (1, 2, 3, 5, 8):
        direct = sum(x+u-v in T for x, u, v in product(T, range(H), range(H)))
        corr = sum(sum(y+u in T for u in range(H))**2 for y in range(-H, N))
        assert direct == corr
        assert direct*(N+H) >= (H*len(T))**2
        counts['autocorrelations'] += 1

print(dumps(dict(counts), indent=2, sort_keys=True))
