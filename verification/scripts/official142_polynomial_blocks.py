"""Finite checks for polynomial folding and squared digit lifting."""

from fractions import Fraction
from itertools import product
from math import comb, factorial, gcd, prod
import json


def differences(word, order):
    values = list(word)
    for _ in range(order):
        values = [b-a for a, b in zip(values, values[1:])]
    return values


def check_stencils():
    for degree in range(1, 100):
        sign_row = [(-1)**(degree+1-j)*comb(degree+1, j) for j in range(degree+2)]
        stencil = [a+b for a, b in zip([0]+sign_row, sign_row+[0])]
        bound = comb(degree+1, (degree+1)//2)
        assert sum(max(0, a) for a in stencil) == bound
        assert sum(stencil) == 0
    checked = aliases = 0
    for degree, q, length in ((2, 9, 6), (2, 19, 8), (3, 9, 8), (3, 16, 7)):
        bound = comb(degree+1, (degree+1)//2)
        for initial in product(range((q+bound-1)//bound), repeat=degree+1):
            # Each integral initial word extends uniquely on the finite grid.
            delta = [differences(initial, j)[0] for j in range(degree+1)]
            word = [sum(a*comb(t, j) for j,a in enumerate(delta) if j<=t)%q
                    for t in range(length)]
            if any(bound*x >= q for x in word):
                continue
            high = differences(word, degree+1)
            assert all(x%q == 0 for x in high)
            assert all(x+y == 0 for x,y in zip(high,high[1:]))
            lifted = [(-2)**(degree+1)*x-high[0]*(-1)**j for j,x in enumerate(word)]
            assert not any(differences(lifted, degree+1))
            aliases += high[0] != 0
            checked += 1
    assert aliases
    return checked, aliases


def check_mean_bound():
    # Complete polynomials of fixed small denominator: squared mean bounded
    # by the differenced linear resonance probability, also for nonunits.
    from cmath import exp
    from math import pi
    total = 0
    for q in range(2, 20):
        roots = [exp(2j*pi*n/q) for n in range(q)]
        for degree in (2,3):
            for top in range(1,q):
                leading = factorial(degree)*top
                probability = sum((leading*prod(ds))%q == 0
                                  for ds in product(range(q), repeat=degree-1))/q**(degree-1)
                for low in (0, 1, q//2):
                    mean = sum(roots[(top*n**degree+low*n)%q] for n in range(q))/q
                    assert abs(mean)**(2**(degree-1)) <= probability+1e-10
                    total += 1
    return total


def check_radius():
    # A nonconstant digit polynomial has a nonconstant sum of squares once
    # more than twice its degree many slots are sampled.
    checks = 0
    for a,b,c,d in product(range(-2,3), repeat=4):
        first = [9 + a*j+b*j*j for j in range(6)]
        second = [11 + c*j+d*j*j for j in range(6)]
        squared = [x*x+y*y for x,y in zip(first, second)]
        assert not any(differences(squared, 5))
        assert (len(set(squared)) == 1) == (a==b==c==d==0)
        checks += 1
    # q*y has constant fractional part after folding a shifted prime grid.
    for q in (7,11,13,17):
        for multiplier in (2,4,6):
            assert gcd(multiplier,q)==1
            shift = Fraction(2,5)
            ys = [q*((Fraction(multiplier*a,q)+shift)%1) for a in range(q)]
            assert len({v%1 for v in ys})==1
            assert all(int(v)%q == (multiplier*a+int(q*shift))%q for a,v in enumerate(ys))
    return checks


if __name__ == "__main__":
    words, aliases = check_stencils()
    print(json.dumps({"stencil_degrees": 99, "polynomial_windows": words,
                      "alternating_aliases": aliases, "mean_bounds": check_mean_bound(),
                      "radius_patterns": check_radius()}, sort_keys=True))
