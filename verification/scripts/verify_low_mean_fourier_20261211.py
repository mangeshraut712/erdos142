"""Check the finite mixed-host block and weighted endpoint inequalities."""

from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import isqrt, prod


@dataclass(frozen=True)
class Coordinate:
    quadratic: int
    linear: int
    first: int
    length: int

    def contains(self, x, p, margin=0):
        phase = self.quadratic * x * x + self.linear * x
        return margin <= (phase - self.first) % p < self.length - margin


def tent_numerator(v, radius, p):
    v %= p
    return max(0, radius + 1 - min(v, p - v))


def arguments(coords, x, h):
    for coord in coords:
        yield (2 * coord.quadratic * x + coord.linear) * h
        if coord.quadratic:
            yield coord.quadratic * h * h


def persistent_mass(coords, p, D, k):
    # M4 uses uniform t,z and a separate uniform y.
    first = sum(
        prod(tent_numerator(c.linear * t + c.quadratic * z, D, p) for c in coords)
        for t, z in product(range(p), repeat=2)
    )
    second = sum(
        prod(tent_numerator(c.quadratic * y, D, p) for c in coords if c.quadratic)
        for y in range(p)
    )
    return Fraction(first * second, p**3 * (D + 1) ** k)


def check_case(p, M, H, coords, occupied):
    D = H // (8 * M**2)
    assert 0 < D and 2 * H < p and 2 * M < p
    k = len(coords) + sum(bool(c.quadratic) for c in coords)
    triples = [(i, t) for i in range(M) for t in range(1, M) if i + 2 * t < M]
    cap = max(
        mask.bit_count() for mask in range(1 << M)
        if not any(all(mask & (1 << (i + j * t)) for j in range(3)) for i, t in triples)
    )
    host = {v for v in range(p) if all(c.contains(v, p) for c in coords)}
    occupied = occupied & host
    margin = 2 * M * (2 * M - 1) * D
    interior = {v for v in host if all(c.contains(v, p, margin) for c in coords)}
    narrow_den, wide_den = (D + 1) ** k, (H + 1) ** k
    blocks = hits = triple_mass = endpoint_mass = best = 0
    for x, h in product(range(p), range(1, p)):
        args = tuple(arguments(coords, x, h))
        original = prod(tent_numerator(v, H, p) for v in args)
        if (x + 3 * h) % p in host and all((x + i * h) % p in occupied for i in range(3)):
            endpoint_mass += original
        narrow = prod(tent_numerator(v, D, p) for v in args)
        if narrow == 0:
            continue
        block = [(x + i * h) % p for i in range(2 * M)]
        if any(v in interior for v in block[:M]):
            assert all(v in host for v in block)
        if any(v not in host for v in block):
            continue
        blocks += narrow
        n = sum(v in occupied for v in block[:M])
        hits += narrow * n
        best = max(n, best)
        found = 0
        for i, t in triples:
            y, step = block[i], (t * h) % p
            assert step and (y + 3 * step) % p == block[i + 3 * t]
            wide = prod(tent_numerator(v, H, p) for v in arguments(coords, y, step))
            assert wide * 2**k >= wide_den
            if all(block[i + j * t] in occupied for j in range(3)):
                found += 1
        assert found >= n - cap
        triple_mass += found * narrow

    assert cap * blocks + triple_mass >= hits
    assert triple_mass * wide_den <= 2**k * len(triples) * endpoint_mass * narrow_den
    assert best * blocks >= hits
    mu = persistent_mass(coords, p, D, k)
    assert mu >= Fraction(D + 1, p) ** k
    boundary = len(host) - len(interior)
    # Use an upper rational bound on 1/sqrt(p); all comparisons remain exact.
    sigma = Fraction(1, isqrt(p))
    lower = Fraction(max(0, len(occupied) - boundary), p) * max(0, mu - sigma - Fraction(1, p))
    upper = Fraction(len(host), p) * (mu + sigma) + Fraction(1, p)
    assert Fraction(hits, p * p * narrow_den) >= M * lower
    assert Fraction(blocks, p * p * narrow_den) <= upper
    assert Fraction(endpoint_mass, p * p * wide_den) * 2**k * len(triples) >= M * lower - cap * upper
    assert best * upper >= M * lower
    return (hits > cap * blocks, bool(blocks), bool(triple_mass), bool(interior), bool(endpoint_mass))


def check_positive_finite_bound():
    # On the full linear host with every vertex occupied, translation
    # invariance gives the original endpoint mass without enumerating p² pairs.
    p, M = 2**31 - 1, 3
    H = p // 6
    D = H // (8 * M**2)
    mu = Fraction(D + 1, p)
    sigma = Fraction(1, isqrt(p))
    boundary = Fraction(4 * M * (2 * M - 1) * D, p)
    lower = (1 - boundary) * (mu - sigma - Fraction(1, p))
    upper = mu + sigma + Fraction(1, p)
    # r_3(3)=2, J=1, k=1. Deleting the zero direction costs 1/p.
    bound = (M * lower - 2 * upper) / 2
    assert 0 < bound <= Fraction(H, p)
    assert 2 * upper < M * lower <= M * upper


def main():
    p, H, M = 163, 72, 3
    small = Coordinate(0, 1, 0, 6)
    linear = Coordinate(0, 1, p - 17, p - 8)
    quad = Coordinate(1, 0, p - 68, p - 13)
    wrapped = Coordinate(1, 1, p - 50, p - 10)
    cases = [
        ((small,), {0, 1, 2, 4, 5}),  # 4-AP-free, both differences ±1 give a full block.
        ((linear,), set(range(p))),
        ((quad,), set(range(p))),
        ((linear, wrapped), set(range(0, p, 2))),
        ((quad, quad), set(range(p))),  # Repeated constraints exercise Fourier dependence.
        ((linear,), set()),
    ]
    assert not any(all((x + i * h) % p in cases[0][1] for i in range(4))
                   for x in cases[0][1] for h in range(1, p))
    outcomes = [check_case(p, M, H, coords, A) for coords, A in cases]
    assert outcomes[0][0] and outcomes[0][2] and outcomes[0][4]
    assert all(any(outcome[i] for outcome in outcomes) for i in range(5))
    # More index shapes, including t=2 for the triple (0,2,4).
    outcomes.append(check_case(409, 5, 200, (Coordinate(0, 1, 0, 409),), set(range(409))))
    check_positive_finite_bound()
    print(f'{len(outcomes)} enumerated cases passed ({sum(o[0] for o in outcomes)} with positive surplus).')
    print('The finite lower bound is strictly positive in the closed-form large-prime case.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
