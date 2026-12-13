"""Exact finite checks for small_sets.tex. Standard library, Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial
from pathlib import Path
import json

if not __debug__:
    raise SystemExit("Run without -O.")

ROOT = Path(__file__).resolve().parents[2]
CUTOFFS = ROOT / "verification/results/OFFICIAL142_CUTOFFS_20261212.json"


def masks(n, k):
    return [sum(1 << (x+i*d) for i in range(k))
            for d in range(1, n) for x in range(n-(k-1)*d)]


def count_layer(n, k, t):
    """Use tuple differences, independent of the bitmask enumerator."""
    total = 0
    for sites in combinations(range(n), t):
        occupied = set(sites)
        if not any(all(x+i*(y-x) in occupied for i in range(2, k))
                   for x, y in combinations(sites, 2)):
            total += 1
    return total


def estimate(n, k, g):
    """The exact stopping rule. Does not use the extrema or higher layers."""
    for t in range(1, (n+g-1)//g + 1):
        if factorial(t)*count_layer(n, k, t) <= (g*t)**t:
            return t, (g+1)*t
    raise AssertionError("No crossing")


def exhaustive(n, k):
    edges = masks(n, k)
    assert all(sum(e >> x & e >> y & 1 for e in edges) <= comb(k, 2)
               for x, y in combinations(range(n), 2))
    counts = [0]*(n+1)
    witnesses = {}
    for subset in range(1 << n):
        inside = [e for e in edges if e & subset == e]
        if not inside:
            counts[subset.bit_count()] += 1
            degree = 0
        else:
            degree = max(sum((e >> i) & 1 for e in inside) for i in range(n))
        if degree not in witnesses or subset.bit_count() > witnesses[degree].bit_count():
            witnesses[degree] = subset
    return counts, witnesses, edges


def check_samples(subset, edges, k):
    """Verify the deletion and double-counting argument for every sample size."""
    vertices = [1 << i for i in range(subset.bit_length()) if subset >> i & 1]
    m = len(vertices)
    inside = [e for e in edges if e & subset == e]
    free = []
    checked = 0
    for s in range(m+1):
        histogram = [0]*(len(inside)+1)
        for sites in combinations(vertices, s):
            sample = sum(sites)
            histogram[sum((e & sample) == e for e in inside)] += 1
        free.append(histogram[0])
        incidence = sum(i*c for i, c in enumerate(histogram))
        assert incidence == (len(inside)*comb(m-k, s-k) if s >= k else 0)
        for t in range(1, s+1):
            good = sum(histogram[:s-t+1])
            assert good <= free[t]*comb(m-t, s-t)
            assert (comb(m, s)-good)*(s-t+1) <= incidence
            checked += 1
    for p in (Q(1, 7), Q(1, 2), Q(3, 4)):
        chance = sum(c*p**t*(1-p)**(m-t) for t, c in enumerate(free))
        assert chance >= (1-p**k)**len(inside)
    return checked


def check_residues(subset, edges, n, k):
    """Test every modulus and each short-interval partition on the witness."""
    checked = 0
    for p in range(2, n+1):
        residue_edges = []
        for edge in edges:
            if edge & subset == edge:
                a, b = [i for i in range(n) if edge >> i & 1][:2]
                if (b-a) % p == 0:
                    residue_edges.append(edge)
        remaining = subset
        for e in residue_edges:
            remaining &= ~(e & -e)
        assert subset.bit_count()-remaining.bit_count() <= len(residue_edges)
        for v in range(p):
            part = sum(((remaining >> i) & 1) << (i//p) for i in range(v, n, p))
            assert all(e & part != e for e in masks((n+p-1)//p, k))
        for h in range(1, n+1):
            blocks = ((n+p-1)//p+h-1)//h
            assert blocks == (n+p*h-1)//(p*h)
            checked += 1
    return checked


def check_filters():
    # The modular labels in the dilatation lemma. Enumerate all possible
    # three consecutive labels on each finite grid and all their remainders.
    tested = 0
    for m in range(1, 13):
        for denominator in (2, 4, 6):
            cells = [(a, denominator*a+h)
                     for a in range(m) for h in range(denominator//2)]
            for (a, x), (b, y), (c, z) in product(cells, repeat=3):
                if (x+z-2*y) % (2*m*denominator) == 0:
                    assert a+c == 2*b
                    tested += 1
    return tested


def check_records():
    # All padded lists of k sets of size at most h on a small ground set.
    checked = 0
    for n, k, h in ((4, 3, 2), (5, 4, 1), (6, 3, 2)):
        levels = [v for v in range(1 << n) if v.bit_count() <= h]
        ways = [0]*(n+1)
        for records in product(levels, repeat=k):
            union = 0
            for v in records:
                union |= v
            ways[union.bit_count()] += 1
            checked += 1
        for u, count in enumerate(ways):
            assert count <= comb(n, u)*2**(k*u)
        for z in (Q(1, 17), Q(1, 2), Q(1), Q(2)):
            x = min(1, Q(h, n)/z)
            assert sum(c*z**u for u, c in enumerate(ways)) <= x**(-k*h)*(1+2**k*z*x)**n
    return checked


def check_moments(counts):
    # Genuine mixtures test the reweighting algebra. The general result
    # for truncated positive functionals needs the proof in section 9.
    tests = 0
    for q in (Q(1, 3), Q(2), Q(7, 2)):
        weights = [q**i * c for i, c in enumerate(counts)]
        norm = sum(weights)
        mean = sum(i*w for i, w in enumerate(weights))/norm
        prev = None
        for j in range(len(counts)):
            A = sum(weights)
            assert A <= factorial(j)*counts[j]*norm
            if not A:
                break
            mu = sum(i*w for i, w in enumerate(weights))/A
            assert mu >= mean
            if prev is not None:
                old_mu, variance = prev
                assert A*(mu-old_mu) == variance
            prev = mu, sum((i-mu)**2*w for i, w in enumerate(weights))
            weights = [(i-j)*w for i, w in enumerate(weights)]
            assert sum(weights) == (mu-j)*A
            tests += 1
    return tests


def main():
    data = json.loads(CUTOFFS.read_text())["runs"]
    report = {"moment_identities": 0, "layers": 0, "stopping_tests": 0, "intervals": 0,
              "sample_bounds": 0, "residue_partitions": 0, "degree_one": []}
    for k in (3, 4, 5):
        for n in range(1, 17):
            counts, witnesses, edges = exhaustive(n, k)
            r = witnesses[0].bit_count()
            assert r == data[str(k)][n-1]["r"]
            assert max(i for i, count in enumerate(counts) if count) == r
            report["intervals"] += 1
            report["moment_identities"] += check_moments(counts)
            for j, count in enumerate(counts):
                assert count == count_layer(n, k, j)
                report["layers"] += 1
            for g in (1, 2, 3, 5, 8, 16, ((2*n-1).bit_length())**4):
                t, f = estimate(n, k, g)
                assert r < f
                assert all(factorial(j)*counts[j] > (g*j)**j for j in range(1, t))
                assert factorial(t)*counts[t] <= (g*t)**t
                report["stopping_tests"] += 1
            for D in (1, 2, 4):
                B = max((v for d, v in witnesses.items() if d <= D), key=int.bit_count)
                report["sample_bounds"] += check_samples(B, edges, k)
                report["residue_partitions"] += check_residues(B, edges, n, k)
                if D == 1 and n == 16:
                    report["degree_one"].append(dict(k=k, n=n, r=r, M1=B.bit_count(),
                        sites=[i+1 for i in range(n) if B >> i & 1]))
    report["label_triples"] = check_filters()
    report["record_lists"] = check_records()
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
