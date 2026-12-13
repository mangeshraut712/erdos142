"""Offline finite tests for the independent grid test (U28) and gain accounting.

These test arithmetic and finite combinatorics. They do not certify the
asymptotic constants in (U24) or (U26).
"""

from fractions import Fraction
from itertools import product
import json
from math import ceil, gcd, log, log1p, sqrt
from random import Random


def relation_tests():
    """Count excluded residues by brute force, including nonunit coefficients."""
    checks = composite = 0
    for modulus in (9, 15, 21, 25, 27, 35, 45, 53, 63):
        for side in (2, 3, 4, 6):
            choices = range(1-side, side)
            for previous in ((), (3,), (1, side+1)):
                forbidden = set()
                for coeffs in product(choices, repeat=len(previous)+1):
                    last = coeffs[-1]
                    if not last:
                        continue
                    start = sum(c*h for c, h in zip(coeffs, previous))
                    roots = {h for h in range(modulus) if (start + last*h) % modulus == 0}
                    d = gcd(last, modulus)
                    assert len(roots) == (d if start % d == 0 else 0)
                    assert len(roots) < side
                    forbidden |= roots
                    checks += 1
                    composite += int(len(roots) > 1)
                assert len(forbidden) < side * (2*side-1)**(len(previous)+1)
    assert composite > 0
    return {"modular_equations": checks, "multiple_root_equations": composite}


