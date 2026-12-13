"""Exact interpolation, complete-sum and interval-majorant checks for (E2)."""
from collections import Counter
from cmath import exp
from fractions import Fraction
from itertools import product
from math import ceil, gcd, lcm, log, pi
import json


def monomials(point):
    return (1,) + tuple(point) + tuple(a*b for i, a in enumerate(point) for b in point[i:])


def quadratic_hessian(coeffs, n):
    h = [[0]*n for _ in range(n)]
    tail = iter(coeffs[n+1:])
    for i in range(n):
        for j in range(i, n):
            h[i][j] = h[j][i] = next(tail)*(2 if i == j else 1)
    return h


def determinant(matrix):
    if not matrix:
        return 1
    return sum((-1)**i*entry*determinant([row[:i]+row[i+1:] for row in matrix[1:]])
               for i, entry in enumerate(matrix[0]))


def integer_kernel(rows):
    reduced = [list(map(Fraction, row)) for row in rows]
    pivots = []
    columns = len(rows[0])
    for c in range(columns):
        r = len(pivots)
        k = next((i for i in range(r, len(rows)) if reduced[i][c]), None)
        if k is None:
            continue
        reduced[r], reduced[k] = reduced[k], reduced[r]
        reduced[r] = [v/reduced[r][c] for v in reduced[r]]
        for i, row in enumerate(reduced):
            if i != r:
                reduced[i] = [x-row[c]*y for x,y in zip(row, reduced[r])]
        pivots.append(c)
    basis = []
    for j in range(columns):
        if j in pivots:
            continue
        vector = [Fraction(0)]*columns
        vector[j] = Fraction(1)
        for i, c in enumerate(pivots):
            vector[c] = -reduced[i][j]
        scale = lcm(*(v.denominator for v in vector))
        basis.append(tuple(int(scale*v) for v in vector))
    return basis


def quadratic(coeffs, point):
    return sum(k*t for k,t in zip(coeffs, monomials(point)))


def interpolation_checks():
    grids = [((7, 8), (0, -3, 5, 3, -5, 4)),
             ((5, 5, 5), (0, 0, -5, -4, 2, 1, -2, 3, 2, 5))]
    trials = 0
    for sizes, coeffs in grids:
        dimension = len(sizes)
        levels = {}
        for x in product(*(range(m) for m in sizes)):
            levels.setdefault(quadratic(coeffs, x), []).append(x)
        for level in sorted(levels.values(), key=len, reverse=True)[:4]:
            rows = [monomials(x) for x in level]
            basis = integer_kernel(rows)
            assert basis and all(quadratic(b, x) == 0 for b in basis for x in level)
            for weights in product(range(dimension+1), repeat=len(basis)):
                candidate = tuple(sum(w*a for w,a in zip(weights, col)) for col in zip(*basis))
                if determinant(quadratic_hessian(candidate, dimension)):
                    break
            else:
                raise AssertionError('grid interpolation did not yield a nonsingular quadratic')
            assert all(quadratic(candidate, x) == 0 for x in level)
            trials += 1
    return trials


def complete_sum_checks():
    trials = 0
    for coeffs, n in [((1, 3, -4, 2, 3, 4), 2),
                      ((3, 2, 4, 1, 1, 1, 2, 2, 2, 4), 3)]:
        det = determinant(quadratic_hessian(coeffs, n))
        assert det
        for p in (3, 5, 7):
            if gcd(abs(det), p) != 1:
                continue
            field = list(product(range(p), repeat=n))
            for a in (1, p-1):
                for shift in field:
                    coeff_counts = Counter((a*quadratic(coeffs, x)+sum(s*t for s,t in zip(shift,x))) % p
                                           for x in field)
                    corr = [sum(coeff_counts[t]*coeff_counts[(t+h) % p] for t in range(p))
                            for h in range(p)]
                    # This exact integer identity implies squared magnitude p^n
                    # at every nontrivial p-th root, because sum(root^j)=0.
                    assert corr[0] - p**n == corr[1] and len(set(corr[1:])) == 1
                    trials += 1
    return trials


def majorant_checks():
    trials = 0
    for m, v, p in product((3, 9, 17, 31), (2, 4, 8), (3, 5, 11)):
        h = ceil(m/v)
        interval = Counter(j % p for j in range(m+h-1))
        weights = [Fraction(sum(interval[(x+j) % p] for j in range(h)), h) for x in range(p)]
        multiplicity = Counter(j % p for j in range(m))
        assert all(weights[x] >= multiplicity[x] for x in range(p))
        assert sum(weights) == m+h-1
        # The nonzero Fourier mass also obeys the elementary geometric bound.
        mass = 0.
        for t in range(1, p):
            ft = abs(sum(w*exp(2j*pi*t*x/p) for x,w in enumerate(weights)))/p
            residue = min(t, p-t)
            bound = min((m+h-1)/p, 1/(2*residue))*min(1, p/(2*h*residue))
            assert ft <= bound + 1e-12
            mass += ft
        assert mass <= 3+2*log(v+1)
        exact_box = sum((x*x+3*x*y+4*y*y+1) % p == 0 for x,y in product(range(m),repeat=2))
        weighted_count = sum(weights[x]*weights[y] for x,y in product(range(p),repeat=2)
                             if (x*x+3*x*y+4*y*y+1) % p == 0)
        assert weighted_count >= exact_box
        trials += 1
    return trials


if __name__ == '__main__':
    print(json.dumps({'interpolated_nonsingular_levels':interpolation_checks(),
                      'exact_twisted_gauss_sums':complete_sum_checks(),
                      'periodized_box_majorants':majorant_checks()}, indent=2))
