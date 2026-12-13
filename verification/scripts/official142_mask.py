#!/usr/bin/env python3
"""Exact checks for the two-sheet scalar mask obstruction in (M1)--(M4)."""

from fractions import Fraction as Q


def width(t):
    return min(t, 2 - t)


def bonus(t):
    return min(width(t), 1 - width(t))


def linear_integral(fun, lower, upper, knots):
    points = sorted({lower, upper, *(t for t in knots if lower < t < upper)})
    return sum((right - left) * (fun(left) + fun(right)) / 2
               for left, right in zip(points, points[1:]))


def cost(v):
    start = max(Q(0), 3 * v / 4 - 1)
    return (v * v / 6 if v <= Q(3, 2) else v / 2 - Q(3, 8)) - start**2


def affine_cost_checks():
    knots = [Q(1, 2), Q(1), Q(3, 2)]
    for i in range(193):
        v = Q(i, 96)
        lower = max(Q(0), 3 * v / 4 - 1)
        upper = v / 2
        assert 2 * lower + 2 - v >= upper
        assert 2 * upper + 2 - v == 2
        tent = lambda t: min(2 * t, 1, 2 * v - 4 * t)
        integral = linear_integral(tent, lower, upper,
                                   [v / 3, Q(1, 2), v / 2 - Q(1, 4)])
        assert integral == cost(v)
        integral_bonus = linear_integral(bonus, Q(0), v, knots)
        assert integral_bonus - integral <= Q(1, 8)
        for j in range(25):
            t = lower + (upper - lower) * j / 24
            x = 2 * t + 2 - v
            g = lambda y: width(y) + (bonus(y) if y <= v else 0)
            assert min(g(t), 2 * g(x)) >= tent(t)
    print("193 rational values of D, 4825 affine costs and exact integral checks passed")


def grid_maximum(bins):
    """Exhaust T, using the largest permissible E for each fixed T."""
    step = Q(2, bins)
    knots = [Q(1, 2), Q(1), Q(3, 2)]
    base = [linear_integral(width, j*step, (j+1)*step, knots) for j in range(bins)]
    extra = [linear_integral(bonus, j*step, (j+1)*step, knots) for j in range(bins)]
    # An open midpoint interval intersects another open bin exactly when
    # its right endpoint exceeds that bin's left and conversely.
    forbidden_e = [[0]*bins for _ in range(bins)]
    for t in range(bins):
        for mid in range(bins):
            for e in range(bins):
                if e+t+bins < 2*(mid+1) and 2*mid < e+t+bins+2:
                    forbidden_e[t][mid] |= 1 << e

    # Integer weights speed up exhaustive verification.
    scale = 4 * bins**2
    assert all((x*scale).denominator == 1 for x in base+extra)
    base_scaled = [int(x*scale) for x in base]
    extra_scaled = [int(x*scale) for x in extra]
    base_sum = [0] * (1 << bins)
    extra_sum = [0] * (1 << bins)
    forbidden = [0] * (1 << bins)
    best = 0
    for mask in range(1, 1 << bins):
        bit = mask & -mask
        new = bit.bit_length()-1
        prev = mask ^ bit
        base_sum[mask] = base_sum[prev] + base_scaled[new]
        extra_sum[mask] = extra_sum[prev] + extra_scaled[new]
        conflicts = forbidden[prev] | forbidden_e[new][new]
        others = prev
        while others:
            old_bit = others & -others
            old = old_bit.bit_length()-1
            conflicts |= forbidden_e[new][old] | forbidden_e[old][new]
            others ^= old_bit
        forbidden[mask] = conflicts
        best = max(best, base_sum[mask] + extra_sum[mask & ~conflicts])
    return Q(best, scale)


def slanted_ray_checks():
    # A ray is parameterized by its fraction of the triangular radial endpoint.
    # A low hole has weight 2(v-2t) and a high hole loses two sheets.
    for index in range(81):
        v = Q(index, 80)
        ray_cost = linear_integral(lambda t: min(2*t, 2*(v-2*t)), Q(0), v/2, [v/3])
        assert ray_cost == v*v/6 and v*v/2-ray_cost == v*v/3
        for j in range(13):
            t = v*j/24
            for k in range(11):
                # Boundary of C: 2a+b=1.
                a, b = Q(k, 20), 1-Q(k, 10)
                for c in (a, b):
                    endpoint_high, endpoint_low, middle = 1-v*c, (v-2*t)*c, 1-t*c
                    assert endpoint_high+endpoint_low-2*middle == -1
                    assert (1+endpoint_high)/2 + endpoint_low/2 == middle
    assert (1+Q(2, 3)*Q(1, 4))/4 == Q(7, 24)
    print("81 slanted-ray integrals and 11583 two-coordinate carry relations passed")


if __name__ == "__main__":
    affine_cost_checks()
    slanted_ray_checks()
    for bins in (4, 8, 12, 16):
        best = grid_maximum(bins)
        assert best <= Q(9, 8)
        if bins % 8 == 0:
            assert best == Q(9, 8)
        print(f"{bins:2d} open sum bins, {1 << bins:5d} masks, maximum {best}")
