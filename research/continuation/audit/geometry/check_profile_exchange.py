"""Exhaustive small score optima and independent cut/assignment tests."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb
import json
from random import Random

rng = Random(941133)
checks = Counter()


def edges(S, k):
    return {tuple(a+i*(b-a) for i in range(k))
            for a, b in combinations(sorted(S), 2)
            if all(a+i*(b-a) in S for i in range(2, k))}


def powers(S):
    S = sorted(S)
    for n in range(len(S)+1):
        yield from map(frozenset, combinations(S, n))


def is_ap(E):
    return len(E) == len(set(E)) and len({b-a for a, b in zip(sorted(E), sorted(E)[1:])}) == 1


def candidates(B, k, d, N):
    P = {x for x in B if 0 <= x+d < N and x+d not in B}
    C = defaultdict(set)
    for F in combinations(sorted(B), k):
        if is_ap(F):
            continue
        for S in powers(P & set(F)):
            if is_ap([x+d if x in S else x for x in F]):
                for x in S:
                    C[x].add(F)
    return P, C


def exact_score(n, k):
    I = frozenset(range(n))
    ap = edges(I, k)
    bits = [sum(1 << x for x in E) for E in ap]
    best = {}
    for M in range(1 << n):
        m = M.bit_count()
        count = sum(M & A == A for A in bits)
        checks["score_masks"] += 1
        if m not in best or count < best[m][0]:
            best[m] = (count, [M])
        elif count == best[m][0] and len(best[m][1]) < 40:
            best[m][1].append(M)
    for t in [Fraction(1), Fraction(5,4), Fraction(3,2), Fraction(2), Fraction(7,2), Fraction(5)]:
        value = max(m*t - e for m, (e, _) in best.items())
        choices = [(m, M) for m, (e, masks) in best.items() if m*t-e == value and e
                   for M in masks]
        if choices:
            for _, M in rng.sample(choices, min(len(choices), 2)):
                B = frozenset(x for x in I if M >> x & 1)
                assert len(B)*t - len(edges(B, k)) == value
                checks["maximizers"] += 1
                yield t, B


def all_admissible(B, k, d):
    return {X for X in combinations(sorted(B), k) if not is_ap(X)
            and any(is_ap([x+d*e for x, e in zip(X, bits)])
                    for bits in product([0,1], repeat=k))}


def choose(B, E, d, n):
    options = []
    for x in E:
        for h in [d, -d]:
            if 0 <= x+h < n:
                F = tuple(sorted(x+h if v == x else v for v in E))
                if not is_ap(F) and len(set(F)) == len(F):
                    options.append((x, h, F))
    assert options
    checks["endpoint_choices"] += 1
    external = [a for a in options if a[0]+a[1] not in B]
    return rng.choice(external if external else options)


def test_exchange(B, E0, d, n, k, t, assigns):
    P, C = candidates(B, k, d, n)
    m = Counter(x for x, h, F in assigns.values() if h == d and x+h not in B)
    if not m:
        return []
    assert all(x in P and C[x] for x in m)
    systems = powers(m) if len(m) <= 5 else [frozenset(m)] + [frozenset(x for x in m if rng.randrange(2)) for _ in range(24)]
    for U in systems:
        if not U:
            continue
        union = set().union(*(C[x] for x in U))
        demand = sum(m[x] for x in U)
        whole = len(B) <= 7 and len(m) <= 3
        cuts = list(powers(B)) if whole else [frozenset(), frozenset(U)] + [
            frozenset(x for x in B if rng.randrange(4) == 0) for _ in range(4)]
        for W in cuts:
            clear = {F for F in union if W.isdisjoint(F)}
            assert demand <= 2**k*len(clear)+(2**k+1)*t*len(W)
            checks["weighted_cuts"] += 1
            if len(U) <= 3 and (not W or rng.randrange(7) == 0):
                outcomes = 0
                earned = 0
                marked = {E for E, (x, h, _) in assigns.items()
                          if h == d and x in U and W.isdisjoint(E)}
                assert len(marked) >= demand-t*len(W)
                for A in powers(U-W):
                    Y = {x+d if x in A else x: x for x in B-W}
                    assert len(Y) == len(B)-len(W)
                    new = {tuple(sorted(Y[v] for v in E)) for E in edges(Y, k)}
                    assert new-E0 <= clear
                    assert len(new) >= len(E0)-t*len(W)
                    earned += len(marked-new)
                    outcomes += 1
                    checks["simultaneous_moves"] += 1
                assert earned*2**k >= len(marked)*outcomes
    for _ in range(5):
        w = {v: rng.randrange(12) for v in B}
        z = {F: rng.randrange(14) for x in m for F in C[x]}
        a = {x: min(max([z[F]]+[w[v] for v in F]) for F in C[x]) for x in m}
        total = sum(m[x]*a[x] for x in m)
        direct = sum(m[x]*min(z[F]+sum(w[v] for v in F) for F in C[x]) for x in m)
        assert direct <= (k+1)*total
        assert total <= (2**k+1)*t*sum(w.values()) + 2**k*sum(z.values())
        checks["integer_duals"] += 1
    used = Counter()
    site = Counter()
    result = []
    for x in m:
        for _ in range(m[x]):
            F = min(C[x], key=lambda F: (used[F], sum(site[v] for v in F), F))
            result.append(F)
            site.update(F)
            used[F] += 1
            checks["outside_assignments"] += 1
    assert max(used.values()) <= (k+1)*(2**k+2)
    assert max(site.values()) <= (k+1)*((2**k+1)*t+2)
    return result


def verify():
    for k, n in product([3,4,5], [7,9,11,13,15]):
        for t, B in exact_score(n,k):
            E0 = edges(B,k)
            assert max(sum(x in E for E in E0) for x in B) <= t
            joint = Counter()
            for d in range(1,n//(k+1)+1):
                assigned = {E: choose(B,E,d,n) for E in sorted(E0)}
                inside = [F for x,h,F in assigned.values() if x+h in B]
                checks["inside_assignments"] += len(inside)
                result = inside[:]
                for h in [d,-d]:
                    result.extend(test_exchange(B,E0,h,n,k,t,assigned))
                A = all_admissible(B,k,d)
                assert len(result) == len(E0) and set(result) <= A
                pairs = Counter(Z for F in A for Z in combinations(F,2))
                assert max(pairs.values()) <= k*(k-1)*2**k
                joint.update(pairs)
                checks["admissible_words"] += len(A)
                checks["complete_directions"] += 1
            assert all(v <= k*(k-1)*2**k*len(B) for v in joint.values())
            checks["joint_pairs"] += len(joint)
    for k in range(3,13):
        for _ in range(500):
            n = rng.randint(1,255)
            num = rng.randint((n+1)//2, n+10)
            loads = [0]*num
            for _ in range((k+1)*n):
                loads[rng.randrange(num)] += 1
            assert min(loads) <= 2*(k+1)
            checks["rounding_rows"] += 1
    print(json.dumps(dict(sorted(checks.items())), indent=2))


if __name__ == "__main__":
    verify()
