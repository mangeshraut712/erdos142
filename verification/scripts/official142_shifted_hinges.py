"""Rational geometry, constants, and finite carry checks for (T22)–(T24)."""
from collections import Counter
from fractions import Fraction as F
from math import factorial, log, sqrt
import json


def cubic(t):
    return 4*t**3 + 9*t - 7


def shifted_profile():
    """Enclose the optimum in (T22) and test the variational identities."""
    lo, hi = F('0.65365'), F('0.65366')
    assert cubic(lo) < 0 < cubic(hi)
    for _ in range(50):
        t = (lo + hi)/2
        if cubic(t) < 0:
            lo = t
        else:
            hi = t
    bl, bh = (1-hi**3)/(3*hi), (1-lo**3)/(3*lo)
    gl = (F(3, 4) + 3*bl/2 - bh**2 - bh/(4*lo) + lo/4)/4
    gh = (F(3, 4) + 3*bh/2 - bl**2 - bl/(4*hi) + hi/4)/4
    assert F('0.29726592707931') < gl < gh < F('0.29726592707932')
    for t in (F(13, 20), F(2, 3), F('0.65365')):
        b = (1-t**3)/(3*t)
        assert F(1, 3) <= b <= F(2, 5)
        prev = F(1, 2)
        for i in range(65):
            w = 1-(1-t)*i/64
            s = 2*(1-w)
            phi = (w**2-t**3/w)/(3*t)
            p = w-(1-b)-phi
            dp = ((2*w+t**3/w**2)/(3*t)-1)/2
            ddp = -(2-2*t**3/w**3)/(12*t)
            assert 0 <= dp <= prev
            assert ddp == -phi/(2*w*w)
            assert 0 <= p+s/2 <= b
            prev = dp
        assert p+s/2 == b and dp == 0
    # Uniform lower bound for the gain from just the linear shift.
    d = F(1, 50)
    assert d*F(1, 3)**3/(3*(1+2*d))-F(2, 5)*d*d > 0
    return float(gl)


b, D, M, C = map(F, ('0.368', '0.12', '0.02', '0.6784'))
A, a = 1-b, 1-2*b
eta = F(1, 1024)
B = 32*1024**2


def profile(s):
    s = min(s, 4*D)
    return D*s-s*s/8


def deletion(d):
    return 2*max(0, D-d)**2


def cap(d):
    return min(M, deletion(d))


def log_bounds(x, terms):
    """Enclose log x by the partial series and its geometric tail."""
    z = 1-x
    assert 0 < z < 1
    upper = -sum(z**j/j for j in range(1, terms+1))
    return upper-z**(terms+1)/((terms+1)*x), upper


def area_bounds():
    """Integrate (T23) for the quadratic profile using rational coefficients."""
    assert profile(4*D) == F('0.0288') and profile(C)+C/2 == b
    assert 4*D <= C < 1 and 0 < D < F(1, 2)
    assert A*C/2 > D+M/2
    u, v = 1-2*D, A+profile(C)
    assert u == F(19, 25) and v == F(413, 625)

    def primitive(w, r, s, t):
        # Rational part of the primitive of (r*w+s+t/w)^2 / 2.
        return (r*r*w**3/3+r*s*w*w+(s*s+2*r*t)*w-t*t/w)/2

    # 1-X(w) in its two pieces, with s=2(1-w).
    low = (F(1, 2), 2*D, F(1, 2)-A-2*D)
    high = (F(0), F(1), -v)
    const = (2*D**3/3 + primitive(F(1), *low) - primitive(u, *low)
             + primitive(u, *high) - primitive(v, *high))
    coeff1, coeff2 = -low[1]*low[2], -high[1]*high[2]
    assert (const, coeff1, coeff2) == (F(396, 3125), F(279, 3125), F(413, 625))
    # P is constant before d0; afterwards its largest absolute slope is 0.4.
    d0 = F('0.02')
    assert deletion(d0) == M
    lip = 4*(D-d0)
    assert lip == F('0.4') and lip/2 < 1-C/2
    I = d0*M + 2*(D-d0)**3/3
    assert I == F(2, 1875)
    # Compare the two affine functions at both ends of [0,D].
    for d in (0, D):
        assert F('0.44')*(A+2*D+d-(d+M/2)/A) >= 1-A-d
    assert F('0.81') < (1+A-M/2)/2 < (1+A+D)/2 < F('0.88')
    assert 1-2*D-M+A > 1
    assert (1-F('0.44'))/2 == F('0.28')
    gain = I+F('0.28')*I-3*(M**2/16+I/4)
    assert gain == F('0.53')*I-3*M**2/16
    for terms in (9, 26):
        upper, lower = [
            (1+b-5*b*b/4+gain-const-coeff1*log_bounds(u, terms)[j]
             -coeff2*log_bounds(v/u, terms)[j])/4 for j in (0, 1)]
        assert F('0.297354') < lower < upper
    assert F('0.29735407699875') < lower < upper < F('0.29735407699876')
    z = F('2.202573')**2/4
    assert F('0.297354')*sum(z**j/factorial(j) for j in range(15)) > 1
    return float(lower)


