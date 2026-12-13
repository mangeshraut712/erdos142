"""Finite cyclic tests for the escaping moment criteria H1--H8.

Use probability masses for kernels and function values for tests. Moment
and conditioning checks are exact. Information and asymptotic parameter
comparisons are numerical. These tests do not prove the asymptotic bounds.
"""
from fractions import Fraction as Q
from itertools import product
import json
from math import fsum, log, log1p, prod, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def normalize(f):
    s = sum(f)
    return [Q(x, s) for x in f]


def unif(n, support):
    return normalize([int(x in support) for x in range(n)])


def pair(a, b):
    return sum(x*y for x, y in zip(a, b))


def conv(f, p):
    n = len(f)
    return [sum(f[(x-y) % n]*v for y, v in enumerate(p) if v)
            for x in range(n)]


def power(p, m):
    q = [1]+[0]*(len(p)-1)
    while m:
        if m & 1:
            q = conv(q, p)
        m //= 2
        if m:
            p = conv(p, p)
    return q


def signed_kernel(p, m):
    b = [prod(Q(i**4, i**4-j**4) for i in range(1, m+1) if i != j)
         for j in range(1, m+1)]
    assert sum(map(abs, b)) <= 4
    for r in range(m):
        assert sum(c*j**(4*r) for j, c in enumerate(b, 1)) == int(r == 0)
    terms = [(c, power(p, 2*j**4)) for j, c in enumerate(b, 1)]
    return [sum(c*f[x] for c, f in terms) for x in range(len(p))]


def hmap(n, A, k):
    for rest in product(range(n), repeat=k-1):
        h = (0,)+rest
        yield h, {y for y in A if all((y-i) % n in A for i in h)}


def moment(n, A, J, Y, V, k):
    assert Y <= V
    d = Q(len(A), n)
    F = conv([int(i in A) for i in range(n)], unif(n, J))
    s = max(F)/d
    delta = Q(len(Y), len(V))
    q = conv(F, unif(n, Y))
    target = [z**k for z in q]
    # Choose a finite threshold where the moment assumption holds.
    t = Q(1, 2)
    while (2*(t+Q(1, 8))*d)**k <= sum(target)/n:
        t += Q(1, 8)
    assert (2*t*d)**k <= sum(target)/n
    event = [int(z > t*d) for z in q]
    assert 2*pair(target, event) >= sum(target)
    total = [0]*n
    mass = ambient = passed = 0
    rejected = [0]*3
    for (h, T), (h2, Z) in zip(hmap(n, Y, k), hmap(n, V, k)):
        assert h == h2 and T <= Z
        ambient += len(Z)
        if not T:
            continue
        w = Q(len(T), len(Y)**k)
        mass += w
        X = [prod(F[(x+j) % n] for j in h) for x in range(n)]
        R = conv(X, unif(n, T))
        chi = sum(X)/n
        assert sum(R)/n == chi <= d**k*s**(k-1)
        assert max(X) <= (d*s)**k
        for i in range(n):
            total[i] += w*R[i]
        cost = w*pair(R, event)/n
        if Q(len(T), len(Z)) < delta**k/s**(3*k):
            rejected[0] += cost
        elif chi < d**k/8:
            rejected[1] += cost
        elif pair(R, event)/n < chi/8:
            rejected[2] += cost
        else:
            passed += 1
    assert mass == 1 and ambient == len(V)**k and total == target
    assert rejected[0] <= d**k/s**(2*k+1)
    assert rejected[1] <= d**k/8 and rejected[2] <= sum(target)/(8*n)
    assert passed
    return passed


def signed_tests():
    # Non-idempotent J, so different interpolation terms really differ.
    n = 9
    J = unif(n, {0, 1, 8})
    K = signed_kernel(J, 3)
    assert sum(K) == 1 and sum(map(abs, K)) <= 4
    P = conv([int(i in (1, 2, 3, 7)) for i in range(n)], unif(n, {0, 2, 4}))
    smoothed = conv(P, J)
    runs = 0
    for td in (Q(1, 4), Q(1, 2), Q(2, 3)):
        event = [int(z > td) for z in P]
        D = conv(event, K)
        for k in range(2, 7):
            assert sum(abs(x)**k for x in D) <= (4/td)**k*sum(x**k for x in smoothed)
            runs += 1
    return runs


def event_test(r, K, kappa, D):
    after = conv(r, kappa)
    tv = sum(abs(x-y) for x, y in zip(r, after))/2
    # kappa is a subgroup projector here, and insertion is exact.
    assert conv(after, K) == after
    assert abs(pair(r, D)-pair(r, conv(D, K))) <= 10*tv
    return tv


