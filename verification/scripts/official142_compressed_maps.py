"""Independent finite checks for (I7)-(I9), using only the standard library.

The modular computations are exact. The asymptotic budget examples use
floating-point logarithms. Finite checks do not prove the limiting estimate.
"""
import json
from itertools import product
from math import factorial, gcd, log

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def dist(x, modulus):
    """Numerator of the distance of x/modulus to the nearest integer."""
    return min(x % modulus, -x % modulus)


def check():
    tests = bad = success = maps = 0
    for B in (3, 4, 5, 6):
        C = factorial(B)
        M = C // (C & -C) * 100003
        inv2 = pow(2, -1, M)
        assert gcd(C, M) > 1
        J = range(-M // (100*C) + 1, M // (100*C) + 1)

        # The two possible linear parts come from f and g in (U13).
        for a in (C, inv2*C):
            images = {(114+a*x) % M for x in J}
            assert len(images) == len(J)
            maps += 1
            for x, y in product(J, repeat=2):
                z = 2*y-x
                if z in J and x != y:
                    assert (114+a*x) % M != (114+a*z) % M
                    assert (a*x+a*z-2*a*y) % M == 0
                    success += 1
        assert (C*(M // gcd(C, M))) % M == 0

        for k in range(1, B+1):
            # All roots for a fixed right side, including nonunit division.
            assert C % k == 0
            for v in (-3, 2, 5):
                a = v*k
                for j in range(gcd(k, M)):
                    root = (v+M // gcd(k, M)*j) % M
                    assert (k*root-a) % M == 0
                    for x in J:
                        assert ((C // k)*a*x-C*root*x) % M == 0
                        assert dist(C*root*x, M)*10 <= M
                        bad += int(dist(root*x, M)*10 > M)
                        tests += 1
    assert bad

    params = 0
    for eta in (0.01, 0.1, 0.23, 0.249):
        for logL in (800, 1200, 2600):
            rho = 1e-5
            # k_*^2 w_* bound, (H6) exponent and (H5) error margin.
            assert 257**2 / 2**20 < 1
            assert 2+256*(log(16/rho)/logL-1/16) < -3
            assert 1-1/100-8/100-5/20 > 1/2
            # Factorial shrinkage and rank exponents in the exceptional step.
            assert abs((1-4*eta)-(1-3*eta-eta)) < 1e-12
            assert abs(4-4*eta-(3-eta+1-3*eta)) < 1e-12
            params += 1

    return dict(independent_transfer_tests=tests, false_without_dilation=bad,
                nonconstant_APs=success, injective_maps=maps, budgets=params)


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True))
