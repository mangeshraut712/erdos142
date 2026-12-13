"""Rational unit-vector tests of the scale-change identities in suffix.tex."""
from fractions import Fraction as F
import json
import sys

if not __debug__:
    sys.exit("Assertions must be enabled.")


def weight(t, j):
    return t / ((t+j)*(t+j+1))


def test(s, scale, horizon):
    """Shift the cut to zero and test each singleton up to the horizon."""
    a = [s/(s+j) for j in range(horizon+2)]
    v = [x/(1+(scale-1)*x) for x in a]
    q = [weight(scale*s, j)/weight(s, j) for j in range(horizon+1)]
    tail = [F(1)] + [scale*(scale-1)*v[j-1]*v[j] for j in range(1, horizon+2)]
    coefs = [q[0]] + [a[j]*(q[j]-q[j-1]) for j in range(1, horizon+1)]
    deriv = [-a[1]] + [a[j]*(a[j-1]-a[j+1]) for j in range(1, horizon+1)]
    assert sum(coefs)+tail[-1] == 1
    assert sum(deriv)+a[horizon]*a[horizon+1] == 0
    for j, coef in enumerate(coefs):
        assert coef == tail[j]-tail[j+1]
        if j and scale == 2 and s >= 100:
            assert 0 <= coef <= 5*a[j]**2/(s+j+1)
            assert tail[j] <= F(101, 100)*2*a[j]**2/(1+a[j])**2
        if j and scale == F(1, 2):
            assert -coef >= a[j]**2/(2*(s+j))
        # The basis test for every singleton implies the formulas by linearity
        # for every finite set supported on these sites.
        vals = [weight(s+i, j-i) for i in range(j+1)]
        assert sum(x*y for x, y in zip(coefs, vals)) == weight(scale*s, j)
        assert sum(x*y for x, y in zip(deriv, vals)) == weight(s, j)*(1-a[j]-a[j+1])


c = F(101, 100)
assert F(141, 100)**2 < 2
assert 2*(F(141, 100)*F(199, 200)-1)-c*F(2, 3) >= F(1, 8)
assert F(2, 3)*(1-c/2) >= F(1, 8)
assert 8*F(2, 3) <= 6 and 8*F(13, 3) <= 35
assert (3*6+35) == 53
assert 3**2*24*8**2 <= 160**2
horizon = 48
rows = 0
for t in [F(1, 7), F(1), F(11, 2), F(100), F(301, 3), F(10**5)]:
    for cut in [0, 1, 9, 75]:
        for scale in [F(1, 5), F(1, 2), F(1), F(2), F(9, 2)]:
            test(t+cut, scale, horizon)
            rows += 1
print(json.dumps({"rows": rows, "basis_tests": rows*(horizon+1),
                  "max_singleton_offset": horizon}, indent=2))