def retention():
    n = 45
    # The same J must work with different preparatory kernels.
    J = unif(n, {0, 9, 18, 27, 36})
    K = signed_kernel(J, 5)
    rho = Q(1, 100000)
    p = normalize([i % 7 for i in range(n)])
    E = [int(i % 5 in (1, 3)) for i in range(n)]
    D = [x-y for x, y in zip(E, conv(E, conv(J, J)))]
    count = 0
    for stride in (3, 9):
        kappa = unif(n, set(range(0, n, stride)))
        b = conv(normalize([int(i in (0, 4, 5)) for i in range(n)]), kappa)
        b = [(1-rho/100)*x+(rho/100)*int(i == 1) for i, x in enumerate(b)]
        r = conv(p, b)
        assert pair(r, E) >= rho
        assert 0 < event_test(r, K, kappa, E) <= rho/100
        assert pair(r, conv(E, K)) >= rho/2
        assert 0 < event_test(r, K, kappa, D) <= rho/100
        smoothed = conv(conv(p, J), conv(b, J))
        assert pair(smoothed, E) >= pair(r, E)-rho/8
        assert abs(pair(r, D)) <= rho/8 and not any(conv(D, K))
        count += 1
    return count


def conditioning():
    n = 15
    p = normalize([int(x < 9)*((x+3)**2) for x in range(n)])
    b = normalize([int(x % 4 != 1)*(n-x) for x in range(n)])
    E = [int(i % 3 == 0) for i in range(n)]
    rho = pair(conv(p, b), E)
    assert rho > 0
    branches = set()
    for ca, cb in product((Q(1, 50), Q(1, 10), 1, 2, 3), repeat=2):
        low = []
        for u, other, c in [(p, b, ca), (b, p, cb)]:
            cut = [z if z*n <= c else 0 for z in u]
            joint = pair(conv(cut, other), E)
            low.append(joint)
            if joint >= rho/8:
                reduced = normalize(cut)
                assert max(reduced)*n <= 8*c/rho
                assert pair(conv(reduced, other), E) >= rho/8
        high = sum(a*t for x, a in enumerate(p) for y, t in enumerate(b)
                   if n*a > ca and n*t > cb and E[(x+y) % n])
        assert high >= rho-sum(low)
        if max(low) < rho/8:
            assert high >= rho/2
        branches.add(tuple(x >= rho/8 for x in low))
    assert len(branches) == 4
    return len(branches)


def information():
    # H -> (Z, J) with two independent randomizations given H.
    count = 0
    for n in (11, 17, 31, 61):
        joint = [[Q(0)]*n for _ in range(n)]
        for h in range(n):
            for j, u in ((h, Q(2, 3)), ((h+1) % n, Q(1, 3))):
                for z, w in ((h, Q(3, 4)), ((2*h+1) % n, Q(1, 4))):
                    joint[j][z] += u*w/n
        a = list(map(sum, joint))
        b = list(map(sum, zip(*joint)))
        assert sum(a) == 1 == sum(b)
        I = fsum(w*log(w/(a[j]*b[z])) for j, row in enumerate(joint)
                 for z, w in enumerate(row) if w)
        event = [(j, z) for j in range(n) for z in {j, (j-1) % n}]
        u = sum(joint[j][z] for j, z in event)
        v = sum(a[j]*b[z] for j, z in event)
        assert u >= Q(3, 4) and v == Q(2, n)
        K = u*log(u/v)+(1-u)*log((1-u)/(1-v))
        assert I+1e-10 >= K >= u*log(1/v)-log(2)-1e-10
        count += 1
    return count


def thresholds():
    rho, eps = Q(1, 100000), Q(1, 10**9)
    assert rho/10+16*eps < rho/8
    assert Q(1, 1000)-rho-11*rho-100*rho**3 > 11*rho
    assert rho/16-rho/100 >= rho/20
    cases = 0
    # Work on a logarithmic scale for the asymptotic regime.
    for eta in (Q(1, 16), Q(1, 8), Q(3, 16), Q(7, 32)):
        assert Q(13, 4) < 3-eta+Q(1, 2)
        assert 1-eta > eta and Q(1, 2)-eta > eta
        for power_of_two in (1152, 1536, 2048):
            logL = log(2)*power_of_two
            v = 2.0**int(eta*power_of_two)*logL
            k = int(2.0**int((Q(1, 2)-eta)*power_of_two)/sqrt(logL))
            assert 2*log(k)+log(v) <= (1-eta)*logL+1e-9
            assert k*log1p(eps)-(2*k+1)*v < -log(8)
            assert log(k)+log(v) < logL
            assert 2*v+log(1/rho)+k*(log(16/rho)-logL/16) <= -k*logL/64
            assert log(v)+log(3) < (1-eta)*logL
            cases += 1
    return cases


def main():
    counts = []
    for args in ((9, {0, 1, 3}, {0}, {0, 1, 3}, {0, 1, 2, 3, 4}),
                 (11, {1, 3}, {0, 1, 10}, {1, 3}, {0, 1, 3, 4}),
                 (13, {0, 1}, {0}, {0, 1, 2}, {0, 1, 2, 3})):
        for k in range(2, 6):
            counts.append(moment(*args, k))
    print(json.dumps({"moment_instances": len(counts),
                      "passing_tuple_groups": sum(counts),
                      "signed_moment_checks": signed_tests(),
                      "matching_kernels": retention(),
                      "conditional_low_high_branches": conditioning(),
                      "information_checks": information(),
                      "threshold_checks": thresholds(),
                      "status": "passed"}, sort_keys=True))


if __name__ == "__main__":
    main()
