"""Exact geometry, carry, grid, and terminal-word checks for (T9)–(T14)."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, gcd
import json


def clip(polygon, ax, ay, lo):
    """Intersect the oriented rational polygon with ax*x+ay*y>=lo."""
    kept = []
    for u, v in zip(polygon, polygon[1:]+polygon[:1]):
        start = ax*u[0]+ay*u[1]-lo
        end = ax*v[0]+ay*v[1]-lo
        if start >= 0:
            kept.append(u)
        if start*end < 0:
            t = start/(start-end)
            kept.append(tuple(x+t*(y-x) for x, y in zip(u, v)))
    return kept


def area(poly):
    return abs(sum(x*v-y*u for (x, y), (u, v) in
                   zip(poly, poly[1:]+poly[:1]))) / 2


def polygon_checks():
    zero, one = Fraction(0), Fraction(1)
    unit = [(zero, zero), (one, zero), (one, one), (zero, one)]
    a, b = Fraction(5, 17), Fraction(6, 17)
    base = clip(clip(unit, 2, 1, a), -2, -1, b-3)
    dup = clip(base, 2, 1, Fraction(2))
    third = clip(base, 3, 2, 5-2*b)
    sizes = [area(p) for p in [base, dup, third]]
    assert sizes == [1-(a*a+b*b)/4, (1-b*b)/4, b*b/12]
    assert sum(sizes)/4 == Fraction(5, 17)
    return list(map(str, sizes))


def rational_progressions():
    counts = Counter()
    for m in (13, 23, 33):
        # eta=1/(8m). Since exp(lambda*S)=16^(8m*S), the entire
        # certificate can be evaluated exactly as an integer after scaling.
        domain = {}
        for i, j in product(range(m), repeat=2):
            s = i+j
            level = 2*i+j
            if not 5*m <= 17*level <= 45*m:
                continue
            potential = 16*m*m*16**(8*s)+8*i*m+i*i+j*j
            labels = [(0, 0)]
            if 8*level > 16*m+1:
                labels.append((1, 1))
            if 136*(s+level) > 8*73*m+17:
                labels.append((1, 0))
            for sheet in labels:
                point = (i+m*sheet[0], j+m*sheet[1])
                domain[point] = i, j, sheet, potential

        for (pi, pj), (i, j, sheet, f0) in domain.items():
            for (mi, mj), (u, v, _, f1) in domain.items():
                endpoint = ((2*mi-pi) % (2*m), (2*mj-pj) % (2*m))
                last = domain.get(endpoint)
                if last is None:
                    continue
                x, y, other, f2 = last
                dx, dy = i+x-2*u, j+y-2*v
                assert dx % m == dy % m == 0
                dx, dy = dx//m, dy//m
                assert abs(dx) == (sheet[0] != other[0])
                assert abs(dy) == (sheet[1] != other[1])
                defect = f0+f2-2*f1
                if sheet == other:
                    assert 2*defect >= (i-x)**2+(j-y)**2
                    key = 'no wrap'
                else:
                    assert defect > m*m
                    if dx+dy < 0:
                        assert (dx, dy) == (-1, 0)
                        assert 8*abs(i+j-x-y) > 8*m+1
                    if (dx, dy) == (-1, 1):
                        assert 8*abs(i+j-x-y) > 1
                    key = str((dx, dy))
                counts[key] += 1
    assert set(counts) == {str(p) for p in (
        (1, 1), (-1, 1), (1, -1), (1, 0), (-1, 0), (0, 1)
    )} | {'no wrap'}
    return counts


def coprime_check():
    # A grid orbit on the third sheet, with ordinary digit increments
    # (+2,-2). Its two-radius second difference is positive at each slot.
    p, q = 1019, 1021
    i, j = 891, 874
    assert (i+p) % 2 == j % 2 == 0
    tick = 1 + (-2*pow(p, -1, q) % q)*p
    assert 2*tick % p == 2 and 2*tick % q == q-2
    radii = []
    for h in range(5):
        x = ((i+p)//2+h*tick) % p
        y = (j//2+h*tick) % q
        assert (2*x)//p == 1 and (2*y)//q == 0
        v1, v2 = 2*x % p, 2*y % q
        a, b = Fraction(v1, p), Fraction(v2, q)
        assert (v1, v2) == (i+2*h, j-2*h)
        assert Fraction(5, 17) <= 2*a+b <= Fraction(45, 17)
        assert 3*a+2*b > Fraction(73, 17)+Fraction(1, 256)
        radii.append(v1*v1+v2*v2)
    assert [x+z-2*y for x, y, z in zip(radii, radii[1:], radii[2:])] == [16]*3
    return {"moduli": [p, q], "step": tick, "second_difference": 16}


def hinge_checks():
    # b=4/11, eta=1/32. The complete lexicographic scalar certificate
    # is an integer after multiplication by 2*mesh*m*m.
    from math import ceil

    guard = Fraction(1, 32)
    b = Fraction(4, 11)
    d0 = (Fraction(1, 2)-b)/4
    mesh = 128
    base = ceil(1+8/(d0*guard))
    quadratic = int(32/guard**2)
    old_range = 24*quadratic+50
    coeff = ceil((4*old_range+4)/(d0*guard))
    counts = Counter()
    for m in (13, 23, 40):
        domain = {}
        scale = 2*mesh*m*m
        for i, j in product(range(m), repeat=2):
            s, level = i+j, 2*i+j
            if not 3*m <= 11*level <= 29*m:
                continue
            labels = [(0, 0)]
            if 32*level > 65*m:
                labels.append((1, 1))
            if 11*i > 7*m and 352*i*level > 363*m*m+576*m*(2*i-m):
                labels.append((1, 0))
            hinges = 0
            for t in range(mesh, -1, -1):
                hinges = base*hinges + max(0, mesh*(2*s-3*m)-t*(2*i-m))
            old = (10*quadratic+20)*m*s+quadratic*s*s+8*m*i+i*i+j*j
            value = 2*mesh*old+coeff*m*hinges
            for sheet in labels:
                domain[i+m*sheet[0], j+m*sheet[1]] = i, j, sheet, value
        for (pi, pj), (i, j, sheet, first) in domain.items():
            for (mi, mj), (u, v, _, middle) in domain.items():
                end = domain.get(((2*mi-pi) % (2*m), (2*mj-pj) % (2*m)))
                if end is None:
                    continue
                x, y, other, last = end
                defect = first+last-2*middle
                if sheet == other:
                    assert 2*defect >= 2*mesh*((i-x)**2+(j-y)**2)
                    counts['same sheet'] += 1
                else:
                    assert defect > scale
                    counts['different sheets'] += 1
                    if (i+x-2*u, j+y-2*v) == (-m, 0):
                        ei, ej = (i, j) if sheet == (1, 0) else (x, y)
                        ve = Fraction(2*(ei+ej)-3*m, 2*ei-m)
                        vm = Fraction(2*(u+v)-3*m, 2*u-m)
                        assert 2*ei > m and 2*u > m
                        assert ve > 1-2*b and ve-max(vm, 0) > guard and ve < 1
                        counts['angular gap for exponential mixture'] += 1
                        if abs(i+j-x-y) <= m:
                            counts['negative x requiring hinges'] += 1
    assert counts['negative x requiring hinges'] > 0
    return counts


def terminal_checks():
    expected = [None, None, None, None, 7, 6, None, None, 11, 11, 11,
                10, 10, 10]
    least_moduli = {}
    for length, least in enumerate(expected, start=3):
        degree = 1 << ((length-1).bit_length()-1)
        width = degree+2
        coefficients = [(-1)**(width-1-j)*comb(width-1, j)
                        for j in range(width)]
        mask = (1 << width)-1
        differences = [sum(c for j, c in enumerate(coefficients) if word >> j & 1)
                       for word in range(mask+1)]
        word_gcds = set()
        # Fix the first slot to zero and omit the constant word.
        for word in range(2, 1 << length, 2):
            common = 0
            for slot in range(length-width+1):
                common = gcd(common, differences[(word >> slot) & mask])
            word_gcds.add(common)
        actual = None if 0 in word_gcds else next(
            q for q in range(2, (1 << degree)+2)
            if all(common % q for common in word_gcds))
        assert actual == least
        least_moduli[length] = actual
    ones = (14, 15, 20, 21)
    for j in range(3):
        assert sum((-1)**(33-h+j)*comb(33, h-j) for h in ones) == 0
    for degree, prime in zip((2,4,8,16,32,64,128), (5,7,11,19,37,67,131)):
        assert prime >= degree+2
        assert all(prime % i for i in range(2, int(prime**0.5)+1))
        assert prime == degree + (5 if degree == 32 else 3)
    return least_moduli


def alphabet_checks():
    examples = [
        (8, 26, (0, 1, 3, 24), [1024, 164, 14, 4]),
        (13, 36, (0, 1, 2), [19683, 1863, 177, 21, 3]),
        (14, 49, (0, 1, 2, 3), [262144, 21522, 1822, 200, 12, 4]),
        (15, 23, (0, 1, 4, 20), [262144, 45908, 8052, 1568, 276, 42, 4]),
        (16, 23, (0, 1, 3, 4), [262144, 45748, 8028, 1424, 238, 66, 12, 4])
    ]
    results = {}
    for length, modulus, alphabet, expected in examples:
        degree = 1 << ((length-1).bit_length()-1)
        order = degree+1
        weights = [(-1)**(degree-j)*comb(order, j) for j in range(order)]
        counts = [0]*(length-degree)
        for prefix in product(alphabet, repeat=order):
            word = list(prefix)
            counts[0] += 1
            for i in range(1, length-degree):
                digit = sum(x*y for x, y in zip(weights, word[-order:])) % modulus
                if digit not in alphabet:
                    break
                word.append(digit)
                counts[i] += 1
            if len(word) == length:
                assert len(set(word)) == 1
        assert counts == expected
        results[length] = {"base": modulus, "alphabet": alphabet, "counts": counts}
    return results


if __name__ == "__main__":
    print(json.dumps({"sheet_areas_at_zero_guard": polygon_checks(),
                      "exact_torus_progressions": rational_progressions(),
                      "third_sheet_coprime_orbit": coprime_check(),
                      "hinged_region": hinge_checks(),
                      "terminal_binary_moduli": terminal_checks(),
                      "terminal_digit_alphabets": alphabet_checks()}, indent=2))
