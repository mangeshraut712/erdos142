"""Exact rational checks of the two fixed-hinge obstructions."""

from fractions import Fraction as F
import json


def projection_height(point):
    x, y = point
    return 2*x + y


def angle(point):
    x, y = point
    if x <= F(1, 2):
        return F(0)
    return max(F(0), 1 - (1-y)/(x-F(1, 2)))


def valid_projection(point, b):
    x, y = point
    return 0 <= x < 1 and 0 <= y < 1 and 1-2*b <= projection_height(point) <= 3-b


def check_progression(e, m, v, extra_label):
    # The midpoint and the other endpoint have base label (0,0).
    for left, middle, right, shift in zip(e, m, v, extra_label):
        assert left + shift + right == 2*middle


def third_boundary_checks(b):
    checked = 0
    for i in range(1, 24):
        x = 1-b + b*F(i, 24)
        boundary = 4 - 2*b - (1-b)/x
        for test_drop in (F(0), F(1, 512), F(1, 4096)):
            drop = test_drop
            for _ in range(24):
                j = boundary - drop
                epsilon = x*drop/(2*x-1)
                e = (x, j-2*x)
                v = (F(0), 4-2*b-j-epsilon)
                m = ((1+x)/2, (e[1]+v[1])/2)
                if all(valid_projection(p, b) for p in (e, m, v)) and angle(e) > 0:
                    break
                drop /= 2
            else:
                raise AssertionError("No witness below the curved boundary")
            check_progression(e, m, v, (1, 0))
            assert projection_height(m) == 3-b-epsilon/2
            assert (x-F(1, 2))*x*(angle(e)-angle(m)) == -x*drop/2
            assert angle(v) == 0
            if drop:
                assert angle(m) > angle(e)
            else:
                assert 2*(m[0]-F(1, 2)) > e[0]-F(1, 2)
            checked += 1
    return checked


def fourth_checks(b, denominator):
    high = 0
    low = 0
    for i in range(1, denominator):
        for j in range(1, denominator):
            x, y = F(i, denominator), F(j, denominator)
            e = (x, y)
            height = projection_height(e)
            if not 1-2*b < height < 3-b or height == b:
                continue
            if height < b:
                v = e
                m = (x, y+F(1, 2))
                assert angle(e) == angle(m) == 0 and m[1] > e[1]
                low += 1
            else:
                tau = min(x, 1-b, (height-b)/2)/3
                epsilon = (1-y)/2
                for _ in range(60):
                    v = (1-x+tau, 1-y-epsilon)
                    m = ((1+tau)/2, 1-epsilon/2)
                    if (valid_projection(v, b) and valid_projection(m, b)
                            and angle(m) > max(angle(e), angle(v))):
                        break
                    epsilon /= 2
                else:
                    raise AssertionError("No strictly separated fourth-label witness")
                assert 1-2*b < projection_height(v) < 3-b
                assert 1-2*b < projection_height(m) < 3-b
                high += 1
            assert valid_projection(m, b) and valid_projection(v, b)
            check_progression(e, m, v, (0, 1))
    return high, low


if __name__ == "__main__":
    parameters = (F(1, 3), F(6, 17), F(73, 200), F(3, 8), F(2, 5))
    third = sum(third_boundary_checks(b) for b in parameters)
    fourth = [fourth_checks(b, 32) for b in parameters]
    high, low = map(sum, zip(*fourth))
    assert high > 0 and low > 0
    print(json.dumps({"third_boundary_and_below": third,
                      "fourth_high": high, "fourth_low": low}))
