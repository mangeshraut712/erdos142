"""Small integer tests for profile_shears.tex, independent of the Lean lemmas."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, gcd
import json
import random

rng = random.Random(34793)
checks = Counter()


def err(w):
    return tuple(a - 2*b + c for a, b, c in zip(w, w[1:], w[2:]))


def ap(w):
    return not any(err(w))


def actual(w):
    return len(set(w)) == len(w) and ap(sorted(w))


def powers(w, s):
    return list(combinations(sorted(w), s))


def check_permutations():
    for k in range(3, 9):
        p = next(t for t in [7, 11, 13, 17, 19] if t > 2*k)
        for sigma in permutations(range(k)):
            assert all(v % p == 0 for v in err(sigma)) == (
                list(sigma) in [list(range(k)), list(reversed(range(k)))])
            checks["residue_permutations"] += 1
    for _ in range(7500):
        d, c = rng.randint(1, 83), rng.randint(1, 24)
        a = rng.randrange(d)
        residues = {t for t in range(d) if c*(t-a) % d == 0}
        assert len(residues) == gcd(c, d) <= c
        checks["residue_step_bounds"] += 1


def check_balanced():
    for k in [3, 4, 5]:
        for _ in range(18):
            n, d, L, T = rng.randint(k+2, 12), rng.randint(1, 4), rng.randint(4, 12), rng.randint(2, 5)
            B = sorted(rng.sample(range(n+4), n))
            W = []
            for X in powers(B, k):
                if ap(X):
                    continue
                if any(all(v % d == 0 and abs(v) <= 2*d*(L-1) for v in err(Y))
                       for Y in permutations(X)):
                    W.append(X)
            rng.shuffle(W)
            degree = Counter()
            H = []
            for X in W:
                faces = [A for s in range(1, k+1) for A in powers(X, s)]
                if any(degree[A] >= T**(k-len(A)) for A in faces):
                    continue
                H.append(X)
                degree.update(faces)
            full = {A for A, count in degree.items() if count == T**(k-len(A))}
            for X in W:
                assert any(A in full for s in range(1, k+1) for A in powers(X, s))
                checks["maximal_coverage"] += 1
            for s in range(1, k+1):
                assert sum(n for A, n in degree.items() if len(A) == s) == comb(k, s)*len(H)
                assert sum(len(A) == s for A in full)*T**(k-s) <= comb(k, s)*len(H)
                checks["saturation_bounds"] += 1
            rows = defaultdict(list)
            for x in B:
                rows[x % d, x//(d*L)].append(x)
            lhs, rhs = Fraction(), Fraction()
            for row in rows.values():
                m = len(row)
                if m < T:
                    continue
                W0 = {Y for Y in powers(row, k) if not ap(Y)}
                assert W0 <= set(W)
                lhs += Fraction(len(W0), m**(k-1))
                rhs += sum(Fraction(1, T**(len(A)-1)) for A in full if set(A) <= set(row))
                checks["dense_rows"] += 1
            assert lhs <= rhs <= Fraction((2**k-1)*len(H), T**(k-1))
            checks["balanced_families"] += 1


def exact_completions():
    for k in [3, 4, 5]:
        for _ in range(7):
            n = k + rng.randrange(1, 4)
            d, L, Q = rng.randint(1, 5), rng.randint(4, 11), rng.randint(2, 3)
            B = tuple(sorted(rng.sample(range(3*n), n)))
            P = {x: rng.sample(range(L), Q) for x in B}
            images = {x: set(x+d*u for u in P[x]) for x in B}
            T = max(Counter((x%d, x//(d*L)) for x in B).values())
            byoutcome = Counter()
            for shifts in product(*(P[x] for x in B)):
                Y = {x: x+d*t for x, t in zip(B, shifts)}
                for X in powers(B, k):
                    if actual([Y[x] for x in X]):
                        byoutcome[X] += 1
                        Y0 = sorted(X, key=Y.__getitem__)
                        assert all(e % d == 0 and abs(e) <= 2*d*(L-1) for e in err(Y0))
                        if ap(X) and Y0 not in [list(X), list(reversed(X))]:
                            s = X[1]-X[0]
                            assert s <= 2*d*(L-1)
                            assert any(c*s % d == 0 for c in range(1, 2*k-1))
                            checks["reordered_old"] += 1
                checks["offset_assignments"] += 1
            density = Counter()
            for X in powers(B, k):
                count = 0
                for Z in permutations(X):
                    allowed = [images[x] for x in Z]
                    for a, b in product(*allowed[:2]):
                        if a < b and all(a+i*(b-a) in allowed[i] for i in range(2, k)):
                            count += 1
                assert byoutcome[X] == count*Q**(n-k)
                assert count <= factorial(k)*Q**2
                for s in range(2, k+1):
                    for A in powers(X, s):
                        density[A] += count
                checks["independent_pair_counts"] += 1
            for A, count in density.items():
                s = len(A)
                assert count <= factorial(k)//factorial(k-s)*(3*T)**(k-s)*Q**2
                checks["conditional_full_completions"] += 1


def det(A):
    if not A:
        return 1
    return sum((-1)**i*val*det([row[:i]+row[i+1:] for row in A[1:]])
               for i, val in enumerate(A[0]))


def check_tags():
    for k, p, q in [(3, 7, 7), (3, 7, 49), (4, 11, 11), (4, 11, 121), (5, 11, 11)]:
        for a, h in product(range(p), range(1, p)):
            z = [(a+i*h)%p for i in range(k)]
            A = [[1, i]+[z[i]**j for j in range(2, k)] for i in range(k)]
            assert gcd(q, det(A)) == 1
            checks["unit_determinants"] += 1
            if h > 2 and q**(k-2) > 1000:
                continue
            tags = set()
            d = p*rng.randint(1, 4)
            for coeff in product(range(q), repeat=k-2):
                shifts = [sum(c*r**i for i, c in enumerate(coeff, 2))%q for r in z]
                Y = [q*d+a+i*(q*d+h) for i in range(k)]
                X = [y-d*t for y,t in zip(Y, shifts)]
                assert [x%p for x in X] == z
                assert all(e % d == 0 and abs(e) <= 2*d*(q-1) for e in err(X))
                assert actual(X) == (not any(coeff))
                error_tag = tuple((-v//d)%q for v in err(X))
                assert error_tag not in tags
                tags.add(error_tag)
                checks["distinct_power_tags"] += 1
            assert len(tags) == q**(k-2)
    for p in [7, 11, 13]:
        for _ in range(100):
            d, q = p*rng.randint(1,9), p**rng.randint(1,3)
            u = [rng.randrange(q) for _ in range(p)]
            inputs = set(rng.sample(range(400), 150))
            assert len({x+d*u[x%p] for x in inputs}) == len(inputs)
            checks["injective_translations"] += 1


if __name__ == "__main__":
    check_permutations()
    check_balanced()
    exact_completions()
    check_tags()
    print(json.dumps(dict(sorted(checks.items())), indent=2))
