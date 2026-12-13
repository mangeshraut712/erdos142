#!/usr/bin/env python3
"""Exact checks for the three-set interleaving and projection argument."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import ceil, gcd, prod
import json


def extremizers(k, n):
    rows = [sum(1 << (i+j*d) for j in range(k))
            for d in range(1, n) for i in range(n-(k-1)*d)]
    for size in range(n, 0, -1):
        sets = []
        for a in combinations(range(n), size):
            mask = sum(1 << x for x in a)
            if all(mask & row != row for row in rows):
                sets.append(frozenset(a))
        if sets:
            return sets


def shifts(bound):
    for a, b in product(range(-bound, bound+1), repeat=2):
        if (a-b) % 3:
            yield a, b, -a-b


def progressions(sites, k):
    for first, second in combinations(sorted(sites), 2):
        d = second-first
        row = tuple(first+i*d for i in range(k))
        if all(t in sites for t in row):
            yield d, row


def check_family(entries, counts):
    if not entries:
        return
    weights = Counter(entries)
    P = max(weights.values())
    use = Counter(v for row in entries for v in row)
    U = max(use.values())
    assert U >= P
    D = ceil(U/P)
    size = len(entries[0])
    selected = []
    degree = Counter()
    for row in weights:
        if max(degree[v] for v in row) == D:
            continue
        selected.append(row)
        degree.update(row)
    assert max(degree.values()) <= D
    assert len(entries) <= (size+1)*P*len(selected)
    colors = []
    for row in selected:
        for vertices in colors:
            if vertices.isdisjoint(row):
                vertices.update(row)
                break
        else:
            colors.append(set(row))
    assert len(colors) <= size*D
    counts["thinned_families"] += 1
    counts["distinct_lists_after_thinning"] += len(selected)


def check_lifts(sets, k, bound, counts):
    m = max(map(len, sets))
    projected = defaultdict(set)
    every_third = defaultdict(set)
    families = defaultdict(list)
    for u in shifts(bound):
        assert len(set(t % 3 for t in u)) == 3 and not sum(u)
        source = {3*x+u[i]: (x, i) for i in range(3) for x in sets[i]}
        assert len(source) == sum(map(len, sets))
        rows = list(progressions(source, k))
        used = set()
        for D, row in rows:
            a, label = zip(*(source[v] for v in row))
            assert D % 3 and all(label[i] == label[i % 3] for i in range(k))
            assert len(set(label[1:-1])) == min(k-2, 3)
            for h in range(1, k-1):
                assert a[h-1]+a[h+1]-2*a[h] == u[label[h]]
            counts["lifted_progressions"] += 1
            if k >= 4:
                assert a[3]-a[0] == D
                for s, t in combinations(range(k), 2):
                    if a[s] == a[t]:
                        assert label[s] != label[t]
                        assert abs(u[label[t]]-u[label[s]]) == (t-s)*D
                        counts["repeat_certificates"] += 1
            elif len(set(a)) < 3:
                assert (u[label[1]] == 0 or
                        any(abs(u[label[1]]) in (abs(x-y), 2*abs(x-y))
                            for x, y in combinations(a, 2)))
            if k >= 7 and sets[0] == sets[1] == sets[2]:
                ap = a[::3]
                assert len(ap) == (k+2)//3 and gcd(D, 3) == 1
                assert all(y-x == D for x, y in zip(ap, ap[1:]))
                every_third[ap].add(u)
            if k >= 5 and len(set(a)) == k:
                for i, j, l in permutations(range(3)):
                    margin = 2 if k >= 7 else 1
                    h = next(t for t in range(margin, k-margin) if label[t] == i)
                    sign = 1 if label[h-1] == j else -1
                    x, y, z = a[h-sign], a[h+sign], a[h]
                    step = 3*(z-x)+u[i]-u[j]
                    assert step == sign*D
                    assert x+y-2*z == u[i]
                    after = 0 <= h+2*sign < k
                    before = 0 <= h-2*sign < k
                    assert after or before
                    if after:
                        assert x+step == a[h+2*sign] and x+step in sets[j]
                    if before:
                        assert y-step == a[h-2*sign] and y-step in sets[l]
                    if k >= 7:
                        assert after and before
                    projected[i, j, l, u[i], x, y, z].add(u)
                    counts["mixed_projections"] += 1
            if set(a).isdisjoint(used):
                used.update(a)
                if k >= 7 and sets[0] == sets[1] == sets[2]:
                    families["third"].append(a[::3])
                if len(set(a)) == k and k >= 5:
                    i, j, l = 0, 1, 2
                    h = label[1:-1].index(i)+1
                    sign = 1 if label[h-1] == j else -1
                    families[i, u[i]].append((a[h-sign], a[h+sign], a[h]))
        kept = {y for y, (x, _) in source.items() if x not in used}
        assert not list(progressions(kept, k))
        counts["maximal_deletions"] += 1
    for (i, j, l, t, x, y, z), choices in projected.items():
        assert len(choices) <= 2*m
        if k >= 7:
            assert len(choices) <= sum(2*z+t-b in sets[l] for b in sets[j])
            counts["sum_multiplicity_bounds"] += 1
    for ap, choices in every_third.items():
        assert len(choices) <= 6*m*m
        counts["ordinary_multiplicity_bounds"] += 1
    for entries in families.values():
        check_family(entries, counts)


def check_residues(counts):
    for T in range(1, 6):
        offsets = range(-T, T+1)
        for a, b, c in permutations(range(3)):
            allowed = [[x for x in offsets if x % 3 == r] for r in (a, b, c)]
            families = [[s for j in range(len(E)+1) for s in combinations(E, j)]
                        for E in allowed]
            for S in product(*families):
                if not any(sum(row) == 0 for row in product(*S)):
                    assert 3*sum(map(len, S)) <= 4*T+6
                    counts["zero_sum_free_triples"] += 1
        for x in offsets:
            collisions = Counter()
            for y in offsets:
                if (x-y) % 3:
                    z = -x-y
                    collisions.update({abs(x-y), abs(y-z), abs(z-x)})
            assert max(collisions.values(), default=0) <= 6
            counts["fixed_shift_bounds"] += 1


def prime_rows(p, k, shifts, sets):
    sites = {p*x+t: (x, i) for i, t in shifts.items() for x in sets[i]}
    assert len(sites) == sum(map(len, sets.values()))
    last = max(sites)
    used = set()
    for start in sorted(sites):
        for D in range(1, (last-start)//(k-1)+1):
            row = [start+i*D for i in range(k)]
            if not all(t in sites for t in row):
                continue
            assert D % p
            originals, labels = zip(*(sites[t] for t in row))
            fresh = not used.intersection(originals)
            if fresh:
                used.update(originals)
            yield D, originals, labels, fresh


def check_opposite(p, k, T, inputs, counts):
    A, B, C = inputs
    m = max(map(len, inputs))
    h = (p-1)//2
    L, M = (h, m) if k <= 2*p else (h+1, 1)
    U = T**h
    cap = 2*(p-1)*M
    sets = {i: A if not i else B if i > 0 else C for i in range(-h, h+1)}
    W = Counter(x+y for x in B for y in C)
    for u in range(-T, T+1):
        choices = defaultdict(set)
        selected = defaultdict(list)
        for vec in product(range(T), repeat=h):
            shifts = {0: 0}
            for i in range(1, h+1):
                shifts[i] = p*vec[i-1]+i
                shifts[-i] = -p*u-shifts[i]
            for D, a, label, fresh in prime_rows(p, k, shifts, sets):
                t = next(t for t in range(L, k-L) if label[t] == 0)
                z = a[t]
                pairs = []
                for j in range(1, L+1):
                    assert label[t-j] == -label[t+j]
                    s = 1 if label[t+j] > 0 else -1
                    x, y = a[t+s*j], a[t-s*j]
                    assert x in B and y in C and x+y == 2*z+u
                    pairs.append((x, y))
                    if j <= h:
                        assert shifts[label[t+s*j]] == p*(z-x)+s*j*D
                if L == h+1:
                    assert abs(pairs[h][0]-pairs[h-1][0]) == D
                else:
                    left = t-h-1 if t > h else t-h
                    assert a[left+p]-a[left] == D
                choices[z, tuple(pairs)].add(vec)
                counts["prime_ordered_lists"] += 1
                if fresh:
                    selected[z].append(set(pairs))
        assert all(len(vectors) <= cap for vectors in choices.values())
        F = sum(map(len, selected.values()))
        assert F <= sum(min(U, cap*W[2*z+u]**L) for z in A)
        for z in selected:
            remaining = selected[z]
            assert len(remaining) <= U
            while remaining:
                degrees = Counter(pair for row in remaining for pair in row)
                assert len(remaining) <= cap * len(degrees)**L
                pair = min(degrees, key=degrees.get)
                assert degrees[pair]**L <= L**L*cap*U**(L-1)
                remaining = [row for row in remaining if pair not in row]
                counts["greedy_pair_assignments"] += 1
        counts["opposite_shift_bounds"] += 1


def check_independent(p, k, T, A, counts):
    assert k >= 2*p+1 and A and not list(progressions(A, k))
    n = max(A)+1
    lengths = [(k-j+p-1)//p for j in range(p)]
    projected_counts = Counter()
    keys = set()
    removed = 0
    for vec in product(range(T), repeat=p-1):
        shifts = {0: 0, **{i: p*vec[i-1]+i for i in range(1, p)}}
        sets = {i: A for i in range(p)}
        first_sites = set()
        for D, a, label, _ in prime_rows(p, k, shifts, sets):
            projected = a[::p]
            assert len(projected) == lengths[0]
            assert all(y-x == D for x, y in zip(projected, projected[1:]))
            b = [j*D-p*a[j] for j in range(p)]
            y = -min(b)
            assert y == p*a[0]+shifts[label[0]] and max(b)+y < p*T
            assert {(b[j]+y) % p: b[j]+y for j in range(p)} == shifts
            key = (D, a[:p])
            assert key not in keys
            keys.add(key)
            projected_counts[D, projected[0]] += 1
            first_sites.add(y)
            counts["independent_prime_projections"] += 1
        host = {p*x+w for w in shifts.values() for x in A}
        assert min(host) >= 0 and max(host) < p*(n+T-1)
        kept = host-first_sites
        assert len(kept) == p*len(A)-len(first_sites)
        assert not any(all(y+i*d in kept for i in range(1, k))
                       for y in kept for d in range(1, (max(host)-y)//(k-1)+1))
        removed += len(first_sites)
        counts["first_site_deletions_checked"] += 1

    # Enumerate the right hand side independently by starts in A.
    Q = len(keys)
    assert removed <= Q
    local = len(extremizers(k, 2*T)[0])
    caps = [min(local, len(A)*(k-l)//(k-1)) for l in lengths[1:]]
    P = 0
    for D in range(1, n):
        if D % p == 0:
            continue
        starts = [[x for x in A if all(x+i*D in A for i in range(1, l))]
                  for l in lengths]
        P += len(starts[0])
        for x0 in starts[0]:
            options = [[x for x in starts[j] if abs(p*(x-x0)-j*D) < p*T]
                       for j in range(1, p)]
            assert all(len(s) <= c for s, c in zip(options, caps))
            exact = 0
            for suffix in product(*options):
                x = (x0,)+suffix
                b = [j*D-p*x[j] for j in range(p)]
                if max(b)-min(b) >= p*T:
                    counts["outside_joint_range"] += 1
                    continue
                keys.remove((D, x))
                exact += 1
            assert exact == projected_counts[D, x0] <= prod(caps)
            counts["local_projection_bounds"] += 1
    assert not keys and Q <= P*prod(caps)
    assert P == sum(gcd(D, p) == 1 for D, row in progressions(A, lengths[0]))
    counts["exact_projection_identities"] += 1


def check_primes(counts):
    for p in (3, 5, 7):
        for k in range(2*p-1, 2*p+3):
            n = k+2
            # Every nonconstant k-term progression here is a consecutive run.
            # Removing one site in [2,k) meets all of them.
            inputs = tuple(frozenset(range(n))-{i} for i in (2, k//2, k-1))
            check_opposite(p, k, 3, inputs, counts)
            if k == 2*p+1:
                check_independent(p, k, 3 if p < 7 else 2, inputs[0], counts)
    for k, T in ((7, 1), (7, 4), (8, 5), (10, 3)):
        check_independent(3, k, T, extremizers(k, k+5)[0], counts)


def main():
    counts = Counter()
    check_residues(counts)
    check_primes(counts)
    for k in range(3, 10):
        for n in (10, 13):
            sets = extremizers(k, n)
            for inputs in ((sets[0],)*3,
                           (sets[0], sets[len(sets)//2], sets[-1])):
                check_lifts(inputs, k, 4, counts)
    assert min(counts.values()) > 0
    print(json.dumps({"status": "ok", **counts}, sort_keys=True))


if __name__ == "__main__":
    main()
