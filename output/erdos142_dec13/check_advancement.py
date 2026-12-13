"""Finite exact checks for advancement.tex. These are not the proof."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod, comb

assert __debug__


def law(values):
    return [F(x, sum(values)) for x in values]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def average(p, cols):
    return [dot(p, row) for row in zip(*cols, strict=True)]


def mul(*values):
    return [prod(row) for row in zip(*values, strict=True)]


def diff(a, b):
    return [x - y for x, y in zip(a, b, strict=True)]


def power(a, n):
    return [t**n for t in a]


def integral(p, *values):
    return dot(p, mul(*values))


def tests():
    ncases = terms = negatives = discarded = signed = 0
    # Counting masses on Omega are nonuniform. Both families can have
    # repeated coordinates, and F is kept fixed when P is conditioned.
    for vals in [(1, 2, 1), (3, 1, 2), (1, 1, 1, 2)]:
        weights = law(vals)
        count = len(weights)
        ix = range(count)
        for part in [(0, 1), (1,), (0, 1, 2)]:
            if len(part) == count:
                continue
            f, g = [], []
            for i in ix:
                col = [int((j-i) % count in part) for j in ix]
                comp = [1-x for x in col]
                f.append([x/dot(weights, col) for x in col])
                g.append([x/dot(weights, comp) for x in comp])
                assert dot(weights, f[-1]) == dot(weights, g[-1]) == 1
                assert not dot(f[-1], g[-1])
            for p in (weights, weights[1:] + weights[:1], law(range(1, count+1))):
                q = weights[::-1]
                f0 = average(p, f)
                for s in [2, 3, 4, 8, 20]:
                    b = dot(weights, power(f0, s))
                    w = [t/b for t in power(f0, s-2)]
                    v = mul(w, f0, f0)
                    assert dot(weights, v) == 1 and dot(weights, w) <= 4
                    d = [integral(weights, w, f0, a) for a in f]
                    assert dot(p, d) == 1
                    eps = F(1, 8192)
                    p1 = law([r if j >= 1-eps else 0 for r, j in zip(p, d)])
                    discarded += sum(x == 0 for x in p1)
                    k, z, src = [], [], []
                    for i, j in product(ix, repeat=2):
                        r = p1[i] * p1[j]
                        if not r:
                            continue
                        t = integral(weights, w, diff(f0, f[i]), diff(f0, f[j]))
                        u = integral(weights, w, f[i], f[j])
                        assert t+d[i]+d[j]-1 == u >= t+1-2*eps
                        k.append(t)
                        z.append(u)
                        src.append(r)
                        negatives += (t+1-2*eps < 0)
                    assert sum(src) == 1
                    for j in range(1, 10):
                        assert dot(src, power(k, j)) >= 0
                        if j % 2 == 1:
                            expansion = sum(comb(j, a) * (1-2*eps)**(j-a)
                                            * dot(src, power(k, a)) for a in range(j+1))
                            assert dot(src, power(z, j)) >= expansion
                            signed += 1
                    for scale in [[F(1)]*count, [F(j, count) for j in ix]]:
                        U = mul(v, scale, scale)
                        root = mul(w, f0, scale)
                        assert mul(root, root) == mul(w, U)
                        for m in (2, 4, 6):
                            mixed = sum(p1[i]*q[j]*integral(
                                weights, root, diff(f0, f[i]), g[j])**m
                                for i, j in product(ix, repeat=2))
                            left = dot(src, power(k, m))
                            right = sum(q[i]*q[j]*integral(weights, U, g[i], g[j])**m
                                        for i, j in product(ix, repeat=2))
                            assert mixed**2 <= left * right
                            terms += 1
                        g0 = average(p1, g)
                        edge = sum(p1[i]*integral(weights, root, diff(f0, f[i]), g[i])
                                   for i in ix)
                        assert edge >= integral(weights, U, g0)
                    ncases += 1
    assert negatives and discarded
    print("Centered systems", ncases, "odd powers", signed,
          "negative shifted entries", negatives, "indices removed", discarded,
          "mixed tensor inequalities", terms)


def sampling():
    cnt = 0
    for count in [3, 4]:
        masses = law(range(1, count+1))
        R = masses[::-1]
        for D in [[F(2)]*count, [F(j*j, count) for j in range(count)]]:
            mu = mul(masses, D)
            norm = sum(mu)
            h = [[F((i+2*j)**2 % 7, 3) for j in range(count)] for i in range(count)]
            assert all(0 <= t <= 2 for c in h for t in c)
            Z = [integral(mu, a, b) for a, b in product(h, repeat=2)]
            pair = [x*y for x, y in product(R, repeat=2)]
            cd = 4*norm
            for n in [1, 2, 3, 4]:
                expected = actual = 0
                for data in product(range(count), repeat=n):
                    pr = prod(mu[t]/norm for t in data)
                    w = [prod(c[t]/2 for t in data) for c in h]
                    mass = dot(R, w)
                    if mass == 0:
                        continue
                    C = law(mul(w, R))
                    y = average(C, h)
                    expected += pr * mass**2
                    actual += pr * mass**2 * integral(mu, y, y)
                    cnt += 1
                assert expected * cd**n == dot(pair, power(Z, n))
                assert actual * cd**n == dot(pair, power(Z, n+1))
                assert (actual / expected)**n >= dot(pair, power(Z, n))
    print("Weighted sampling outcomes", cnt)


def det(a, b):
    return a[0]*b[1] - b[0]*a[1]


def minimax():
    # In dimension two, maximize a lower envelope over the two upper
    # edges of the test box. Independently minimize the positive part
    # on the convex hull using edges, axis crossings and the origin.
    count = interior = 0
    for d, v0, j in product([2, 3, 4, 8, 12, 16, 25], [1, 2, 5], [1, 2, 5]):
        mass = law([1, d-1])
        v = law([v0, 2])
        # Coordinates of U include the ambient masses.
        gs = [[F(t,d)*1/mass[0], F(d-t,d)*1/mass[1]] for t in [0, 1, d]]
        pts = [diff(a, [x*x/(8*j) for x in b]) for a, b in product(gs, repeat=2)]
        primal = F(0)
        for idx in [0,1]:
            tset = [F(0), v[1-idx]]
            for a, b in combinations(pts, 2):
                e = diff(a,b)
                if e[1-idx]:
                    tset.append(-v[idx]*e[idx]/e[1-idx])
            for t in tset:
                if 0 <= t <= v[1-idx]:
                    u = v[:]
                    u[1-idx] = t
                    primal = max(primal, min(dot(u, z) for z in pts))
        def loss(z):
            return sum(t*max(0,x) for t,x in zip(v, z))
        start = min(map(loss, pts))
        dual = start
        for a, b in combinations(pts, 2):
            for i in [0, 1]:
                if a[i]*b[i] < 0:
                    r = b[i]/(b[i]-a[i])
                    dual = min(dual, loss([r*x+(1-r)*y for x,y in zip(a,b)]))
        for a, b, c in combinations(pts, 3):
            x, y, z = det(a,b), det(b,c), det(c,a)
            if x+y+z and (min(x,y,z) >= 0 or max(x,y,z) <= 0):
                dual = F(0)
        assert primal == dual
        interior += (dual < start)
        count += 1
    assert interior
    print("Test box and convex hull", count, "strictly improved by mixing", interior)


def applications():
    tests = same = other = 0
    for modulus in [3, 5, 7, 9, 11, 13]:
        half = (modulus+1)//2
        sites = range(modulus)
        for bits in range(1,1 << modulus):
            a = [x for x in sites if bits >> x & 1]
            used = set(a)
            if any((half*(x+y))%modulus in used for x,y in combinations(a, 2)):
                continue
            for center in [0,1]:
                for y, point in product(sites, a):
                    h = (point-center)%modulus
                    z = (y+h)%modulus
                    support = [x for x in sites if (center+x+y)%modulus in used
                               and (center+half*(x+z))%modulus in used]
                    assert support == [(h-y)%modulus]
                    same += 1
                    z = (y-h)%modulus
                    support = [x for x in sites if (center+x+z)%modulus in used
                               and (center+half*(x+y))%modulus in used]
                    assert support == [(h-z)%modulus]
                    other += 1
            tests += 1
    print("Free sets", tests, "edge identities", same+other)


def parameters():
    cnt = 0
    # Use log(2) < 1, log(4) > 4/3, log(J) <= J,
    # exp(-1/5) >= 4/5. All comparisons below are rational.
    for L, J in product([F(j,4) for j in range(4,101)]+[F(10**30)],
                        [F(1), F(17,16), F(13,2), F(127), F(10**30)]):
        m = -2*(-(5*L)//1)
        assert 10*L <= m <= 12*L
        assert (m+1)*(2*L+3)/2 <= 64*L**2
        v = F(1,64)/J
        n = 1-2*((1-4*m/v)//2)
        assert 4*m/v <= n <= 5*m/v and n%2 == 1
        assert F(4,5)*F(7,8)**2*F(1,4)/(F(17,2)*J) >= v
        assert (1-v/64)*(1+v*F(4,15)) > 1+v/4
        assert (13+4*L+J)+2*n*L+(10+4*L+J)/2 <= 10**5*J*L**2
        assert 3*v/64 >= F(1,2048)/J
        assert F(1,2048)-F(1,10000) > F(1,4096)
        cnt += 1
    print("Moment schedules and prices", cnt)


if __name__ == "__main__":
    tests()
    sampling()
    minimax()
    applications()
    parameters()
