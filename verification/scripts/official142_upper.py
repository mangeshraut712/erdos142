"""Exact parity exclusions plus independent Fourier and progression checks."""

from cmath import exp
from fractions import Fraction
from math import isqrt, pi
from random import Random
import sys


def progression_masks(length):
    return [sum(1 << (x + j*d) for j in range(3))
            for d in range(1, length//2 + 1) for x in range(length - 2*d)]


def coefficients(points, roots):
    size = len(roots)
    return [sum(roots[(t*x) % size] for x in points)/size for t in range(size)]


def parity_checks():
    cases = both = 0
    for n in (4, 8, 12, 16):
        h = n//2
        roots = [exp(-2j*pi*i/h) for i in range(h)]
        masks = progression_masks(n)
        for word in range(1, 1 << n):
            if any(word & mask == mask for mask in masks):
                continue
            parity = [[j for j in range(h) if word >> (2*j+i) & 1] for i in range(2)]
            quarter = [[j for j in range(h//2) if word >> (4*j+i) & 1] for i in range(4)]
            active = 0
            for side in (0, 1):
                first, second, target = quarter[side], quarter[side+2], parity[1-side]
                assert not ({x+y+side for x in first for y in second} & set(target))
                a, b, o = (Fraction(len(points),h) for points in (first, second, target))
                f, g, z = [coefficients(points, roots) for points in (first, second, target)]
                pairing = sum(f[t]*g[t]*z[t].conjugate()*roots[(side*t) % h] for t in range(1,h))
                assert abs(pairing+float(a*b*o)) < 1e-13
                best = max(abs(value) for value in z[1:])
                assert best**2+1e-14 >= float(o**2*a*b/((1-a)*(1-b)))
                active += bool(a*b*o)
                cases += 1
            both += active == 2
    assert both > 0
    return cases, both


def matching_check():
    n = 11
    forbidden = progression_masks(n)
    fibers = [m for m in range(1 << n) if all(m & triad != triad for triad in forbidden)]
    assert max(m.bit_count() for m in fibers) == 6
    frozen = 0
    best = count = 0
    witnesses = set()
    for even in fibers:
        e = {i for i in range(n) if even >> i & 1}
        v = {j for j in range(n) if all(x+y != 2*j+1 for x in e for y in e)}
        allowed = sum(1 << x for x in v)
        edges = [(1 << x) | (1 << y) for x in v for y in v if x < y and
                 (x+y) % 2 == 1 and (x+y+1)//2 in e]
        if len(e) == 6:
            assert (len(v), len(edges)) == (3, 1)
            frozen += 1
        for odd in fibers:
            if odd & ~allowed or any(odd & pair == pair for pair in edges):
                continue
            size = len(e)+odd.bit_count()
            if size > best:
                best, count, witnesses = size, 0, set()
            if size == best:
                count += 1
                witnesses.add((len(e), odd.bit_count()))
    assert (frozen, best, count, witnesses) == (7, 9, 62, {(4, 5), (5, 4)})
    return frozen, best, count


def localization_checks():
    rng = Random(20261211)
    cases = nonzero = gain = 0
    for h in (23, 48, 101, 127, 257):
        roots = [exp(-2j*pi*j/h) for j in range(h)]
        q = isqrt(h)
        for t in (1, h//2, h//3, h-1):
            step = min(range(1, q+1), key=lambda d: min((t*d) % h, (-t*d) % h))
            assert min((t*step) % h, (-t*step) % h)*q <= h
            for trial in range(4):
                s = min(q, 1+trial)
                if trial == 0:
                    points = {x for x in range(h) if (t*x) % h < h//6}
                elif trial == 1:
                    points = {x for x in range(h) if rng.randrange(4)==0}
                elif trial == 2:
                    points = set(range(h//3, h))
                else:
                    points = set(range(h))
                mean = len(points)/h
                cell_character = 0j
                deviations = 0
                max_density = 0
                cells = []
                for residue in range(step):
                    progression = list(range(residue, h, step))
                    assert len(progression) >= q
                    for i in range(len(progression)//s):
                        last = i+1 == len(progression)//s
                        block = progression[i*s:None if last else (i+1)*s]
                        assert s <= len(block) < 2*s
                        cells.extend(block)
                        density = len(points.intersection(block))/len(block)
                        max_density = max(max_density, density)
                        cell_character += density*sum(roots[(t*x) % h] for x in block)/h
                        deviations += sum(abs((x in points)-density) for x in block)/h
                assert sorted(cells) == list(range(h))
                original = sum(roots[(t*x) % h] for x in points)/h
                assert deviations <= 2*mean+1e-12
                assert abs(original-cell_character) <= 4*pi*s/q*deviations+1e-12
                assert abs(cell_character) <= max_density-mean+1e-12
                assert max_density-mean+1e-12 >= abs(original)-8*pi*mean*s/q
                cases += 1
                nonzero += abs(original)>1e-8
                gain += max_density > mean+1e-10
    assert nonzero > 0 and gain > 0
    return cases


def iteration_checks():
    cases = 0
    for den in (16, 64, 128):
        eps = Fraction(1, den)
        for denominator in (9, 64, 1024, 8192):
            a = Fraction(1, denominator)
            c = Fraction(1, 2)-2*eps
            if a <= eps/8:
                assert Fraction(1, 2)-3*a/4-eps/4 >= Fraction(1, 2)-eps
                nxt = a*(1+c*a)
                assert 1/a - 1/nxt >= c/(1+c*eps/8)
            else:
                assert min(a/6, (Fraction(1, 4)-eps/4)*a*a)-a*a/32 >= a*a/16
                nxt = a*(1+a/16)
                assert 1/a - 1/nxt >= Fraction(1,17)
            cases += 1
    return cases


if __name__ == '__main__':
    assert sys.flags.optimize == 0, "run checks without -O"
    print("Parity certificates and sets with two positive bounds:", parity_checks())
    print("Saturated fibers, interval maximum and extremizers:", matching_check())
    print("Complete interval tilings checked:", localization_checks())
    print("Rational gain and reciprocal estimates checked:", iteration_checks())
