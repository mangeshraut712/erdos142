"""Exact finite diagnostics for shift.tex. No asymptotic conclusion uses these tests."""
from collections import Counter
from itertools import product
import json
import sys

if not __debug__:
    sys.exit("Assertions must be enabled.")


def subsets(values):
    values = sorted(values)
    for mask in range(1 << len(values)):
        yield {x for i, x in enumerate(values) if mask & (1 << i)}


def scaled_variance(q, R, S):
    counts = Counter((r + s) % q for r in R for s in S)
    return q * sum(v * v for v in counts.values()) - (len(R) * len(S)) ** 2


def check_variance():
    total = 0
    for q in (3, 5, 7):
        for R, S in product(subsets(range(q)), repeat=2):
            r, s = len(R), len(S)
            lhs = sum(scaled_variance(q, R, {(u * x) % q for x in S})
                      for u in range(1, q))
            rhs = (q - 1) * (q * r * s - (r * s) ** 2) + q * r * (r - 1) * s * (s - 1)
            assert 0 <= lhs == rhs <= q * (q - 1) * r * s
            total += 1
    return total


def free(values, q=None):
    for x in values:
        for z in values:
            if x == z:
                continue
            end = 2 * z - x
            if (end if q is None else end % q) in values:
                return False
    return True


def remove_conflicts(edges, edge):
    x, z, y = edge
    return [(r, s, u) for r, s, u in edges if r != x and s != z and u != y]


def greedy(edges):
    result = []
    while edges:
        result.append(edges[0])
        edges = remove_conflicts(edges, edges[0])
    return result


def maximum(edges):
    if not edges:
        return []
    with_first = [edges[0]] + maximum(remove_conflicts(edges, edges[0]))
    without = maximum(edges[1:])
    return max(with_first, without, key=len)


def check_example():
    # This finite test needs a free seed, with no claim of optimality.
    q, N, H, n = 131, 64, 64, 8
    D = 2 * H
    F = {a + 3 * b + 9 * c + 27 * d for a, b, c, d in product(range(2), repeat=4)}
    X = {x for x in F if x < 2 * n}
    Z0 = F
    Z = {z for z in Z0 if z < n}
    Y = {x + 18 for x in F}
    Ycut = {y for y in Y if 2 * n <= y < N + 2 * n}
    M, s = len(F), len(Z)
    assert 2 * N < q < 4 * N and s * q >= n * M
    assert free(F, q) and free(Y, q)
    assert scaled_variance(q, X, {-2 * z % q for z in Z0}) <= q * M * M
    assert (scaled_variance(q, X, Y) + scaled_variance(q, {-2 * z % q for z in Z}, Y)
            <= 2 * q * M * M)
    A = F | {D + z for z in Z} | {2 * D + y for y in Ycut}
    assert max(A) < 6 * H and free(A)
    assert not free(A | {2 * D})  # 0, D, 2D without the lower cutoff on Y.
    sizes = Counter()
    cases = pairs = lifts = 0
    for j in range(4 * n, N + 1):
        edges = sorted((x, z, y) for x in X for z in Z for y in Y
                       if (x + y - 2 * z - j) % q == 0)
        assert edges == sorted((x, z, y) for x in X for z in Z for y in Ycut
                               if x + y - 2 * z == j)
        lifts += len(edges)
        family = maximum(edges)
        assert len(family) >= 3
        sizes[len(family)] += 1
        for i in range(4 * n, j + 1):
            C = {x for x in A if x < i} | {j + x for x in A}
            sources = set()
            for x, z, y in family:
                src = {x, D + z, 2 * D + y}
                assert len(src) == 3 and src <= A and src.isdisjoint(sources)
                sources.update(src)
                mid, end = j + D + z, j + 2 * D + y
                assert x < i <= j < mid and {x, mid, end} <= C
                assert mid - x == end - mid >= H
            pairs += 1
        for P in subsets(X):
            if not P:
                continue
            sub = [edge for edge in edges if edge[0] in P]
            m, e = len(P), len(sub)
            for order in (sub, sub[::-1]):
                selected = greedy(order)
                h = len(selected)
                assert all(any(any(a == b for a, b in zip(edge, other))
                               for other in selected) for edge in sub)
                # (7), the degree upper bound and (8) with radicals removed.
                assert max(0, m * s * M - q * e) ** 2 <= 2 * m * M * M * q * q
                assert max(0, q * e - 3 * h * M * M) ** 2 <= 18 * h * M * M * q * q
                assert max(0, m * s - 3 * h * M) ** 2 <= 32 * q * q * M
                cases += 1
    return dict(free_sites=len(A), modulus=q, shifts=sum(sizes.values()),
                maximal_checks=cases, integer_lifts=lifts, cut_shift_pairs=pairs,
                largest_matching_histogram=dict(sizes))


def check_all_prefix_sites():
    # A separate finite witness for the conclusion of Section 5.
    # Cycle through all translations three times instead of sampling.
    q, H, n, N = 131, 64, 8, 64
    F = {a + 3 * b + 9 * c + 27 * d for a, b, c, d in product(range(2), repeat=4)}
    Z = {z for z in F if z < n}
    K = 3 * q
    digits = (K - 1).bit_length()
    L = 3 ** digits
    offsets = [sum(((r >> d) & 1) * 3 ** d for d in range(digits)) for r in range(K)]
    assert len(set(offsets)) == K and max(offsets) < L and free(offsets)
    blocks = []
    A = F.copy()
    for r, ell in enumerate(offsets):
        T = 24 * L * H + 6 * H * ell
        Y = {(y + r) % q for y in F}
        Ycut = {y for y in Y if 2 * n <= y < N + 2 * n}
        blocks.append((T, Ycut))
        A.update(T + z for z in Z)
        A.update(2 * T + y for y in Ycut)
    assert max(A) < 60 * L * H and free(A)
    assert {x for x in A if x < H} == F
    covered, deleted, smallest = 0, 0, 10**9
    cap = (2 * len(F)**2) // q
    for j in range(N + 1):
        choices = {x: [] for x in sorted(F) if x <= j - 2 * n}
        for T, Ycut in blocks:
            edges = [(x, z, j - x + 2 * z) for x in choices for z in sorted(Z)
                     if j - x + 2 * z in Ycut]
            centers = Counter(z for x, z, y in edges)
            ends = Counter(y for x, z, y in edges)
            for x, z, y in edges:
                if max(centers[z], ends[y]) <= cap:
                    choices[x].append((T + z, 2 * T + y))
                else:
                    deleted += 1
        used = set()
        for x, pairs in choices.items():
            smallest = min(smallest, len(pairs))
            assert len(pairs) >= 16 * cap
            z, y = next((z, y) for z, y in pairs if {z, y}.isdisjoint(used))
            assert x < H < z < y and {x, z, y} <= A
            assert j + z - x == y - z >= H
            used.update((z, y))
            covered += 1
        assert len(used) == 2 * len(choices)
    return dict(free_sites=len(A), block_pairs=K, right_degree_cap=cap,
                smallest_left_degree=smallest, deleted_edges=deleted,
                eligible_site_shift_assignments=covered)


if __name__ == "__main__":
    print(json.dumps(dict(status="PASS", variance_pairs=check_variance(),
                          example=check_example(),
                          full_prefix=check_all_prefix_sites()), sort_keys=True, indent=2))
