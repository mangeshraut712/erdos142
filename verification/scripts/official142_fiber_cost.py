"""Independent finite checks for moving penalties, fiber resifting and the iteration budget.

The parameter and variance calculations use exact arithmetic. Exponent comparisons
are rational. Synthetic volume profiles use ordinary logarithms. No finite
check below establishes the asymptotic estimates.
"""
from fractions import Fraction as Q
from itertools import product
from math import ceil, log
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def exponents():
    """Pairs give the exponents in L^a (log L)^b in lexicographic order."""
    def add(*args):
        return tuple(sum(axis) for axis in zip(*args))

    marked, total = (2, 1), (2, 2)
    cap = add(total, (1, 0))
    # Total cost, marked cost, log density gain. The linear dependence on
    # u in the temporary cost cancels against a gain proportional to u.
    branches = [
        ((3, 1), (3, 0), (1, -1)),    # large initial energy
        ((2, 1), (2, 1), (0, 0)),     # temporary cost after dividing by u
        ((2, 2), (2, 1), (0, 0)),     # high terminal case, u of order log L
        ((2, 1), (2, 1), (0, 0)),     # low terminal case
        ((0, 0), (0, 0), (0, 0)),     # bounded cost
    ]
    for h, h0, gain in branches:
        assert h0 <= h < cap
        assert h <= add(total, gain)
        assert h0 <= add(marked, gain)
    assert (3, 1) < cap  # maximum prospective cost, u <= L
    coarse = add(cap, (0, 1))
    fine = add(marked, (1, 0), (1, 0), (0, 1))
    assert coarse < fine == (4, 2)
    powers = [Q(1, fine[0]), -Q(fine[1], fine[0])]
    assert powers == [Q(1, 4), Q(-1, 2)]
    return {"cost_cases": len(branches), "loss_powers": list(map(str, powers))}