def third(x, y, shift):
    """Invert the threshold without evaluating its quadratic root."""
    d = x-A
    if d <= 0:
        return False
    target = d+shift/2
    test = 2*(y-1+target-eta)/(1-x)
    return test > 0 and profile(test)+x*test/2 > target


def points(n):
    # Labels 0, 3 and 2 encode the two binary components of each sheet.
    pts, cuts = {}, Counter()
    for i in range(n):
        x = F(i, n)
        for j in range(n):
            y = F(j, n)
            J = 2*x+y
            if not a <= J <= 3-b:
                continue
            if x <= F(1, 2) and y > 1-deletion(F(1, 2)-x):
                cuts['left'] += 1
                continue
            if 3-b-J < cap(2*x-1-A)/2:
                cuts['wedge'] += 1
                continue
            labels = [0]
            shift = cap(x-F(1, 2)) if x > F(1, 2) else 0
            if J > 2+eta-shift:
                labels.append(3)
                if J <= 2+eta:
                    cuts['new_E'] += 1
            if third(x, y, cap(x-A)):
                labels.append(2)
                if not third(x, y, 0):
                    cuts['new_R'] += 1
            # Maximum hinge argument over the entire slope interval.
            maximum = (deletion(F(1, 2)-x) if x <= F(1, 2)
                       else profile(C)+C*(x-F(1, 2)))
            zero = y+maximum <= 1
            f0 = ((10*B+20)*(i+j)*n+B*(i+j)**2+8*i*n+i*i+j*j)
            for label in labels:
                z = (i+n*(label>>1), j+n*(label&1))
                pts[z] = i, j, label, f0, zero
    return pts, cuts


def finite_carries(n):
    """Enumerate all ordered retained triples on the physical (2n)-grid."""
    pts, cuts = points(n)
    hist = Counter()
    for (pi, pj), (i, j, label, f0, _) in pts.items():
        for (mi, mj), (r, s, _, f1, zero) in pts.items():
            end = pts.get(((2*mi-pi) % (2*n), (2*mj-pj) % (2*n)))
            if end is None:
                continue
            k, l, other, f2, _ = end
            dx, dy = i+k-2*r, j+l-2*s
            assert dx % n == dy % n == 0
            dx, dy = dx//n, dy//n
            assert abs(dx) == ((label ^ other) >> 1)
            assert abs(dy) == ((label ^ other) & 1)
            hist[str((dx, dy))] += 1
            defect = f0+f2-2*f1
            if label == other:
                assert 2*defect >= (i-k)**2+(j-l)**2
                continue
            if (dx, dy) == (-1, 0):
                assert {label, other} == {0, 2}
                ie, je, iv = (i, j, k) if label == 2 else (k, l, i)
                d, xv = F(ie, n)-A, F(iv, n)
                h = 3-b-F(2*r+s, n)
                assert h >= cap(d+xv)/2
                assert h+(1-C/2)*xv >= cap(d)/2
                assert third(F(ie, n), F(je, n), cap(d))
                continue
            assert defect > n*n
            if dx+dy == 0:
                assert zero
                if dx < 0:
                    assert 1024*abs(i+j-k-l) > n
            else:
                assert dx >= 0 and dy >= 0
    return hist, cuts


if __name__ == '__main__':
    base, improved = shifted_profile(), area_bounds()
    hist, cuts = Counter(), Counter()
    for size in (17, 38):
        h, c = finite_carries(size)
        hist.update(h)
        cuts.update(c)
    assert set(hist) == {str(v) for v in (
        (0, 0), (1, 1), (1, -1), (-1, 1), (-1, 0), (1, 0), (0, 1))}
    assert set(cuts) == {'new_E', 'new_R', 'wedge', 'left'}, cuts
    print(json.dumps({'T22_mass': base, 'T24_mass_bound': improved,
                      'T24_coefficient': 2*sqrt(-log(improved)),
                      'projected_carries': hist, 'changed_projections': cuts},
                     sort_keys=True))
