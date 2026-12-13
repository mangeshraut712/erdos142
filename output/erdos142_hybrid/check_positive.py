"""Exact finite regressions for moments.tex. Only Python's standard library is needed."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import lcm
import json
import sys

if not __debug__:
    sys.exit("Run with assertions enabled, without -O.")

U = (-2, -1, 1, 2)
FOURIER = [v for v in product(U, repeat=4) if sum(v) == 0]
AP = sorted(set(permutations((1, 1, -2, 0))))


def subsets(s, d=None):
    for k in range(1 + (len(s) if d is None else min(d, len(s)))):
        yield from map(frozenset, combinations(sorted(s), k))


def triples(s):
    return sum(a+c == 2*b for a, b, c in combinations(sorted(s), 3))


def support():
    # For a fixed a != b scale coordinates to (0,1,c,d).
    # Any zero determinant in c,d must yield inconsistent equations.
    counts = Counter()
    for typ, pairs in (("ap_ap", combinations(AP, 2)), ("ap_wave", product(AP, FOURIER))):
        for x, y in pairs:
            if x[2]*y[3] != x[3]*y[2]:
                counts[typ + "_unique"] += 1
            else:
                assert any(x[1]*y[j] != x[j]*y[1] for j in (2, 3))
                counts[typ + "_impossible"] += 1
    assert len(AP) == 12 and len(FOURIER) <= 256
    return dict(counts, wave_terms=len(FOURIER))


def kernel(s):
    return sum(sum(u*x for u, x in zip(v, s)) == 0 for v in FOURIER)


def wave(a, b):
    return Counter((u+v, a*u+b*v) for u, v in product(U, repeat=2))


def moment_function(p):
    lam = p**5/(1-p)

    @cache
    def moment(s):
        if triples(s):
            return F(0)
        return p**len(s) + (lam*kernel(sorted(s)) if len(s) == 4 else 0)
    return moment


def local_law(sites, moment):
    # Boolean lattice inversion followed by an independent reconstruction.
    atoms = {s: moment(s) for s in subsets(sites)}
    for x in sites:
        for s in atoms:
            if x not in s:
                atoms[s] -= atoms[s | {x}]
    assert sum(atoms.values()) == 1
    for s, mass in atoms.items():
        assert mass >= 0 and (not triples(s) or mass == 0)
        assert sum(atoms[s | t] for t in subsets(sites - s)) == moment(s)
    return len(atoms)


def psd(sites, moment):
    # Fraction-free symmetric elimination, allowing zero rows in singular cases.
    rows = list(subsets(sites, 2))
    a = [[moment(s | t) for s in rows] for t in rows]
    scale = lcm(*(x.denominator for row in a for x in row))
    a = [[int(x*scale) for x in row] for row in a]
    rank, prev = 0, 1
    for i, row in enumerate(a):
        pivot = row[i]
        assert pivot >= 0
        if pivot == 0:
            assert not any(row[i:])
            continue
        rank += 1
        for j in range(i+1, len(a)):
            for k in range(i+1, len(a)):
                a[j][k], rem = divmod(pivot*a[j][k] - a[j][i]*row[k], prev)
                assert rem == 0
        prev = pivot
    return {"size": len(a), "rank": rank}


def check_block(sites, p):
    moment = moment_function(p)
    lam, v = p**5/(1-p), p*(1-p)
    bound = 6*p**3 + 198*p**4 + 4096*lam
    assert bound < v*v
    pairs = list(combinations(sorted(sites), 2))
    waves = {ab: wave(*ab) for ab in pairs}
    peak = F(0)
    for ab in pairs:
        a, b = ab
        assert waves[ab][1, 2*a-b] == waves[ab][1, 2*b-a] == waves[ab][2, a+b] == 1
        for k in sites:
            r = (a,b,k)
            centered = sum((-p)**(3-len(idx))*moment(frozenset(r[j] for j in idx))
                           for idx in subsets(range(3)))
            assert centered == -p**3*triples({a,b,k})
        total = F(0)
        for cd in pairs:
            r = ab+cd
            k = kernel(r)
            assert k == sum(m*waves[cd][t] for t, m in waves[ab].items())
            centered = sum((-p)**(4-len(idx))*moment(frozenset(r[j] for j in idx))
                           for idx in subsets(range(4)))
            t = triples(set(r))
            if ab == cd:
                want = v*v
            elif len(set(r)) == 3:
                want = -(1-2*p)*p**3*t
            else:
                want = (t-1)*p**4 if t else lam*k
            assert centered == want
            total += abs(centered - v*v*(ab == cd) - lam*k)
        assert total <= bound
        peak = max(peak, total)
    matrix = psd(sites, moment)
    assert matrix["size"] == matrix["rank"]
    return {"p": str(p), "sites": sorted(sites), "matrix": matrix, "pair_entries": len(pairs)**2,
            "peak_row_sum": str(peak), "atoms": local_law(sites, moment)}


def check_substitution():
    # A no-carry product. Each coordinate has repetitions. Add three masked sites.
    sites = frozenset(range(9))
    first, second = map(moment_function, (F(1,512), F(1,1024)))
    domain = {0,1,2,6,7,8}
    for a, b, c in combinations(sorted(domain), 3):
        if a+c == 2*b:
            coords = [tuple(f(x) for x in (a,b,c)) for f in (lambda x: x%6, lambda x: x//6)]
            assert all(x+z == 2*y for x,y,z in coords)
            assert any(x != z for x,y,z in coords)

    def sub(s):
        if not s <= domain:
            return F(0)
        return first(frozenset(x%6 for x in s))*second(frozenset(x//6 for x in s))
    return {"matrix": psd(sites, sub), "atoms": local_law(sites, sub)}


def geometry():
    old = {0}
    prev = 0
    for n in (4, 25, 151):
        assert n > 6*prev
        block = set(range(n+3*prev, 2*n+3*prev))
        assert not old & block
        assert triples(old | block) == triples(old) + triples(block)
        old |= block
        prev = n
    # An AP in the original, unshifted, two-block geometry.
    assert triples({4, 25, 46}) == 1
    # Verify the monomial encoding and the old variance obstruction.
    assert not triples({3**i for i in range(2**6)})
    p, m = F(1,512), 513
    assert m*p-(m*p)**2 < 0
    return {"block_lengths": [4, 25, 151], "code_sites": 64, "old_variance": str(m*p-(m*p)**2)}


def degree_three():
    p = F(1,512)
    lam = p**5/(1-p)
    moment = moment_function(p)
    a, b = frozenset((0,1,3,4)), frozenset((3,4))
    k = kernel(sorted(a))
    assert not triples(a) and k >= 1
    for j in range(9,41):
        assert moment(a | {j}) - p*moment(a) == -p*lam*k
        assert moment(b | {j}) == p**3
        assert (1-2*p)*moment(b | {j}) + p*p*moment(b) == p**3*(1-p)
        for t in range(9,41):
            if j != t:
                assert moment(b | {j,t}) - p**4 <= lam*kernel((3,4,j,t))
    # Check the symbolic size bound numerically without allocating the huge matrix.
    m = int(2*p**-7) + 1
    assert (m*p*lam*k)**2 > p**2*m*(p**3+256*lam)
    return {"four_site_kernel": k, "p": str(p), "tested_auxiliary_sites": 32,
            "symbolic_witness_auxiliary_sites": m}


if __name__ == "__main__":
    print(json.dumps({"support": support(), "geometry": geometry(), "substitution": check_substitution(),
                      "degree_three": degree_three(),
                      "blocks": [check_block(frozenset(s), p) for s, p in (
                          (range(10), F(1,512)), ((-5,-3,-1,0,1,3,4,7,9), F(1,1024)))],
                      "status": "PASS"}, sort_keys=True, indent=2))
