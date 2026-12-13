#!/usr/bin/env python3
"""Exact checks for the weight and the one-doubling comparison."""

from collections import Counter
from fractions import Fraction as F
from math import ceil
import json


class Quad:
    """a+b*w, where w=(sqrt(5)-1)/2 and w*w=1-w."""

    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)

    def __add__(self, other):
        if not isinstance(other, Quad):
            other = Quad(other)
        return Quad(self.a+other.a, self.b+other.b)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        if not isinstance(other, Quad):
            other = Quad(other)
        return Quad(self.a*other.a+self.b*other.b,
                    self.a*other.b+self.b*other.a-self.b*other.b)

    __rmul__ = __mul__

    def inverse(self):
        norm = self.a**2-self.a*self.b-self.b**2
        return Quad((self.a-self.b)/norm, -self.b/norm)

    def sign(self):
        # 2(a+b*w)=(2a-b)+b*sqrt(5).
        c, d = 2*self.a-self.b, self.b
        if not d:
            return (c > 0)-(c < 0)
        if d < 0:
            return -(-self).sign()
        if c >= 0:
            return 1
        return 1 if c*c < 5*d*d else -1


w = Quad(0, 1)
phi = 1+w
v = 1-w


def weight(t):
    if (t-v).sign() <= 0:
        return Quad(1)
    if (t-w).sign() <= 0:
        return w+t
    return 1+v*t


def certificate(counts):
    assert (w*w-v).sign() == (phi*w-1).sign() == 0
    assert (w+v-1).sign() == (2*w-1-v*w).sign() == 0
    # These are all knots of g(t) and g({phi*t}), including the
    # left limit at w, where the fractional part jumps from one to zero.
    knots = [Quad(0), v*w, v, w, Quad(1)]
    for lower, upper in zip(knots, knots[1:]):
        assert (upper-lower).sign() == 1
        step = 1 if (lower-w).sign() >= 0 else 0
        for t in (lower, upper):
            residue = phi*t-step
            assert residue.sign() >= 0 and (1-residue).sign() >= 0
            assert (phi*weight(t)-weight(residue)-t).sign() >= 0
            assert (weight(t)-t-v).sign() >= 0
            counts["affine_endpoints"] += 1
    assert (weight(Quad(1))-weight(Quad(0))).sign() == 1
    for slope in (Quad(0), Quad(1), v):
        assert slope.sign() >= 0 and (1-slope).sign() >= 0


def exact_profile(k, limit):
    masks = [sum(1 << (i+j*d) for j in range(k))
             for d in range(1, limit)
             for i in range(limit-(k-1)*d)]
    r = [0]*(limit+1)
    for a in range(1 << limit):
        i = a.bit_length()
        if a.bit_count() > r[i] and not any(a & b == b for b in masks):
            r[i] = a.bit_count()
    for i in range(1, limit+1):
        r[i] = max(r[i], r[i-1])
    return r


def check_compare(r, counts):
    rates = [Quad(0)]
    for n in range(1, len(r)):
        best = Quad(0)
        for z in range(n+1):
            t = F(z, n)
            excess = (r[z]-t*r[n])/n
            trial = weight(Quad(t)).inverse()*excess
            if (trial-best).sign() > 0:
                best = trial
        rates.append(best)
    for n in range(1, (len(r)+1)//2):
        e = 2*r[n]-r[2*n]
        for m in range(n, 2*n+1):
            x = F(m, n)
            if (x-phi).sign() < 0:
                continue
            rhs = (1-v*(x-phi)*F(1, 4))*rates[n]+F(e, m)
            assert (rhs-rates[m]).sign() >= 0
            counts["comparisons"] += 1
            if not e:
                counts["zero_error_comparisons"] += 1


def main():
    counts = Counter()
    certificate(counts)
    for k in (3, 4, 5):
        check_compare(exact_profile(k, 16), counts)
    for j in (2, 7, 13):
        check_compare([ceil(F(n, j)) for n in range(65)], counts)
    print(json.dumps({"status": "ok", **counts}, sort_keys=True))


if __name__ == "__main__":
    main()