def digit_maps(modulus, side, steps):
    """Verify all midpoint equations of codes without assuming a carry rule."""
    dim = len(steps)
    grid = list(product(range(side), repeat=dim))
    positions = [sum(x*h for x, h in zip(point, steps)) % modulus for point in grid]
    assert len(set(positions)) == side**dim
    codes = {sum(x*(2*side)**i for i, x in enumerate(point)): j
             for j, point in enumerate(grid)}
    assert len(codes) == len(grid) and max(codes) < (2*side)**dim
    triples = []
    for x, i in codes.items():
        for z, k in codes.items():
            if x >= z or (x+z) % 2 or (x+z)//2 not in codes:
                continue
            j = codes[(x+z)//2]
            assert all(a+c == 2*b for a, b, c in zip(grid[i], grid[j], grid[k]))
            assert (positions[i]+positions[k]-2*positions[j]) % modulus == 0
            triples.append((i, j, k))
    return positions, triples


def greedy_set(modulus, rng):
    order = list(range(modulus))
    rng.shuffle(order)
    retained = set()
    for x in order:
        if all((2*y-x) % modulus not in retained and (2*x-y) % modulus not in retained
               for y in retained):
            retained.add(x)
    assert all((2*y-x) % modulus not in retained
               for x in retained for y in retained if x != y)
    return retained


def wrapped_grids():
    rng = Random(142028)
    translates = wraps = triples_seen = pair_counts = 0
    for modulus, side, steps in (
        (45, 3, (2, 11)), (77, 3, (5, 19)),
        (135, 3, (2, 7, 32)), (315, 4, (3, 16, 71)),
    ):
        positions, triples = digit_maps(modulus, side, steps)
        triples_seen += len(triples)
        for _ in range(3):
            occupied = greedy_set(modulus, rng)
            local_counts = []
            for y in range(modulus):
                selected = [(y+p) % modulus in occupied for p in positions]
                assert all(not (selected[i] and selected[j] and selected[k])
                           for i, j, k in triples)
                local_counts.append(sum(selected))
                translates += 1
                wraps += int(any(y+p >= modulus and selected[i]
                                 for i, p in enumerate(positions)))
            assert sum(local_counts) == len(positions)*len(occupied)
            # Test the double count on every translate. Use the exact union
            # of shifted centers so no numerical regularity assumption enters.
            for z in range(modulus):
                host = {(z+i) % modulus for i in range(-modulus//8, modulus//8+1)}
                centers = {(a-p) % modulus for a in host for p in positions}
                assert len(host & occupied)*len(positions) <= sum(local_counts[y] for y in centers)
                pair_counts += 1
    assert wraps and triples_seen
    # If the base is 3 instead of 6, codes 1,2,3 pick occupied points
    # 1,2,5 on the independent grid with steps 1,5 of side 3.
    digit_maps(101, 3, (1, 5))
    distinct = (1, 2, 5)
    assert all((2*y-x) % 101 not in distinct for x in distinct for y in distinct if x != y)
    assert [x % 3 + 5*(x//3) for x in (1, 2, 3)] == list(distinct)
    # Reusing the step 1 in two directions collapses a grid progression.
    assert {x+y for x, y in ((2, 0), (1, 1), (0, 2))} == {2}
    return {"modular_grid_triples": triples_seen, "translated_pullbacks": translates,
            "translates_with_occupied_wraps": wraps, "double_counts": pair_counts,
            "necessity_examples": 2}


def regular_bohr_examples():
    """Check the actual size hypothesis and all shell inclusions on rank one."""
    epsilon, width = Fraction(1, 128), Fraction(1, 8)
    lam = epsilon/100
    examples = inclusions = 0
    for side, dim in ((3, 2), (4, 2), (3, 3), (5, 3), (3, 4)):
        modulus = 15*(10**12 + 1)
        small_width = lam*width/(dim*side)
        assert modulus*small_width/2 > side*(2*side-1)**dim
        # The single frequency 2 is invertible. In its coordinate each
        # neighborhood is an ordinary centered interval of residues.
        radius = lambda w: (modulus*w).__floor__()
        card = lambda w: 2*radius(w)+1
        assert card(small_width) >= modulus*small_width/2
        outer, inner = (1+lam)*width, (1-lam)*width
        assert card(outer)-card(inner) <= epsilon*card(width)
        steps = [pow(2, -1, modulus)*(side+1)**i % modulus for i in range(dim)]
        distance = lambda u: min(2*u % modulus, -2*u % modulus)
        assert max(map(distance, steps)) <= radius(small_width)
        positions, _ = digit_maps(modulus, side, steps)
        for p in positions:
            assert distance(p) <= radius(lam*width)
            assert radius(width)+distance(p) <= radius(outer)
            inclusions += 1
        examples += 1
    return {"regular_bohr_examples": examples, "grid_shell_inclusions": inclusions}


def gain_checks():
    """Check the normalized costs, including one last step of either type."""
    eps = Fraction(1, 10**7)
    cap = 1+eps
    floor = 1-3*(eps+cap*eps)
    error = 3*cap**2*eps
    assert floor > Fraction(999999, 10**6)
    assert floor**2-error-1/(100*floor) > Fraction(9, 10)
    assert error/floor**2 < Fraction(1, 10**6)
    assert (1-5*eps)**2 > Fraction(99, 100)
    assert Fraction(32, 3) > Fraction(107, 100)**32
    comparisons = 0
    cheap_log_gain = log1p(eps)
    for exponent in range(4, 33):
        L = 2**exponent
        for target in (log(L), sqrt(L), L/sqrt(log(L)), L):
            dim = ceil(target)
            assert 3*target-log(3) > log(1.01)+dim*log(2)+log1p(2.0**(-dim))
            low = 1+4*target/cheap_log_gain
            high = 1+4*target/log(2*L)
            # Per-step rank costs in units of the common constant C_1.
            cost = low*L**3 + high*L**4
            bound = (6+4/cheap_log_gain)*L**4*target/log(L)
            assert cost <= bound
            for log_D in (L**2/8, L**2, L**4):
                main = L**4*(log_D/log(L)+target**2)
                assert cost*(log_D/dim+target*log(L)) <= (6+4/cheap_log_gain)*main
                comparisons += 1
    return {"normalized_rank_and_width_checks": comparisons, "local_gain_margins": 5}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run these checks without Python optimization.")
    print(json.dumps({**relation_tests(), **wrapped_grids(),
                      **regular_bohr_examples(), **gain_checks()}, sort_keys=True))
