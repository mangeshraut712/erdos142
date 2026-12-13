"""Exact rational checks of the two-sheet torus set and its weighted slab."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import log, sqrt
import json


def coordinates(m):
    # z on (Z/2m)^2; u and S have denominator m, and F has denominator 16m^4.
    coords = {}
    for i, j in product(range(m), repeat=2):
        s = i + j
        if 4*s < m or 4*s > 7*m or (4*s > 5*m and 2*i < m):
            continue
        a = 4*s - 5*m
        level = 1024*s*m**3 + 16*a*a*m*m + a*a*i*i
        coords[(i, j)] = (i, j, 0, level)
        if 4*s > 5*m:
            coords[(i+m, j+m)] = (i, j, 1, level)
    return coords


def centered_residue(x, m):
    return min(x % m, (-x) % m)


def weighted_norm(delta_s, delta_i, middle_sum, m):
    # Integer numerator at the same 16m^4 scale as F.
    a = 4*middle_sum - 5*m
    return 16*m*m*centered_residue(delta_s, m)**2 + a*a*centered_residue(delta_i, m)**2


def triple_checks():
    cases = Counter()
    for m in (7, 11, 17, 25, 37):
        coords = coordinates(m)
        assert abs(Fraction(len(coords), 4*m*m) - Fraction(9, 32)) <= Fraction(2, m)
        for start, (i, j, s, v) in coords.items():
            for middle, (x, y, _, w) in coords.items():
                end = tuple((2*b-a) % (2*m) for a, b in zip(start, middle))
                if end not in coords:
                    continue
                a, b, t, z = coords[end]
                d0, d1 = i+a-2*x, j+b-2*y
                assert d0 % m == 0 and d1 % m == 0
                defect = v + z - 2*w
                ds = i+j-a-b
                if s == t:
                    assert d0 == d1 == 0
                    assert 4*defect >= 16*m*m*ds*ds + (4*(x+y)-5*m)**2*(i-a)**2
                    cases['same_sheet'] += 1
                elif d0 == d1:
                    assert d0 == m and defect > 16*m**4
                    cases['two_positive_wraps'] += 1
                else:
                    assert {d0, d1} == {-m, m}
                    assert abs(4*(x+y)-5*m) <= 4*abs(ds)
                    assert defect >= 96*m*m*ds*ds
                    cases['opposite_wraps'] += 1
                if defect < 16*m**4:
                    assert 4*defect >= weighted_norm(ds, i-a, x+y, m)
    assert all(cases[k] > 0 for k in ('same_sheet', 'two_positive_wraps', 'opposite_wraps'))
    return cases


def simultaneous_torus_check():
    # Two blocks on a line of constant S: regular midpoints with varying
    # transverse coordinates exercise the weighted cost and the deletion step.
    m, n = 101, 18
    p = 2*m
    coords = coordinates(m)
    theta = (1, -1, 2, -2)
    origin = (20, 50, 14, 63)
    width = 16*m**4//6
    buckets = defaultdict(set)
    sums = {}
    for number in range(1, n+1):
        z = [(o + number*t) % p for o, t in zip(origin, theta)]
        blocks = [tuple(z[2*j:2*j+2]) for j in (0, 1)]
        if all(b in coords for b in blocks):
            sums[number] = [sum(coords[b][:2]) for b in blocks]
            assert all(4*s != 5*m for s in sums[number])
            value = sum(coords[b][3] for b in blocks)
            buckets[value//width].add(number)
    triples = []
    for xs in buckets.values():
        deleted = set()
        for x in sorted(xs):
            for h in range(1, n):
                if x-h in xs and x+h in xs:
                    weights = [weighted_norm(2*h*(theta[2*j]+theta[2*j+1]),
                                             2*h*theta[2*j], sums[x][j], m)
                               for j in (0, 1)]
                    assert sum(weights) <= 8*width
                    triples.append((x-h, x, x+h))
                    if x-h not in deleted and x+h not in deleted:
                        deleted.add(x)
        survivors = xs-deleted
        assert all(x-h not in survivors or x+h not in survivors
                   for x in survivors for h in range(1, n))
    assert triples
    return len(buckets), max(map(len, buckets.values())), len(triples)


def slanted_checks():
    # eta=1/32. All positive and negative wrap outcomes are counted.
    cases = Counter()
    beta = Fraction(7, 24)
    for m in (7, 13, 23, 31):
        coords = {}
        for i, j in product(range(m), repeat=2):
            level = 2*i+j
            if m <= 3*level <= 8*m:
                coords[i, j] = (i, j, False)
                if 32*level > 65*m:
                    coords[i+m, j+m] = (i, j, True)
        assert abs(Fraction(len(coords), 4*m*m)-beta) <= Fraction(1,32)+Fraction(2,m)
        for start, (i, j, e) in coords.items():
            for middle, (u, v, _) in coords.items():
                end = tuple((2*b-a) % (2*m) for a,b in zip(start,middle))
                if end not in coords:
                    continue
                x, y, f = coords[end]
                delta = (i+x-2*u, j+y-2*v)
                assert all(value % m == 0 for value in delta)
                slope = 32768
                def twice_distance(a, b):
                    return max(0, 2*m-2*(a+b), 2*(a+b)-3*m)
                def level(a, b):
                    s = a+b
                    g = 8*m*a+a*a
                    f0 = 40000*s*m**3+4000*s*s*m*m+twice_distance(a,b)**2*g
                    return slope*f0+4*m*m*g
                defect = level(i,j)+level(x,y)-2*level(u,v)
                if e == f:
                    assert delta == (0, 0)
                    weight_t = 4*m*m+slope*twice_distance(u,v)**2
                    assert 4*defect >= 4*slope*m*m*(i+j-x-y)**2 + weight_t*(i-x)**2
                    cases['same_sheet'] += 1
                else:
                    assert delta != (-m,-m) and defect > 4*m**4
                    if delta == (-m,m):
                        assert 32*abs(i+j-x-y) > m
                    cases[str(tuple(value//m for value in delta))] += 1
                    assert all(abs(value) == m for value in delta)
    assert len(cases) == 4
    return cases


def coprime_progression_check():
    # Five consecutive slots in a CRT image. The step is chosen to give
    # small ordinary digit increments (+1,-1) in each projected pair.
    moduli = (1009, 1013, 1019, 1021)
    digits = [2*(q*frac//200) for q,frac in zip(moduli, (84, 62, 82, 65))]
    increments = (1, -1, 1, -1)
    period = 1
    for q in moduli:
        period *= q
    step = sum(inc*((q+1)//2)*(period//q)*pow(period//q, -1, q)
               for q,inc in zip(moduli, increments)) % period
    assert step and all((2*step-inc) % q == 0 for q,inc in zip(moduli,increments))
    starts = [v//2 for v in digits]
    slab_values = [[], [], []]
    radii = []
    for j in range(5):
        z = [(x+j*step) % q for x,q in zip(starts,moduli)]
        proj = [(2*w) % q for w,q in zip(z,moduli)]
        sheets = [(2*w)//q for w,q in zip(z,moduli)]
        assert proj == [v+j*inc for v,inc in zip(digits,increments)]
        sums = []
        ts = []
        for i in (0,2):
            t = Fraction(proj[i],moduli[i])
            s = t+Fraction(proj[i+1],moduli[i+1])
            l = s+t
            assert sheets[i] == sheets[i+1]
            assert Fraction(1,3) <= l <= Fraction(8,3)
            assert sheets[i] == 0 or l > 2+Fraction(1,16)
            sums.append(s)
            ts.append(t)
        for store,qty in zip(slab_values,(sum(sums),sum(v*v for v in sums),sum(ts))):
            store.append(qty)
        radii.append(sum(v*v for v in proj))
    assert all(max(row)-min(row) < width for row,width in
               zip(slab_values,(Fraction(1,2),Fraction(1,2048),Fraction(1,4))))
    second = [a+c-2*b for a,b,c in zip(radii,radii[1:],radii[2:])]
    assert second == [2*sum(i*i for i in increments)]*3
    return {'moduli': moduli, 'step': step, 'radius_second_difference': second[0]}


def main():
    counts = triple_checks()
    buckets, largest, triples = simultaneous_torus_check()
    assert 2*sqrt(log(32/9)) < 2*sqrt(2*log(2))
    print(json.dumps({"exact_progressions": counts, "two_block_slabs": buckets,
                      "largest_test_slab": largest, "two_block_progressions_checked": triples,
                      "slanted_exact_progressions": slanted_checks(),
                      "coprime_polynomial_lift": coprime_progression_check(),
                      "leading_constants": [2*sqrt(log(32/9)), 2*sqrt(log(24/7))]}, indent=2))


if __name__ == '__main__':
    main()
