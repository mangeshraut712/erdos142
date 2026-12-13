"""Check U42--U43 and B18--B19 parameter balances offline.

These are finite calculations for the rank, width and sampling estimates.
The asymptotic constants of U33 are not inferred from examples.
"""

from collections import Counter
from fractions import Fraction as F
import json
from math import ceil, exp, floor, isclose, log, log1p, sqrt


def exponents():
    # Track powers of L and log L separately for each U41 rank/gain ratio.
    w = F(10, 3), -F(1, 3)
    u = F(2, 3), F(1, 3)
    assert (4-u[0], -u[1]) == w
    assert (2+2*u[0], 2*u[1]-1) == w
    assert F(13, 4) < w[0] and 2*u[0] < 2
    # Optimizing the number of independent prime-power labels.
    e, f = F(3, 16), -F(1, 8)
    assert (e/(1-e), f/(1-e)) == (F(3, 13), -F(2, 13))
    assert 1-1/(1-e) == -F(3, 13)
    assert F(3, 13) > F(1, 5)


def stopping_checks(stats):
    # Model all three U41 choices in units of the constants in their costs.
    for power in range(18, 61, 2):
        L = 2**power
        log_l = log(L)
        W = L**(10/3)/log_l**(1/3)
        u = L**(2/3)*log_l**(1/3)
        assert isclose(W*u, L**4)
        assert isclose(L*L*u*u/log_l, W)
        assert u*u*log_l < L*L
        for log_d in (L**2/8, L**2, L**2*log_l, L**4):
            largest = min(L, sqrt(log_d/log_l))
            assert largest**2*log_l <= log_d*1.000001
            for target in (0, log_l, u/2, u, largest, L):
                U = max(target, u)
                assert U <= L
                size = W*(log_d+target*target*log_l)
                assert W*U*U*log_l <= 8.0001*size
                # Ceil the grid dimension and bound log ceil(D**(1/t))
                # above by log 2 + (log D)/t, avoiding huge integers.
                dim = ceil(U)
                log_side = log(2)+log_d/dim
                assert log_side + dim*(log(2)+log_side) <= 4*log_d
                assert 3*U-log(3) > log(1.01)+dim*log(2)+log1p(2.0**(-dim))
                for local in (L**0.5, L, 3*L):
                    lu = local**(2/3)*log(local)**(1/3)
                    for gain, cost in ((lu/2, local**4),
                                       (log(1.05), local**(13/4)),
                                       (log(local)/8, local**2*lu**2)):
                        assert cost <= 1000*W*gain
                        # Charge preceding steps by their total gain,
                        # then the final step in full even if it jumps far.
                        rank = 4000*W*U + cost
                        assert rank <= 4100*W*U
                        pressure = rank*(log_side+U*log_l)
                        assert pressure <= 50000*size
                        stats["prospective_rank_bounds"] += 1
                stats["targets_below_u"] += target < u
                stats["grid_costs"] += 1


def sampling_checks(stats):
    # Use logarithmic variables Y=log log P. Scale the lower estimate
    # c' J(P)t^(3/16) in the proof of B18 to c'=1 in this comparison.
    b = 1/100
    b0 = (b/2)**(13/16)
    assert (b/2)**(3/16) > 2*b
    for power in range(96, 385, 8):
        y = 2.0**power
        j = y**(3/16)/log(y)**(1/8)
        v = y**(3/13)/log(y)**(2/13)
        assert isclose(v, j**(16/13))
        for lam in (log(2), log(16), sqrt(b0*j), 0.99*b0*j, b0*j):
            raw = b*v/lam**(16/13)
            assert raw >= 1.9999999
            # Evaluate the boundary identity b*(J/(b0*J))^(16/13)=2
            # exactly when rounding error would change the floor.
            draws = 2 if lam == b0*j else floor(raw)
            assert raw/2 <= draws*1.000001 <= raw*1.000002
            assert log(draws*y/2) <= 2*log(y)
            exponent = v/lam**(3/13)
            assert draws*lam <= b*exponent*1.000001
            assert j*draws**(3/16) >= (b/2)**(3/16)*exponent*0.999999
            assert j*draws**(3/16)-draws*lam >= b*exponent
            # log((t ell + ell exp(ell))/log P) < log(kappa/2).
            assert log(y/2)+log(draws+1)-y/2 < -lam
            stats["lcm_parameter_checks"] += 1
            if lam < log(16):
                continue
            log_gamma = log(16)-lam
            gamma = exp(log_gamma)
            assert 0 <= gamma <= 1
            assert log(8*(1+gamma))-log_gamma <= lam*1.000001
            assert y+log_gamma > y/2+log(10)
            assert exponent >= j
            stats["varying_separations"] += 1
    for n in range(1, 1001):
        gamma = F(1, n)
        kappa = gamma/(2*(1+gamma))
        assert (1+gamma)*(1-kappa) == 1+gamma/2
        assert 4/kappa <= 16/gamma
        stats["order_exponents"] += 1


def main():
    exponents()
    stats = Counter()
    stopping_checks(stats)
    sampling_checks(stats)
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run these checks without Python optimization.")
    print(json.dumps(main(), sort_keys=True))
