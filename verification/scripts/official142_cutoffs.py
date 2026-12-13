"""Validate the finite cutoff witnesses and independently enumerate short intervals."""
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "verification/results/OFFICIAL142_CUTOFFS_20261212.json"


def edges(k, n, d):
    return [
        sum(1 << (x + j * step) for j in range(k))
        for step in range(1, d + 1)
        for x in range(n - (k - 1) * step)
    ]


def independent_extrema(k, n):
    """For every subset find its shortest forbidden step and update its size record."""
    full = (n - 1) // (k - 1)
    first_step = [full + 1] * (1 << n)
    # An edge is present exactly in its supersets. Propagate minima on the subset lattice.
    for d in range(1, full + 1):
        for x in range(n - (k - 1) * d):
            e = sum(1 << (x + j * d) for j in range(k))
            first_step[e] = min(first_step[e], d)
    for i in range(n):
        for mask in range(1 << n):
            if mask & (1 << i):
                first_step[mask] = min(first_step[mask], first_step[mask ^ (1 << i)])
    largest = [0] * (full + 1)
    for mask, first in enumerate(first_step):
        for d in range(first):
            largest[d] = max(largest[d], mask.bit_count())
    return largest


def packing_checks():
    # Left/right endpoints are real half-open interval bounds. Meeting
    # inequality at the right endpoint is safe even after any dilation.
    packs = [
        [(0, 2), (4, 6), (15, 24)],
        [(0, 2), (5, 8), (16, 24)],
        [(0, 4), (14, 24)],
        [(0, 8), (16, 24)],
    ]
    from collections import Counter
    weights = Counter()
    tests = 0
    for pack, multiplicity in zip(packs, [1, 1, 3, 1]):
        for i, (a, b) in enumerate(pack):
            weights[b-a] += multiplicity
            for c, d in pack[:i]:
                for u, v in pack:
                    assert 2*v <= a+c or b+d <= 2*u
                    tests += 1
    assert weights == Counter({2: 3, 10: 3, 9: 1, 3: 1, 8: 3, 4: 3})
    return tests


def repair_checks():
    # Enumerate every allowed set and all its submasks via subset-max DP.
    checked = repeated_blocks = 0
    for k in (3, 4, 5):
        extrema = [0]
        short_max = {}
        for n in range(1, 13):
            full = (n-1)//(k-1)
            all_edges = edges(k, n, full)
            keep = [0]*(1 << n)
            for mask in range(1, 1 << n):
                if any(mask & edge == edge for edge in all_edges):
                    keep[mask] = max(keep[mask ^ (1 << i)] for i in range(n) if mask & (1 << i))
                else:
                    keep[mask] = mask.bit_count()
            extrema.append(keep[-1])
            short_max[n] = independent_extrema(k, n)
            for d in range(full+1):
                forbidden = edges(k, n, d)
                loss = max(mask.bit_count()-keep[mask] for mask in range(1 << n)
                           if not any(mask & e == e for e in forbidden))
                for m in range(1, n-d+1):
                    blocks = n // (m+d)
                    population = short_max[m][min(d, (m-1)//(k-1))]
                    assert loss >= population * (blocks-extrema[blocks])
                    repeated_blocks += 1
                w = max(0, n-(k-1)*(d+1))
                assert loss >= extrema[(w+k-1)//k]
                if 2*w <= d+2:
                    assert loss == extrema[w]
                    checked += 1
    return {"exact_last_difference": checked, "repeated_blocks": repeated_blocks}


def marginal_checks():
    from fractions import Fraction
    from math import comb

    checked = 0
    for k in range(3, 10):
        for t in (5*k, 5*k+1, 12*k):
            a = Fraction(1, t-k+2)
            mass = [
                a**s * sum((-a)**i * comb(t-s, i) for i in range(k-s))
                for s in range(k)
            ]
            assert min(mass) == 0
            for j in range(k):
                assert sum(comb(t-j, s-j)*mass[s] for s in range(j, k)) == a**j
                checked += 1
    return checked


def inspect(path=DATA):
    data = json.loads(path.read_text())
    total = small = nodes = 0
    for k in (3, 4, 5):
        rows = data["runs"][str(k)]
        counts = [0] + [row["r"] for row in rows]
        for n in range(1, len(rows)//2+1):
            assert 6*counts[2*n] >= 7*counts[n]
            assert (k-1)*counts[2*n] >= (2*k-5)*counts[n]
        previous = 0
        for n, row in enumerate(rows, 1):
            assert (row["k"], row["n"]) == (k, n)
            d, size = row["D"], row["r"]
            full = (n - 1) // (k - 1)
            assert 0 <= d <= full and previous <= size <= previous + 1
            previous = size
            for field, target, cutoff in [
                ("extremizer", size, full), ("obstruction", size + 1, d - 1)
            ]:
                chosen = row[field]
                if cutoff < 0:
                    assert chosen == []
                    continue
                assert len(set(chosen)) == len(chosen) == target
                assert all(0 <= x < n for x in chosen)
                mask = sum(1 << x for x in chosen)
                assert all(mask & edge != edge for edge in edges(k, n, cutoff))
                if field == "obstruction":
                    assert any(mask & edge == edge for edge in edges(k, n, d))
            if n <= 16:
                largest = independent_extrema(k, n)
                assert (largest[-1], largest.index(largest[-1])) == (size, d)
                small += 1
            assert row["nodes"] >= 1
            nodes += row["nodes"]
            total += 1
    return {"exact_repair_checks": repair_checks(), "local_marginals": marginal_checks(), "real_packing_tests": packing_checks(), "interval_records": total, "independent_subset_enumerations": small,
            "reported_search_nodes": nodes}


if __name__ == "__main__":
    print(json.dumps(inspect(), indent=2))
