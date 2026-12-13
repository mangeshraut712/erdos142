"""Finite diagnostics for the energy-dependent schedule in upper.md.

The tests use conservative half-order bounds to allow for integer rounding.
They are not a substitute for the uniform asymptotic estimates.
"""
from decimal import Decimal as D, localcontext, MAX_EMAX, MIN_EMIN
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def check_schedule(p, eta):
    L = p.exp()
    H = D("1e50") * L * L
    rc = 100 * L / p
    assert (1000 * rc).ln() < p
    assert D("2.5") * p - (p + D(100).ln()) / D(2).ln() - 1 > D("1.05") * p
    cutoff = L ** eta
    assert cutoff < L / p
    # B is 1 + log b. Endpoints straddle the schedule and tangent cutoffs.
    cases = (D("1.051"), 2 * p, p**3, L ** (eta / 2), cutoff,
             cutoff * D("1.01"), L / (2 * p), L / p,
             2 * L / p, rc, L)
    small = large = 0
    for B in cases:
        if B <= cutoff:
            A = B
            P = max(p, B ** ((1 - eta) / 20))
            eps, d, f = D("1e-8") / P**4, P**5, P.ln().sqrt()
            threshold = 1 / P**2
            assert B * P**10 < L ** ((3 + eta) / 4)
            small += 1
        else:
            A = min(B, L / p)
            P = p
            eps, d, f = D("1e-8"), p, A.ln().sqrt() + p**5 * A / L
            threshold = D(".5")
            assert f * f / A <= 2 * p / cutoff + 2 * p**9 / L
            large += 1
        for u in (B, L):
            assert u <= L and A <= 21 * u
            q0 = D("1e-18") * H / (u * d * A)
            qmin = q0 / 2
            v = (D("1e4") / eps**2).ln()
            assert q0 >= D("1e31") and eps * qmin > 100 * (v + 1)
            x = H * f / (d * A)
            assert u * q0 < x / D("1e18")
            assert qmin * A * x / H > p**3
            assert A * x * x / (H * u) > p**3
            assert u * qmin > 1000 * p
            assert x > 1000 * u and x < H
            assert 20 * u * q0 < H / 10
            assert 200 * p * u * q0 / H < D(".01")
            assert 50 * B * u * q0 / H + 1600 * p * min(B, rc) * u * q0 / H + 4 / L**2 < eps / 10
            assert 28 * eps / threshold + 2 * eps < D(".01")
            # Use a sample multiplier only. The proof chooses C after (K11).
            n0 = D("1e40") * u * d * f
            assert 4 * x / n0 < eps * qmin / 100
            assert (2 + 4 * n0 * A / u).ln() < 200 * f * f / (1 - eta)
    return small, large


def check_rational_bounds():
    count = 0
    for n in range(1, 1001):
        x = F(n, 1000)
        # e^(-x) <= 1/(1+x) and e^y <= 1/(1-y) in these ranges.
        assert 1 / (1 + x) <= 1 - x / 2
        y = x / 2
        assert 1 / (1 - y) <= 1 + 2 * y
        # At score > 0.05, log b > 0.05 and B <= 21 log b.
        b = F(1, 20) + x
        assert 1 + b <= 21 * b
        count += 1
    return count


if __name__ == "__main__":
    print(check_rational_bounds(), "rational comparison checks")
    with localcontext() as ctx:
        ctx.prec, ctx.Emax, ctx.Emin = 80, MAX_EMAX, MIN_EMIN
        totals = [0, 0]
        for log_L in map(D, (10**6, 10**8)):
            for exponent in map(D, (".5", ".9", ".99")):
                tests = check_schedule(log_L, exponent)
                for k in (0, 1):
                    totals[k] += 2 * tests[k]
        print(*totals, "small and large energy schedule checks")