def levels():
    """Use rational parameter envelopes. Test both ends of a bracket for p.

    We use L=2^n and 0.69n <= log L <= 0.70n. The barrier height E
    is allowed to vary independently within the cap, giving a larger
    family of inputs than what the exponential formula can realize.
    """
    assert Q(27, 10)**42 > 10**18
    assert Q(45, 100)+Q(1, 10)/Q(69, 100)+Q(1, 10) < Q(7, 10)
    checks = large = late = 0
    c1, c2 = 10**18, 10**20
    assert c2 > 16*c1
    for n in (256, 384, 512, 768, 1024, 2048):
        L = 2**n
        H = 10**9*L**2
        for p in (Q(69*n, 100), Q(70*n, 100)):
            cap = L/(10**50*p)
            assert cap > 1
            # First index at which u_j is p. For this and every smaller
            # j the comparison is made with the exact rational envelope.
            stop = (ceil(L/p)-1).bit_length()
            assert L <= 2**stop*p < 2*L and stop <= 2*p
            assert Q(2, 10**6) < Q(55, 1000)-Q(5, 100)
            for j in (0, 1, 2, 10, stop//2, stop-2, stop-1):
                u = Q(L, 2**j)
                assert p < u <= L and max(u/2, p) >= u/2
                late += j == stop-1
                for E in (Q(0), 1/p**2, 1/p, Q(1, 10), Q(1)-1/p, Q(1),
                          1+1/p, Q(2), cap/2, cap):
                    assert 0 <= E <= cap
                    eps = (1/p+min(1, E))/10**8
                    assert 1/(10**8*p) <= eps <= Q(2, 10**8)
                    raw = H/(10**13*u*(1+E)*p)
                    q = int(raw)
                    assert raw/2 <= q <= raw
                    T = q*u
                    a = eps*q
                    # v=log(100/eps^2). For E>=1 the upper bound 42 is
                    # uniform. In the small E case use log p <= p.
                    if E >= 1:
                        assert raw >= 5*10**45 and q >= 10**45
                        assert a >= 10**37 and eps >= Q(1, 10**8)
                        v_max = 42
                        large += 1
                    else:
                        assert raw >= Q(L, 2*10**4)/p
                        assert a >= Q(L, 4*10**12)/p**2
                        v_max = 42+2*p
                    assert 100*(v_max+1) <= a
                    assert Q(2, L) <= eps/100
                    # At the largest allowed D/H, the extra 20qu fits.
                    # Use exp(z)-1 <= 2z for 0 <= z <= 1.
                    delta = 20*T/H
                    z = 10*p*delta
                    assert Q(7, 10)+delta < 1 and 0 < z <= 1
                    assert z <= Q(2, 10**11)/(1+E)
                    rise = delta/1000 + 2*E*z
                    assert rise <= eps/100
                    # At a later stage use E/e <= E/2. D(Y) >= D
                    # ensures that the saving is at least E/2.
                    assert 100*eps-E/2 <= 1/(10**6*p)
                    assert 60*eps/(1-60*eps) + rise <= 100*eps
                    assert stop/(10**6*p) <= Q(2, 10**6)
                    # Bound the log count from the secant inequality
                    # Pi(D)-Pi(D-x) >= .001(1+E)x/H. At a_*>=a the
                    # upper bound is at most 4a_*/q. Testing the smallest
                    # a_* controls the fixed term 7qu as well.
                    assert 2*(a+v_max)/q + eps + Q(2, L) <= 4*a/q
                    assert H/((1+E)*q) <= 2*10**13*u*p
                    assert 7*T + 4000*H*a/((1+E)*q) <= c1*a*u*p
                    ell = ceil(c2*u*p)
                    assert 16*c1*u*p <= ell
                    assert ell*H+3*T+2 <= 10**30*u*L**2*p
                    assert ceil(100/eps) <= 10**10*p+1
                    checks += 1
    assert large and late and checks > large
    return {"height_checks": checks, "large_barrier_cases": large,
            "last_steps": late}


def fibers():
    """Enumerate every nonempty subfamily of a product with colliding labels."""
    M, T, Y = 13, (0, 1, 4), (0, 1, 3)
    pairs = tuple(product(T, Y))
    F = tuple(int(i in (0, 2, 4, 5, 8, 11)) for i in range(M))
    vectors = {y: tuple(F[(i-y) % M] for i in range(M)) for y in Y}

    def mean(weights, columns):
        return tuple(sum(w*c for w, c in zip(weights, axis))/sum(weights)
                     for axis in zip(*columns))

    def shift(v, t):
        return tuple(v[(i-t) % M] for i in range(M))

    def dist(v, w):
        return sum((a-b)**2 for a, b in zip(v, w))

    def variance(weights, rows):
        avg = mean(weights, rows)
        return sum(w*dist(v, avg) for w, v in zip(weights, rows))/sum(weights)

    Yavg = mean([Q(1)]*len(Y), list(vectors.values()))
    tests = repeated = strict = nonuniform = 0
    for mask in range(1, 1 << len(pairs)):
        selected = tuple(p for j, p in enumerate(pairs) if mask & (1 << j))
        n = len(selected)
        repeated += len({(t+y) % M for t, y in selected}) < n
        weights, images, common = [], [], []
        for t in T:
            rows = [vectors[y] for s, y in selected if s == t]
            if not rows:
                continue
            weights.append(Q(len(rows), n))
            assert weights[-1] <= Q(len(Y), n)
            images.append(shift(mean([Q(1)]*len(rows), rows), t))
            common.append(shift(Yavg, t))
        assert sum(weights) == 1
        nonuniform += len(set(weights)) > 1
        joint = mean(weights, images)
        direct = tuple(Q(sum(F[(i-t-y) % M] for t, y in selected), n)
                       for i in range(M))
        assert joint == direct
        # Decompose energy exactly, then compare the aligned vectors.
        var = variance(weights, images)
        assert var + sum(a*a for a in joint) == sum(
            w*sum(a*a for a in v) for w, v in zip(weights, images))
        error = sum(w*dist(u, v) for w, u, v in zip(weights, images, common))
        old_var = variance(weights, common)
        bound = sum(w*dist(v, joint) for w, v in zip(weights, common))
        assert old_var <= bound <= 2*(error+var)
        strict += old_var < bound
        tests += 1
    assert repeated and strict and nonuniform
    return {"fiber_subfamilies": tests, "repeated_labels": repeated,
            "strict_variance_comparisons": strict, "nonuniform_shifts": nonuniform}


def chains():
    """Check mixed chains at the rate bounds, including direct tests.

    Each step is given a gain and one of three rank profiles. A zero-addition
    step is appended for the candidate B_1. We sum the marked cost both by
    birth date and by the running number of inherited marked axes.
    """
    profiles = grids = 0
    for X in (64, 256, 4096, 65536):
        H = X**2 * log(X)**2
        A = (2*X)**80
        log_Q = log(100*A**3)
        for kinds in product(range(3), repeat=4):
            loss = X
            history = []
            for kind in kinds:
                if kind == 0:  # direct tests can greatly increase the age of old marks
                    rows = max(1, loss//8)
                    history.extend([(1, 0, 0)]*rows)
                    loss -= rows
                    continue
                gain = ceil(log(loss)) if kind == 1 else ceil(loss**(2/3))
                rate = loss**2 * log(loss)**2
                h0 = int(gain * rate / log(loss))
                h = int(gain * rate) if kind == 1 else h0
                history.append((gain, h, h0))
                loss -= gain
            assert loss >= 1
            history.append((0, 0, 0))
            T = len(history)
            total = marks = gained = area = 0
            for g, h, h0 in history:
                gained += g
                total += h
                marks += h0
                area += marks
            assert area == sum((T-i)*h0 for i, (_, _, h0) in enumerate(history))
            assert T <= gained+1 <= X
            assert total <= H*gained and marks <= H*gained/log(X)
            assert area <= marks*T
            coarse = total*log(2*A)
            fine = area*log_Q
            assert coarse+fine <= 500 * X**4 * log(X)**2
            # Spending the full log Q precision on all axes is not needed.
            assert coarse+fine <= total*log(2*A) + marks*(T+1)*log_Q
            profiles += 1
            if not marks:
                continue
            # Refining only marked bins for a terminal grid.
            for length in (X**2, X**3):
                order = ceil(gained/4)
                extra = log(A*order) + log(2) + length/order
                assert marks*extra <= 10*H*(gained + length/log(X))
                grids += 1
    return {"mixed_chains": profiles, "terminal_grid_checks": grids}


def check():
    report = {}
    for test in (exponents, levels, fibers, chains):
        report.update(test())
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    check()
