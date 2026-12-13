"""Exact wrap and midpoint checks for Sections 2–4 of family.tex, adapted from the preceding checkpoint.

Work on a superset of each floor in the last two coordinates. Ignore the input
sets and the low-row gap and deletion, and use W <= 1 in Q. The assertions test
the implications used in the geometric case split. They do not evaluate the
convex potential, infer existence in the smaller sets, or check the volumes.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import gcd, lcm
import sys

if not __debug__:
    sys.exit("Run with assertions enabled, without -O.")

E = F(1, 10**10)
CUTS = ((491, 1497, -80), (556, 1422, -11), (672, 1162, 0), (500, 1000, 0))  # last is initialization


class Form(tuple):
    """Affine coefficients against (t_x, w_x, t_z, w_z, v_x, v_z, 1)."""
    def __add__(self, other):
        if not isinstance(other, Form):
            other = (0, 0, 0, 0, 0, 0, other)
        return Form(x+y for x, y in zip(self, other))

    def __mul__(self, scalar):
        return Form(scalar*x for x in self)

    def __neg__(self):
        return self * (-1)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    __radd__ = __add__
    __rmul__ = __mul__


TX, WX, TZ, WZ, VX, VZ = [Form(int(i == j) for j in range(7)) for i in range(6)]


def insert(rows, row, strict):
    # Each integer row represents a form >= 0 or, with strict=True, > 0.
    divisor = gcd(*row) or 1
    key = tuple(x//divisor for x in row)
    rows[key] = strict or rows.get(key, False)


def feasible(constraints):
    """Fourier–Motzkin elimination over the reals, retaining open faces."""
    rows = {}
    for form, strict in constraints:
        scale = lcm(*(x.denominator for x in form))
        insert(rows, tuple(int(x*scale) for x in form), strict)
    for n in range(6, 0, -1):
        if any(not any(v[:-1]) and v[-1] < int(strict) for v, strict in rows.items()):
            return False
        # Eliminate the variable creating the fewest new pairs of bounds.
        i = min(range(n), key=lambda j: sum(v[j] > 0 for v in rows)
                * sum(v[j] < 0 for v in rows))
        lower, upper, new = [], [], {}
        for row, strict in rows.items():
            a, rest = row[i], row[:i]+row[i+1:]
            if a == 0:
                insert(new, rest, strict)
            elif a > 0:
                lower.append((a, rest, strict))
            else:
                upper.append((-a, rest, strict))
        # Combine a*x+u and -b*x+v with weights b,a > 0. Every lower
        # bound must meet every upper bound. A one-sided bound can be dropped.
        for a, u, left_open in lower:
            for b, v, right_open in upper:
                insert(new, tuple(b*x+a*y for x, y in zip(u, v)), left_open or right_open)
        rows = new
    return all(row[0] > 0 if strict else row[0] >= 0 for row, strict in rows.items())


def coordinates(part, t, w, v, b, m, tilt, rows):
    rows.extend([(1+v, False), (1-v, False)])
    b = b + tilt*v
    if part == 'H':
        rows.extend([(t, False), (3-t, True), (w-1-E, False),
                     (3-w, True), (t-b-m*(w-2), False)])
        return t, w, None
    tau = t - 2*(part.endswith('+'))
    omega = w - 2*(part == 'Q')
    raw = b + m*omega
    if part in ('C', 'C+'):
        rows.append((raw-2, False))
        h = tau-1
    else:
        rows.append((2-raw, True))
        h = 1+tau-raw
    for form, cap in ((tau, 2), (omega, 1), (h, 1)):
        rows.extend([(form, False), (cap-form, True)])
    if part == 'Q':
        rows.extend([(1-E-tau, False), (F(1, 2)-omega, True), (1-E-h, False)])
    return tau, omega, h


def check():
    assert feasible([(TX, False), (-TX, False)])
    assert not feasible([(TX, False), (-TX, True)])
    assert not feasible([(TX-WZ, True), (WZ-TX, False)])
    # Other cuts lie strictly below the ceiling throughout the low region.
    assert all(b+m+abs(tilt)<2000 for b,m,tilt in CUTS[1:])
    counts = Counter()
    for cut, (b, m, tilt) in enumerate(CUTS):
        parts = ['H', 'L', 'L+'] + (['Q'] if cut == 2 else ['C','C+'] if cut == 0 else [])
        for labels in product(parts, repeat=3):
            X, Y, Z = labels
            # Endpoint sums minus twice the center are in (-8,8).
            for p, q in product((-1, 0, 1), repeat=2):
                counts['tested'] += 1
                case = cut, labels, p, q
                ty = (TX+TZ-4*p)*F(1, 2)
                wy = (WX+WZ-4*q)*F(1, 2)
                rows = []
                x, y, z = [coordinates(label, t, w, v, F(b, 1000), F(m, 1000), F(tilt, 1000), rows)
                           for label, (t, w, v) in zip(labels, ((TX, WX, VX), (ty, wy, (VX+VZ)*F(1,2)), (TZ, WZ, VZ)))]
                if not feasible(rows):
                    continue
                counts['feasible'] += 1

                def impossible(form, strict):
                    counts['extra_guards'] += 1
                    assert not feasible(rows + [(form, strict)]), (case, form, strict)

                if 'Q' not in labels and q == 1:
                    assert X == Z == 'H' and Y != 'H', case
                if X == Y == Z == 'H':
                    counts['HHH'] += 1
                    assert q == 0, case
                elif Y == 'H':
                    counts['mixed_H_center'] += 1
                elif X == Z == 'H':
                    # A forbidden positive wrap in the input block at tau_y < 1.
                    counts['HH_endpoints'] += 1
                    assert p + (Y.endswith('+')) == 1 and q + (Y == 'Q') == 1, case
                    impossible(y[0]-1, False)
                elif 'H' not in (X, Z):
                    counts['YYY'] += 1
                    assert not any(x[1]+z[1]-2*y[1]), case
                    delta=x[0]+z[0]-2*y[0]
                    if any(delta):
                        assert not any(delta+2) and cut==0, case
                        counts['negative_tau_wrap'] += 1
                    else:
                        assert (X == 'Q') == (Z == 'Q') and X.endswith('+') == Z.endswith('+'), case
                        if cut==2:
                            assert not any(x[2]+z[2]-2*y[2]), case
                else:
                    t, w, part, other = ((TX, WX, Z, z) if X == 'H' else (TZ, WZ, X, x))
                    if part == 'Q':
                        counts['mixed_Q'] += 1
                        assert not any(t+other[0]-2*y[0]), case
                        assert not any(w+other[1]-2*y[1]-2), case
                        impossible(1+other[2]-2*y[2], True)
                    else:
                        counts['mixed_L'] += 1
                        assert not any(w+other[1]-2*y[1]), case
                        impossible(F(1, 2)-y[1], True)
                        impossible(E/2 + other[1] - y[1], True)
    assert counts['tested'] == 9*(2*3**3+4**3+5**3)
    return dict(status='PASS', cuts_per_thousand=CUTS, gap=str(E), **counts)


if __name__ == '__main__':
    print(json.dumps(check(), indent=2, sort_keys=True))
