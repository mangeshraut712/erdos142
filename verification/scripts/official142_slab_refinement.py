"""Rational checks for the corner cuts, guarded hinges and estimates (T32)–(T37)."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt, lcm
import json


b, D, nu, ell, tau = map(F, ('0.37', '0.169', '0.35', '0.15', '0.35'))
A, a, q = 1-b, 1-2*b, D-ell
M, C, pmax = ell**2/(2*nu), 2*b-D**2/nu, D**2/(2*nu)
HALF = F(1, 2)
STEPS = 48


def V(u):
    return min(M, max(ell-u, 0)**2/(2*nu))


def low(t):
    return M - V(t)


def left(d):
    return max(D-d, 0)**2/(2*nu)


def profile(s):
    return pmax if s >= D/nu else D*s-nu*s*s/2


def target(d):
    return d+V(d)/2


def integer_polynomial(*coefficients):
    scale = lcm(*(v.denominator for v in coefficients))
    return tuple(int(scale*v) for v in coefficients)


def angle_interval(d):
    """48 bisections of p(c)+xc/2=T_d, using only integer comparisons."""
    x, t = A+d, target(d)
    assert x/2 > F('0.30') and 0 < t < profile(C)+x*C/2
    hi = 1 << STEPS
    h = C/hi
    a2, a1, a0 = integer_polynomial(-nu*h*h/2, (D+x/2)*h, -t)
    b1, b0 = integer_polynomial(x*h/2, pmax-t)
    last_quad = D//(nu*h)
    lo = 0
    for _ in range(STEPS):
        j = (hi+lo)//2
        score = (a2*j+a1)*j+a0 if j <= last_quad else b1*j+b0
        if score < 0:
            lo = j
        else:
            hi = j
    assert lo+1 == hi
    u, v = h*lo, h*hi
    assert profile(u)+x*u/2 <= t <= profile(v)+x*v/2
    return u, v


def integral_interval():
    assert D/nu < C < F('0.66')
    assert profile(F('0.8'))+F('0.4') < HALF
    assert b-ell > 0 and (b-ell)*(1-C/2) > M/2
    assert ell/nu < F('0.43')
    # Bounds on c', c'' and Y'', away from joins; only d=0 needs a split.
    fp = F(10, 3)
    assert 1-ell/(2*nu) > C/2
    assert (1/(2*nu)+nu*fp*fp+fp)/F('0.30') < 29
    assert 1/(2*nu)+fp+(b+M/2)*29/2 < 11
    lower = upper = F(0)
    n = 1024
    for start, end in ((-M/2, F(0)), (F(0), b)):
        width = (end-start)/n
        for i in range(n):
            d = start+width*(i+HALF)
            l, u = angle_interval(d)
            lower += width*(target(d)-(b-d)*u/2)
            upper += width*(target(d)-(b-d)*l/2)
        error = 11*(end-start)**3/(24*n*n)
        lower -= error
        upper += error
    return lower, upper


def log_reciprocal(g):
    t = (1-g)/(1+g)
    assert 0 < t < 1
    partial = 2*sum(t**(2*j+1)/(2*j+1) for j in range(20))
    return partial, partial+2*t**41/(41*(1-t*t))


def areas():
    # The low-corner excess is supported on q < r0 < ell.
    lo, hi = q, ell
    for _ in range(STEPS):
        m = (lo+hi)/2
        if low(m) > 2*(m-q):
            lo = m
        else:
            hi = m
    assert q < lo < hi < ell
    assert low(lo) >= 2*(lo-q) and low(hi) <= 2*(hi-q)
    assert a/2-q+hi < F('0.14') and 2*q < F('0.05')
    assert 1-2*D-M+A > 1
    assert F('0.80') < (1+A-M/2)/2 < (1+A+ell)/2 < F('0.90')
    assert F('0.80') > max(A+ell, HALF+D)
    assert F('0.10')*(1-C/2) > M/2

    def primitive(r):
        return ell*r**2/(2*nu)-r**3/(6*nu)

    low_min = primitive(lo)-(hi-q)**2
    low_max = primitive(hi)-(lo-q)**2
    i0 = ell**3/(6*nu)
    fixed = (1+b-3*b*b/2-D**3/(6*nu)+M*q+i0
             -b*b/4-3*(M*M/16+i0/4))
    int_lo, int_hi = integral_interval()
    g_lo, g_hi = (fixed-low_max+int_lo)/4, (fixed-low_min+int_hi)/4
    assert F('0.29742405') < g_lo < g_hi < F('0.29742408')
    # Use only the coarser endpoints printed in the proof.
    amin, _ = log_reciprocal(F('0.29742408'))
    _, amax = log_reciprocal(F('0.29742405'))
    qmax = (b+M/2)*tau/(4*F('0.29742405'))
    assert F('2.202358')**2 < 4*amin < 4*amax < F('2.202360')**2
    assert 16*C*C*qmax*qmax < F('0.522')**4*amin
    return float(g_lo), float(g_hi)


def exp_lower(x):
    assert x > 0
    return sum(x**j/factorial(j) for j in range(13))


def guard():
    # T' on the three intervals of the active quadratic slope.
    def square(d):
        return (A+2*D+d)**2-8*nu*target(d)

    assert A-M/2-HALF > F('0.11')
    assert max(square(-M/2), square(F(0))) < F('0.952')**2
    assert (A-1+F('0.952'))/2 <= F('0.291')
    assert 2*(A+2*D)-8*nu+4*ell < 0  # derivative at 0, then decreases
    assert max(square(F(0)), square(ell), square(b)) < F('0.945')**2
    cap = F('0.349')
    assert exp_lower(2*cap) > 2
    # exp(1) < 3, so 0.291 is below 0.952/e.
    assert 3*F('0.291') < F('0.952')
    assert exp_lower(cap/F('0.291')) > F('0.952')/F('0.291')
    assert cap*exp_lower(F(1)) > F('0.945')
    assert tau-cap == F(1, 1000)
    assert C < F('0.8') and F('0.43')/2-1+F('0.8')/2 < 0
    # For the translated cut the largest drop over t>0 starts at 0.
    values = [F(i, 200) for i in range(-30, 81)]
    for u in values:
        for t in values:
            assert V(u)-low(t) <= V(u+t)
    return len(values)**2


def in_base(point):
    x, y = point
    j = 2*x+y
    return (0 <= x < 1 and 0 <= y < 1
            and a+low(x-a/2+q) <= j <= 3-b-V(2*x-1-A)/2
            and (x > HALF or y <= 1-left(HALF-x)))


def in_second(point, eps):
    x, y = point
    return x > HALF and 2*x+y > 2-V(x-HALF-q)+eps


def in_third(point, eta):
    x, y = point
    d = x-A
    if d <= -M/2:
        return False
    # The lower boundary is y>1-T_d+(1-x)c/2+eta. Invert it.
    test = 2*(y-1+target(d)-eta)/(1-x)
    return test > 0 and profile(test)+x*test/2 > target(d)


def boundary_witnesses():
    lam = 2048
    eps, eta = F(1, lam*lam), tau/lam
    # An endpoint on the new part of R strictly left of x=A.
    e = F('0.62'), F('0.998')
    v = F(0), 2*(1-(e[0]-A)-M/2)-e[1]
    m = (1+e[0]+v[0])/2, (e[1]+v[1])/2
    assert all(in_base(x) for x in (e, v, m))
    assert e[0] < A and in_third(e, eta)
    assert 3-b-2*m[0]-m[1] == M/2
    u, w = angle_interval(e[0]-A)
    assert e[1]-1+u*(e[0]-HALF)+profile(u) > eta
    assert m[1]-1+w*(m[0]-HALF)+profile(w) < F(1, 10**12)

    # Without the low cut the new upper boundary would allow (-1,-1).
    e, v = (HALF+q, F('0.934')), (a/2, F(0))
    m = tuple((1+x+y)/2 for x, y in zip(e, v))
    assert in_base(e) and in_second(e, eps) and in_base(m)
    assert not in_base(v) and 2*v[0]+v[1] == a
    u, h = 2*m[0]-1-A, 3-b-2*m[0]-m[1]
    assert V(u)/2 <= h < V(u-q)/2


def carries(n):
    """Enumerate actual triples on the (2n)-grid, including all labels."""
    lam = 2048
    eps, eta = F(1, lam*lam), tau/lam
    scale = 32*lam**4
    points, hist = {}, Counter()
    for i, j in product(range(n), repeat=2):
        x, y = point = F(i, n), F(j, n)
        if not in_base(point):
            continue
        labels = [0]
        if in_second(point, eps):
            labels.append(3)
        if in_third(point, eta):
            labels.append(2)
        f0 = (10*scale+20)*(i+j)*n+scale*(i+j)**2+8*i*n+i*i+j*j
        for label in labels:
            z = i+n*(label >> 1), j+n*(label & 1)
            points[z] = i, j, label, f0
    for (zi, zj), (i, j, li, fi) in points.items():
        for (mi, mj), (r, s, _, fm) in points.items():
            other = points.get(((2*mi-zi) % (2*n), (2*mj-zj) % (2*n)))
            if other is None:
                continue
            k, l, lk, fk = other
            dx, dy = i+k-2*r, j+l-2*s
            assert dx % n == dy % n == 0
            dx, dy = dx//n, dy//n
            assert abs(dx) == ((li ^ lk) >> 1) and abs(dy) == ((li ^ lk) & 1)
            hist[str((dx, dy))] += 1
            if li == lk:
                assert 2*(fi+fk-2*fm) >= (i-k)**2+(j-l)**2
            elif (dx, dy) == (-1, 0):
                assert {li, lk} == {0, 2}
                xe, xv = (F(i, n), F(k, n)) if li == 2 else (F(k, n), F(i, n))
                d = xe-A
                h = 3-b-F(2*r+s, n)
                assert h >= V(d+xv)/2
                assert V(d)/2-h-(1-F('0.8')/2)*xv <= 0
            else:
                assert dx+dy >= 0 and fi+fk-2*fm > n*n
                if dx == -1:
                    assert dy == 1 and abs(i+j-k-l)*lam*lam > n
    return hist


def local_guard():
    """Bound the integral of the local guard using concavity in x."""
    total = F(0)

    def square(d):
        return (A+2*D+d)**2-8*nu*target(d)

    for start, end in ((-M/2, F(0)), (F(0), ell), (ell, b)):
        width = (end-start)/64
        for i in range(64):
            d = start+i*width
            dsq = max(square(d), square(d+width))
            root = F(isqrt((10**12*dsq.numerator)//dsq.denominator)+1, 10**6)
            assert (root-F(1, 10**6))**2 <= dsq < root**2
            t = max(A+d+width, root)
            z = (A+d-1+t)/2
            h = log_reciprocal(z/t)[1]
            val = z*h+width*max(F(0), h-1)/2+F('0.0005')
            # Upward rounding keeps the intervals on a common small grid.
            total += width*F(-((-val*10**8)//1), 10**8)
    average = total/(b+M/2)
    assert average < F('0.33614')
    return average


def curvature():
    """Area under the active slope count using only rectangles in the support."""
    area = F(0)
    assert -(1-ell/(2*nu))+(b+M/2)*F(10, 3)/2 < 0
    for i in range(64):
        x = HALF+F(i, 128)
        xp = x+F(1, 128)
        top = min(F(1), 3-b-2*xp-V(2*xp-1-A)/2)
        second = 2-2*x-V(x-HALF-q)
        third = F(1)
        d = x-A
        if d > -M/2:
            third = 1-target(d)+(1-x)*angle_interval(d)[1]/2
        for j in range(32):
            slope = j*C/32
            active = 1-profile(slope)-slope*(x-HALF)
            area += sum(max(F(0), top-max(active, lower))
                        for lower in (0, second, third))
    mu = area*C/(128*32*4*F('0.29742408'))
    assert mu > F('0.04279')
    return mu


def quadratic_hinges():
    """Check the integrated squared directional variation on each slope bin."""
    checks = 0
    for j, lam, a1, a2 in product(range(32), (32, 128), range(-2, 3), range(-2, 3)):
        left = j*C/32
        right = left+F(1, lam)
        assert right < F('0.8')

        def primitive(t):
            return a2*a2*t+a1*a2*t*t+a1*a1*t**3/3

        exact = primitive(right)-primitive(left)
        avg = a2+(left+right)*a1/2
        assert exact == avg**2/lam+F(a1*a1, 12*lam**3)
        assert exact >= F(a1*a1+a2*a2, 36*lam**3)
        checks += 1
    amin = log_reciprocal(F('0.29742408'))[0]
    qmax = (b+M/2)*F('0.3362')/(4*F('0.29742405'))
    assert 16*(C-F('0.0427'))**2*qmax**2 < F('0.494')**4*amin
    return checks


if __name__ == '__main__':
    mass = areas()
    drops = guard()
    boundary_witnesses()
    hist = carries(17)+carries(31)
    assert set(hist) == {str(v) for v in (
        (0, 0), (1, 1), (1, -1), (-1, 1), (-1, 0), (1, 0), (0, 1))}
    print(json.dumps({'T33_mass_enclosure_rounded': mass, 'corner_shift_checks': drops,
                      'coefficient_upper': '2.202360', 'T32_second_term_upper': '0.522',
                      'T36_second_term_upper': '0.494',
                      'local_guard_upper_rounded': float(local_guard()),
                      'midpoint_weight_lower_rounded': float(curvature()),
                      'squared_hinge_checks': quadratic_hinges(),
                      'projected_carries': hist}, sort_keys=True))
