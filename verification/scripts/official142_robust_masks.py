"""Exact finite checks for the rare-triple and slab estimates (T26)–(T31).

The Python checks exercise inequalities and representative local charts.
The convolution, translated-grid, and asymptotic arguments are in the proof.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod
import json


def exp_upper(x):
    """Upper bound for exp(x) when |x| < 1, with a geometric tail."""
    assert abs(x) < 1
    terms = sum(x**j/factorial(j) for j in range(11))
    return terms + abs(x)**11/factorial(11)/(1-abs(x)/12)


def exp_interval(x):
    """Rational bounds from a positive Taylor series and its tail."""
    assert 0 <= x < 3
    left = sum(x**i/factorial(i) for i in range(31))
    return left, left+x**31/factorial(31)/(1-x/32)


def coefficient_interval():
    # The logarithmic derivative 1/3-1/s+1/(exp(s)-1) is increasing,
    # since 2*sinh(s/2)>s for s>0. Bound the minimum between two slopes.
    a, b = F('2.149125'), F('2.149126')
    ea = exp_interval(a)[0]
    eb = exp_interval(b)[1]
    assert F(1, 3)-1/a+1/(ea-1) < 0 < F(1, 3)-1/b+1/(eb-1)
    lo = exp_interval(a/3)[0]*(1-1/ea)/b
    hi = exp_interval(b/3)[1]*(1-1/eb)/a
    lower, upper = F('1.17523'), F('1.17524')
    assert hi*exp_interval(lower**2/8)[1] < 1
    assert lo*exp_interval(upper**2/8)[0] > 1
    return [float(lower), float(upper)]


def refined_code():
    """Large finite dimensions for the altered rates and radial comparison."""
    for q in (16, 24, 32):
        d, length, deficit = q**4, q*q, q**3
        n, k = d-deficit, d-2*deficit
        assert F(length, d-n+1) < F(1, q)
        # Union bound with binomial(n,l) <= d^l, 0 <= l < sqrt(d).
        # For p>=3 the denominator p^(n-k-length) only increases.
        assert length*d**length < 3**(n-k-length)
        assert F(length, d) == F(1, q*q)
    for d in (4, 16, 64, 100):
        xi = F(1, 100*d*d)
        assert (1+4*d*xi)**d-1 < 8*d*d*xi
        for n in range(d//2, d+1):
            power = -(n-1)+n+F(n-1, 2)+1+2*(d-n)
            assert power == F(n+3, 2)+2*(d-n)
            assert power == F(d, 2)+F(3, 2)*(1+d-n)


def contact_checks():
    """Slide inner disks in a round section using rational unit normals."""
    radius, r = F(1, 4), F(1, 1024)
    kappa = r/4096
    tangent_length = r/64
    assert tangent_length**2 == r*kappa
    contacts = []
    for j in range(-8, 9):
        t = F(j, 4096)
        normal = ((1-t*t)/(1+t*t), 2*t/(1+t*t))
        tangent = (-normal[1], normal[0])
        assert dot(normal, normal) == dot(tangent, tangent) == 1
        assert dot(normal, tangent) == 0
        center = tuple((radius-r)*x for x in normal)
        contact = tuple(radius*x for x in normal)
        v = center[1]
        assert abs(v) <= r
        for sign in (-1, 1):
            lifted = tuple(x+sign*tangent_length*y for x, y in zip(contact, tangent))
            inner = tuple(x-kappa*y for x, y in zip(lifted, normal))
            delta = subtract(inner, center)
            assert dot(delta, delta) <= r*r
            assert dot(inner, inner) <= radius**2 <= dot(lifted, lifted)
            assert dot(normal, lifted) == radius
        contacts.append((v, center, contact))
    for (x, u, z), (y, v, w) in combinations(contacts, 2):
        step, separation = subtract(u, v), subtract(z, w)
        assert dot(separation, separation) >= dot(step, step) >= (x-y)**2
        assert abs(x-y) > 4*kappa
    return len(contacts)


def constants():
    assert (exp_upper(F(1, 3))+exp_upper(F(-2, 3)))/2 < F('0.96')
    # Fourth moment of the uniform noise, followed by the two union bounds.
    assert F(1, 5) < 3*F(1, 3)**2
    assert (1-F(3, 16))**2/6 > F(1, 10)
    assert 2*F(1, 256)/F(1, 2) == F(1, 64)
    assert F(1, 10)-F(1, 32)-F(1, 64) > F(1, 32)
    # The code and selection estimates work already at p=3.
    assert 2**4 < 3**3
    assert F(1, 32768) < F(1, 1200)
    for d in range(32, 2049):
        n = d//2
        k = n//8
        assert 3*n >= d and 48*k >= d and 8*k <= n
        assert d*32768 <= (d-n+1)*65536
        assert F(1, 25)*k >= F(d, 1200)
    # Markov loss for the full chart uses integral 4 per coordinate.
    assert 4 < 1+3+F(9, 2)
    for n in range(1, 101):
        assert sum(n-2*h for h in range(1, (n+1)//2)) == (n-1)**2//4


def box_scaling():
    """Integral of r^(-1/2) on either half of a side of length a^2 is 2a."""
    boxes = [(F(1),), (F(1, 2), F(2, 3)), (F(3, 4), F(5, 8), F(7, 10))]
    for roots in boxes:
        d = len(roots)
        integrals = [2*2*a for a in roots]
        assert prod(integrals)**2 == 16**d*prod(a*a for a in roots)
        assert prod(integrals) <= 4**d
        # J cancels in the Markov bound with D=6+2 log(4J/alpha)/d.
        for J in (1, 17, 10**6):
            alpha = F(1, 1000)
            assert J*4**d * F(2, 17)**d * alpha/(4*J) < alpha/2


def translation_by_parts():
    """Check the signed translation identity with nonsmooth convex hinges."""
    def value(t):
        return t*t+7*max(0, 2*t-7)+3*max(0, -t)

    count = 0
    for bits in range(1 << 8):
        chart = {i for i in range(8) if bits >> i & 1}
        for h in (-3, -1, 1, 3):
            shifted = {i-h for i in chart}
            sym = sum(value(i+h)+value(i-h)-2*value(i) for i in chart)
            alt = sum(((i in chart)-(i in shifted))*(value(i+h)-value(i))
                      for i in chart | shifted)
            assert sym == alt
            assert 0 <= sym <= 40*abs(h)*len(chart ^ shifted)
            assert 2*len(chart-shifted) == len(chart ^ shifted)
            count += 1
    return count


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def subtract(a, b):
    return tuple(x-y for x, y in zip(a, b))


def determinant(a):
    return sum(a[0][j]*(a[1][(j+1) % 3]*a[2][(j+2) % 3]
                        - a[1][(j+2) % 3]*a[2][(j+1) % 3]) for j in range(3))


def code(p):
    """Send p letters to eight copies, giving n=8p and dimension n/8."""
    minimum = min(8*sum(x != 0 for x in word)
                  for word in product(range(p), repeat=p) if any(word))
    assert minimum >= p
    return minimum


def local_model(p, m):
    """Check a separated grid triple and an exact angle correction.

    The first 8p coordinates move by a p-torsion step. The potential is the
    centered quadratic plus a nonsmooth hinge at mean 1/2. All three sites
    are on the hinge. The last 8p coordinates provide an orthogonal copy
    of one chord, where an initially off-level step perturbation is placed.
    """
    assert p in (3, 5, 7) and m % p
    n, d, lip = 8*p, 16*p, 2
    y = tuple(F(2*(i % p)+1, 2*p) if i < n else F(1, 2) for i in range(d))
    center = tuple(a/m for a in y)
    step = tuple(F(1, p) if i < n else F(0) for i in range(d))

    def projection(i, shift):
        return tuple((m*(z+i*h)) % 1 for z, h in zip(center, shift))

    def value(y):
        return sum((x-F(1, 2))**2 for x in y)/d + max(0, sum(y)/d-F(1, 2))

    points = [projection(i, step) for i in (-1, 0, 1)]
    level = value(y)
    assert all(value(t) == level and sum(t) == n for t in points)
    assert all(F(1, 2*p) <= x <= 1-F(1, 2*p) for t in points for x in t)
    chords = [subtract(points[i], points[j]) for i, j in ((1, 0), (2, 0), (2, 1))]
    assert all(dot(c, c) >= F(d, 24*p*p) and sum(c) == 0 for c in chords)

    b0 = F(1, 192*p*p)
    sigma = b0**2/(16*lip)
    # Use an actual available common depth in this specific chart.
    radius = F(1, 4*p)
    R = min(radius/16, b0/(64*lip))
    tau, w0 = sigma*R/(128*lip), sigma*R/64
    assert (8*R)**2*24*p*p <= F(1, 4)
    assert F(1, 96*p*p)-17*w0/16-16*lip*R >= b0
    assert 3*(w0/2+w0/32+2*lip*tau)**2 < (sigma*R/4)**2
    assert 8*R <= radius/2 and w0/(32*lip) <= R/2
    assert F(7, 32) < F(1, 2)
    # Check the inequality in the proof of (T28) for all extreme
    # subgradients of the hinge, using rational principal minors.
    for choices in product((0, 1), repeat=3):
        gradients = [tuple((2*x-1+choice)/d for x in t)
                     for t, choice in zip(points, choices)]
        for i, j in combinations(range(3), 2):
            diff = subtract(points[i], points[j])
            assert dot(gradients[i], diff) >= b0
            assert dot(gradients[j], diff) <= -b0
        rows = []
        for i, grad in zip((-1, 0, 1), gradients):
            v = tuple(dot(grad, chord) for chord in chords)
            rows.append(v+tuple(i*z for z in v))
        gram = [[dot(x, y)-(i == j)*sigma**2 for j, y in enumerate(rows)]
                for i, x in enumerate(rows)]
        assert gram[0][0] > 0
        assert gram[0][0]*gram[1][1] > gram[0][1]**2
        assert determinant(gram) > 0

    # Rational rotation of the endpoint chord into its orthogonal copy.
    # The off-level perturbation alone misses the thin interval. Adding
    # a single chord parameter restores all three levels exactly.
    t = tau*radius/2
    sine = 2*t/(1+t*t)
    cosine = (1-t*t)/(1+t*t)
    assert sine**2+cosine**2 == 1
    chord = chords[1]
    duplicate = chord[n:]+chord[:n]
    assert dot(duplicate, chord) == 0 and dot(duplicate, duplicate) == dot(chord, chord)
    noise = tuple(sine*x/2 for x in duplicate)
    coeff = (cosine-1)/2
    assert max(map(abs, noise)) <= tau*radius and abs(coeff) < R/2
    perturbed = tuple(h+b/m for h, b in zip(step, noise))
    corrected = tuple(h+coeff*x/m for h, x in zip(perturbed, chord))
    bad_gap = value(projection(1, perturbed))-level
    width = min(w0, t**3)
    assert bad_gap > width and value(projection(-1, perturbed))-level > width
    for i in (-1, 0, 1):
        actual = projection(i, corrected)
        expected = tuple(a+i*(b+coeff*c)
                         for a, b, c in zip(points[i+1], noise, chord))
        assert actual == expected and value(actual) == level
    assert 0 < 2*tau*radius/m < 1 and 0 < width/(32*lip*R) < 1
    return d


if __name__ == '__main__':
    constants()
    box_scaling()
    refined_code()
    shifted = translation_by_parts()
    weights = [code(p) for p in (3, 5)]
    dims = [local_model(p, m) for p, m in ((3, 1), (3, 2), (5, 3), (7, 2))]
    print(json.dumps({'translation_identities': shifted,
                      'minimum_code_weights': weights,
                      'corrected_triple_dimensions': dims,
                      'coefficient_interval': coefficient_interval(),
                      'inner_ball_contacts': contact_checks(),
                      'subgradient_matrices': 8*len(dims)}, sort_keys=True))
