"""Numerical tests for the two forecast regimes, using only standard Python.

Sample large schedules, stages and penalty levels in 80-digit arithmetic.
Bound floor(q_raw) between q_raw/2 and q_raw. Independently iterate a
dimensionless scalar recurrence on smaller examples. The finite checks
do not prove the recurrence or the asymptotic density bound.
"""
from collections import Counter
from decimal import Decimal as D, MAX_EMAX, MIN_EMIN, ROUND_CEILING, localcontext
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def ceil(x):
    return int(x.to_integral_value(rounding=ROUND_CEILING))


def stages(p, stats):
    s, L = p.ln(), p.exp()
    H, R = D("1e9")*L*L, L/(D("1e20")*p)
    cap = L/D("1e50")
    t = ceil((p-D(10).ln())/D(2).ln())
    assert t <= p/D(2).ln()
    cut = (1000*R).ln()
    assert cut < p and min(cap,R) > p

    def penalty(z):
        if z <= cut:
            return z.exp()/1000
        return R*(1+z-cut)

    # Here z = 10 p (D/H - 0.45) - j. First test at D/H=0.7.
    assert penalty(D("2.5")*p-t) > D(".05")*p*R > cap
    assert penalty(-D("4.49")*p) < D(".001")
    assert (L/(2*D("1e50"))) > p
    # For the terminal truncation, t=e^10 is fixed and F <= td.
    assert 10*D(10).exp()**2 < p
    stats["height_schedules"] += 1

    for j in (0, 1, t//2, t-2, t-1):
        u = L*D(2)**(-j)
        next_u = max(D(10), u/2)
        assert 10 < u <= L and u/2 <= next_u < u
        assert (next_u == 10) == (j == t-1)
        assert H*u <= 2*H*next_u
        stats["sampled_stages"] += 1
        for z in (-4*p, -s, (D(1000)/p).ln(), D(1000).ln(),
                  (999*p).ln(), (1001*p).ln(), (2000*p).ln(),
                  (1000*p**8).ln(), cut-1, cut, cut+D(".5"),
                  cut+1, cut+cap/(2*R), (500*u).ln()):
            frac = D(".45")+(z+j)/(10*p)
            E = penalty(z)
            if E > min(u, cap):
                continue
            assert 0 <= frac < D(".7")
            assert 1+E <= 2*u
            A = min(E, R)
            assert penalty(z)-penalty(z-1) >= D(".63")*A
            stats["tangent" if z > cut else "exponential"] += 1

            if E <= p:
                eps = D("1e-8")/p**4
                raw = D("1e-13")*H/(u*p**6)
                x = H/(p**5*(1+A).sqrt())
                stats["small_penalty"] += 1
            else:
                eps = D("1e-8")
                raw = D("1e-13")*H/(u*p*(1+A))
                x = H/(p*(1+A).sqrt())
                stats["large_penalty"] += 1
            # Use both ends of the bracket instead of converting q to int.
            assert raw > 2 and x < H
            assert x > 1000*u*raw
            assert (1+E)*raw*x/(2*H) > p**3
            assert (1+E)*x*x/(H*u) > p**3
            assert x*x/(H*u) <= D("3e21")*eps*raw/2
            assert eps*raw/2 > 100*((10000/eps**2).ln()+1)
            assert raw*u > (1000/eps).ln()
            # The derivative in z is min(E,R). A forward step dz<1/2
            # increases the derivative by at most a factor of two.
            r = 20*raw*u/H
            dz = 10*p*r
            assert frac+r < 1 and dz < D(".5")
            assert r/1000+2*A*dz < eps/10
            cost = 1+(s+(1+A).ln())/(1+E)
            if E <= p:
                degree = int(p.sqrt())
                assert 32*degree**2/p**2 < D(".01")
                assert D(degree).ln() > s/3
                assert cost <= 7*D(degree).ln()
                defect = 1/p**2
            else:
                assert cost <= 2
                defect = D(".5")
            m = ceil(100/eps)
            kept = (1-D("2e-8")/D(m)**3)*(1-2*eps-28*eps/defect)
            assert -kept.ln()+eps/10 < 100*eps/defect
            assert -kept.ln()+eps/10 < D("1e-6")/p**2+D(".63")*A
            stats["q_brackets"] += 1


def tangent(stats):
    # cap/R = p/10^30. At p>10^30, L=e^p exceeds even the largest
    # Decimal exponent. Normalize penalties by R and set u=L. The tangent
    # starts at z=log(1000R), and a is the distance past this point.
    for k in (31, 33, 36):
        p = D(10)**k
        cap = p/D("1e30")
        cut = p-D("1e17").ln()-p.ln()
        for a in (D(".5"), D(1), D(2), cap/2, cap-1):
            z = cut+a
            assert z+p/D(2).ln() < D("2.5")*p
            E = 1+a
            prev = a if a >= 1 else (a-1).exp()
            assert 1 < E <= cap and E-prev > D(".63")
            # A=R, R <= 1+A <= 2R, H/(u p R)=10^29.
            raw_lower = D("1e-13")*D("1e29")/2
            eps = D("1e-8")
            assert eps*raw_lower/2 > 100*((10000/eps**2).ln()+1)
            stats["normalized_tangent_levels"] += 1


def recurrence(stats):
    # Test e/H with a drop c*(1+E)/u times the squared excess over C*x/H.
    for p, u, E, c, C in product(map(D, (4, 16)), map(D, (5, 21)),
                                  map(D, (0, 1, 4)), map(D, (".01", ".25")),
                                  map(D, (1, 5))):
        x = 1/(p*(1+E).sqrt())
        n = ceil(3*u/x)
        slope = c*(1+E)/u
        e, total = D(1), D(0)
        for i in range(n):
            z = max(D(0), e-C*x)
            assert 0 <= z <= 1/(1+slope*i)
            total += e
            e -= slope*z*z
            stats["recurrence_steps"] += 1
        assert total <= n*C*x+1+(1+slope*n).ln()/slope
        stats["recurrence_runs"] += 1


def main():
    stats = Counter()
    with localcontext() as ctx:
        ctx.prec, ctx.Emax, ctx.Emin = 80, MAX_EMAX, MIN_EMIN
        for k in (14, 15, 16):
            stages(D(10)**k, stats)
        tangent(stats)
        recurrence(stats)
    print(json.dumps(stats, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
