"""Exact finite checks of U52--U57. Run with standard Python and no flags."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import isqrt
import json


def half_power(x, m):
    """Compute x^(m/2) exactly when the answer is rational."""
    if not m % 2:
        return x**(m//2)
    root = F(isqrt(x.numerator), isqrt(x.denominator))
    assert root*root == x
    return x**(m//2)*root


def tangent_checks(counts):
    """Check the real-power tangent by squaring its nonnegative part.

    This tests odd anchor counts on nonconstant examples without a
    floating-point approximation to any square root.
    """
    for n, a in ((5, {0, 1, 2}), (7, {0, 1, 3}), (9, {0, 3, 4, 8})):
        group = tuple(range(n))
        for points in (a, set(group), {0, 1}, {0, 1, 4}):
            r = [F(sum((t+y) % n in a for y in points), len(points))
                 for t in group]
            minus = [F(sum((t-y) % n in a for y in points), len(points))
                     for t in group]
            if sum(x**3 for x in r) != sum(x**3 for x in minus):
                counts["unequal_sign_moments"] += 1
            for m in range(2, 10):
                tangent = 0
                for i, j in product(group, repeat=2):
                    kernel = F(sum((i+y) % n in a and (j+y) % n in a
                                   for y in points), len(points))
                    z = r[i]*r[j]
                    lower = z**(m-1)*(z+F(m, 2)*(kernel-z))
                    assert lower <= 0 or lower**2 <= (z*kernel)**m
                    tangent += lower
                    counts["scalar_tangents"] += 1
                assert tangent >= sum(x**m for x in r)**2
                counts["covariance_forms"] += 1
                counts["odd_covariance_forms"] += m % 2
    assert counts["unequal_sign_moments"]


def check_model(n, occupied, radius, inner, displacement, q, counts, m=2):
    """Enumerate planted tuples, shifted rows and posterior observations."""
    group = tuple(range(n))
    a = set(occupied)
    d = F(len(a), n)

    def ball(r):
        return {x for x in group if min(x, n-x) <= r}

    v, vm, w = map(ball, (radius, inner, displacement))
    assert all((x+z) % n in v for x in vm for z in w)
    zero = (F(0),)*n
    @cache
    def common(anchors):
        return sum(all((x+y) % n in a for y in anchors) for x in group)

    def energy_sum(b, j):
        return sum((F(common(points), n)/d**m)**j for points in product(b, repeat=m))

    moments = [energy_sum(v, j)/len(v)**m for j in range(q+2)]
    ratios = [x/y for x, y in zip(moments[1:], moments)]
    assert all(x >= y for x, y in zip(ratios[1:], ratios))
    assert moments[1] >= 1
    aq = (d**m)**q*moments[q]
    norm = len(v)**m*n**q*aq

    @cache
    def survivors(t, use_inner=False):
        return tuple(y for y in (vm if use_inner else v)
                     if all((row+y) % n in a for row in t))

    # U53 uses the minus sign. U57 requires the plus sign.
    direction = -1 if m == 2 else 1

    @cache
    def plain_average(y):
        return tuple(F(sum((x+direction*j) % n in a for j in y), len(y))
                     for x in group) if y else zero

    @cache
    def average(y):
        return tuple(half_power(x, m) for x in plain_average(y))

    def translate(f, h):
        return tuple(f[(x-h) % n] for x in group)

    def add(f, g):
        return tuple(x+y for x, y in zip(f, g))

    def subtract(f, g):
        return tuple(x-y for x, y in zip(f, g))

    def scale(f, r):
        return tuple(r*x for x in f)

    def energy(f):
        return sum(x*x for x in f)/(n*d**m)

    pairs, observations = defaultdict(list), defaultdict(list)
    mass = total = omitted = 0
    errors = [0]*q
    for t in product(group, repeat=q):
        y = survivors(t)
        if not y:
            continue
        f = average(y)
        mass += len(y)**m
        total += len(y)**m*energy(f)
        r0 = plain_average(y)
        lower_moment = sum(x**(m-1) for x in r0)/n
        assert (lower_moment/d**(m-1))**(m-1) <= energy(f)**(m-2)
        smoothed_f = [
            sum(f[(x-z) % n] for z in w)/len(w) for x in group]
        maximum = max(sum(r0[(x-z) % n] for z in w)/len(w) for x in group)
        assert sum(x*x for x in smoothed_f)/n <= maximum*lower_moment
        counts["power_transfers"] += 1
        for i in range(q):
            f0 = average(survivors(t[:i]+t[i+1:]))
            errors[i] += len(y)**m*energy(subtract(f, f0))
        for anchors in product(y, repeat=m):
            pairs[anchors].append(f)
        for z in w:
            s = tuple((row+z) % n for row in t)
            c = survivors(s, True)
            assert set((x+z) % n for x in c) <= set(y)
            weight = half_power(F(len(c), len(y)), m)
            piece = scale(translate(average(c), -direction*z), weight)
            omitted += len(y)**m*energy(subtract(f, piece))
            for anchors in product(y, repeat=m):
                observations[s, anchors].append((z, f, piece))
    assert mass == norm
    assert total == norm*ratios[q]
    assert all(e <= norm*(ratios[q]-ratios[q-1]) for e in errors)

    def mean(samples):
        return tuple(sum(column)/len(samples) for column in zip(*samples))

    predicted = sum(len(rows)*energy(mean(rows)) for rows in pairs.values())
    for anchors, rows in pairs.items():
        assert len(rows) == common(anchors)**q
    assert total-predicted <= sum(errors)
    assert predicted/norm >= ratios[q]-q*(ratios[q]-ratios[q-1])
    counts["pair_predictions" if m == 2 else "many_point_predictions"] += len(pairs)

    if m == 2:
        boundary = sum(energy_sum(v-{(x+z) % n for x in vm}, q+1) for z in w)
        assert omitted/norm == boundary/energy_sum(v, q)
    assert omitted/norm <= len(w)*(energy_sum(v, q+1)-energy_sum(vm, q+1))/energy_sum(v, q)
    counts["boundary_counts"] += 1

    projected = retained = penalty = small = 0
    for (s, anchors), records in observations.items():
        c = survivors(s, True)
        u = {z for z in w if all((r-z+i) % n in a for r in s for i in anchors)}
        assert sorted(u) == sorted(row[0] for row in records)
        r = {z: half_power(F(len(c), len(survivors(tuple((b-z) % n for b in s)))), m)
             for z in u}
        rbar = sum(r.values())/len(u)
        tau = rbar*F(len(u), len(w))
        mean_piece = mean([piece for _, _, piece in records])
        posterior = zero
        if tau:
            h = {z: r[z]/(len(w)*tau) for z in u}
            assert sum(h.values()) == 1 and max(h.values()) <= 1/(tau*len(w))
            for z in u:
                posterior = add(posterior, scale(translate(average(c), -direction*z), h[z]))
            assert mean_piece == scale(posterior, rbar)
            counts["nonempty_posteriors"] += 1
        else:
            assert mean_piece == zero
        projected += len(u)*energy(mean([f for _, f, _ in records]))
        retained += len(u)*rbar**2*energy(posterior)
        cost = len(u)*rbar**2*energy(average(c))
        penalty += cost
        if tau < F(1, 4):
            small += cost
        counts["posterior_observations"] += 1
    assert projected >= predicted*len(w)
    assert retained <= penalty <= total*len(w)
    assert (projected-retained)**2 <= 4*total*len(w)*omitted
    assert small/(norm*len(w)) <= F(1, 4)/(d**(m-1)*aq)
    if vm == v:
        assert omitted == 0 and retained == projected
        b = ratios[q]
        threshold = b-q*(b-ratios[q-1])-b/1000
        if threshold > 0 and threshold**(m-1) >= F(102, 100)**(m-1)*b**(m-2):
            kept = (retained-penalty/10000)/(norm*len(w))-b*F(8, 10000)
            assert kept > 0 and kept**(m-1) >= F(102, 100)**(m-1)*b**(m-2)
            counts["positive_full_group_tests"] += 1
    counts["finite_models"] += 1


def main():
    counts = Counter()
    tangent_checks(counts)
    for args in ((5, (0, 1), 2, 2, 2, 3),
                 (7, (0, 1, 3, 5), 2, 1, 1, 2),
                 (7, (0, 2, 5), 3, 1, 2, 2),
                 (9, (0, 3, 6), 4, 4, 4, 2),
                 (9, (0, 1, 3, 4), 3, 2, 1, 1)):
        check_model(*args, counts)
    for args, m in (((5, (0, 1), 2, 2, 2, 2), 4),
                    ((7, (0, 1, 3, 5), 2, 1, 1, 2), 4),
                    ((9, (0, 3, 6), 4, 4, 4, 2), 3),
                    ((5, (0, 1, 3), 2, 1, 1, 1), 6)):
        check_model(*args, counts, m=m)
    assert counts["positive_full_group_tests"]
    assert F(1, 1000)-F(2, 10**6)-F(1, 10**4)-F(2, 10**8) > F(8, 10**4)
    assert F(1, 4**17) < F(1, 10**8)
    assert F(1, 4*100**2)*10**6 > 1
    for m0 in (2, 3, 4, 10, 100, 1000):
        # Two indicators, every moment order and all anchor counts.
        assert F(40*sum(range(2, m0+1)), 10**4*m0**2) < F(1, 100)
    assert F(106, 100)/(1+F(1, 10**9)) > (F(102, 100)/F(999, 1000))**2
    factor = (1-F(10, 10**9))*F(999, 1000)
    assert factor*F(102, 100) > F(101, 100)
    assert factor*F(8, 10000) > F(7, 10000)
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run these checks without Python optimization.")
    print(json.dumps(main(), sort_keys=True))
