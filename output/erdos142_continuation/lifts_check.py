"""Exact finite diagnostics for lifts.tex. Python 3.10+, standard library only.

The recurrence examples are certified on a full set of solution products.
Finite schedules and examples do not establish any asymptotic statement.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
import json
from math import comb, lcm, prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

# Polynomials in increasing order of degree, with () denoting zero.
DELTA = (-1, 1)


def trim(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return tuple(a)


def multiply(a, b):
    out = [0] * (len(a) + len(b))
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return trim(out)


def power(a, n):
    result = (1,)
    for _ in range(n):
        result = multiply(result, a)
    return result


def divide(a, b):
    assert b and b[-1] == 1
    rem = list(a)
    q = [0] * max(0, len(a) - len(b) + 1)
    for i in reversed(range(len(q))):
        q[i] = rem[i + len(b) - 1]
        for j, y in enumerate(b):
            rem[i + j] -= q[i] * y
    return trim(q), trim(rem)


def exact(a, b):
    q, rem = divide(a, b)
    assert not rem
    return q


def extract(a, b):
    assert a and len(b) >= 2
    m = 0
    while True:
        q, rem = divide(a, b)
        if rem:
            return m, a
        a, m = q, m + 1


def distinct_roots(a):
    # Divide by gcd(a,a') over the rationals.
    f = a
    g = tuple(F(j * a[j]) for j in range(1, len(a)))
    while g:
        g = tuple(x / g[-1] for x in g)
        f, g = g, divide(f, g)[1]
    u = exact(a, f)
    assert all(x == int(x) for x in u)
    return tuple(map(int, u))


def newton_sums(a, count):
    # Sum of j-th powers of all roots, counted with multiplicity.
    c = a[::-1]
    assert c[0] == 1
    s = [len(c) - 1]
    for j in range(1, count + 1):
        t = j * c[j] if j < len(c) else 0
        t += sum(c[i] * s[j - i] for i in range(1, min(j, len(c))))
        s.append(-t)
    return s


def square_filter(P, b):
    # Implement (4) without approximating the roots. At power j, write
    # A_j for the weighted root sum and B_j for the distinct-root sum.
    # The sum with weights m_i+m_l over i<=l is A_j B_j + A_(2j).
    Q = distinct_roots(P)
    r, v = len(P) - 1, len(Q) - 1
    g = b * (v + 1) * r - v * (v + 1) // 2
    assert 0 < g <= 2 * b * r * r
    A, B = newton_sums(P, 2 * g), newton_sums(Q, 2 * g)
    sums = [b * (A[j] * B[j] + A[2*j]) - (B[j]**2 + B[2*j]) // 2
            for j in range(g + 1)]
    assert sums[0] == g
    c = [1]
    for j in range(1, g + 1):
        value = -sum(c[i] * sums[j - i] for i in range(j))
        assert value % j == 0
        c.append(value // j)
    G = tuple(reversed(c))
    assert sum(G) == 0 and G[0] and G[-1] == 1
    return G


def apply(a, x):
    return [sum(c * x[j + i] for i, c in enumerate(a))
            for j in range(len(x) - len(a) + 1)]


def extend(H, initial, length):
    r = len(H) - 1
    x = list(initial)
    assert H[-1] == 1 and len(x) >= r and not any(apply(H, x))
    for j in range(len(x) - r, length - r):
        x.append(-sum(H[i] * x[j + i] for i in range(r)))
    return x


def test_squares(H, G):
    # Arbitrary states span the solutions. Vanishing at shift zero for
    # every pair therefore also covers every forward shift.
    r, g = len(H) - 1, len(G) - 1
    basis = [extend(H, [int(i == j) for i in range(r)], g + 1) for j in range(r)]
    for x, y in combinations_with_replacement(basis, 2):
        assert sum(c * u * v for c, u, v in zip(G, x, y)) == 0
    return r * (r + 1) // 2


def projection(H, D):
    # Invert B(1+t) modulo t^(D+1), then clear denominators.
    m, B = extract(H, DELTA)
    assert m >= D + 1
    t = [sum(c * comb(i, j) for i, c in enumerate(B))
         for j in range(D + 1)]
    inv = [F(1, t[0])]
    for i in range(1, D + 1):
        inv.append(-sum(t[j] * inv[i-j] for j in range(1, i+1)) / t[0])
    M = lcm(*(u.denominator for u in inv))
    V = [0] * (D + 1)
    for i, u in enumerate(inv):
        for j, c in enumerate(power(DELTA, i)):
            V[j] += c * int(M * u)
    VB = multiply(V, B)
    U = exact((M - VB[0],) + tuple(-t for t in VB[1:]), power(DELTA, D+1))
    assert U or VB == (M,)
    return m, M, VB


def test_quotient(H, D):
    # Start with exactly deg(H) values, the boundary case in Section 2.
    # Use numerators of rational inputs with denominator 101. These seeds
    # test continuation and need not lie in the small interval.
    r = len(H) - 1
    diff = power(DELTA, D+1)
    J = exact(H, diff)
    m, M, VB = projection(H, D)
    count = 0
    for seed in range(3):
        x0 = [((j+seed+1)**D + 3*j) % 101 + 101*((seed+2)*j % 5)
              for j in range(r)]
        x = extend(H, x0, 5*r+20)
        y = apply(diff, x)
        assert all(t % 101 == 0 for t in y)
        if J == (1,):
            assert not any(y)
        else:
            assert y == extend(J, apply(diff, x0), len(y))
        P = apply(VB, x)
        assert not any(apply(power(DELTA, m), P))
        assert all((M * u - v) % 101 == 0 for u, v in zip(x, P))
        count += len(y)
    return count, M


def C(H):
    positive = sum(c for c in H if c > 0)
    assert positive >= 2 and sum(H) == 0
    return positive


def small_filters():
    examples = []
    square_tests = 0
    quotient_tests = 0
    for D in (1, 2, 3, 4, 6, 8, 12):
        costs = []
        for s in range(D+2):
            H = multiply(power(DELTA, D+1), power((1, 1), s))
            G = multiply(power(DELTA, 2*D+1), power((1, 1), D+s if s else 0))
            assert len(G)-1 == (3*D+s+1 if s else 2*D+1)
            square_tests += test_squares(H, G)
            quotient_tests += test_quotient(H, D)[0]
            costs.append(C(H))
        assert costs[0] == 2**D
        assert costs[1] == comb(D+1, (D+1)//2)
        if D in (2, 4):
            assert (3*D+2, costs[1]) == {2: (8, 3), 4: (14, 10)}[D]
        examples.append(dict(D=D, cost_by_s=costs))
    return dict(products=square_tests, difference_entries=quotient_tests, examples=examples)


def arc_words():
    # Exhaust all residue-valued polynomial words via their initial
    # Newton differences. Test the strict half-open arc, including ties.
    examples = []
    for D, q in ((1, 12), (2, 12), (3, 18)):
        H = multiply(power(DELTA, D+1), (1, 1))
        k = 3*D+2
        m, M, VB = projection(H, D)
        diff = power(DELTA, D+1)
        kept = wrapped = rejected_tie = 0
        for coeffs in product(range(q), repeat=D+1):
            x = [sum(c * comb(j, i) for i, c in enumerate(coeffs)) % q
                 for j in range(k)]
            if C(H) * max(x) >= q:
                rejected_tie += int(C(H) * max(x) == q)
                continue
            kept += 1
            wrapped += int(any(apply(diff, x)))
            assert not any(apply(H, x))
            y = extend(H, x, 5*k)
            assert all(t % q == 0 for t in apply(diff, y))
            value = apply(VB, y)
            assert not any(apply(power(DELTA, m), value))
            assert all((u*M-v) % q == 0 for u, v in zip(y, value))
        assert kept and rejected_tie
        if D == 2:
            assert wrapped
        examples.append(dict(D=D, denominator=q, tested=q**(D+1), retained=kept,
                             nonzero_integer_differences=wrapped, upper_ties=rejected_tie))
    return examples


def witness(h):
    # Look for pairs of 0/1 words with matching ordinary powers.
    prior = {}
    for mask in range(1 << 17):
        sites = [i for i in range(mask.bit_length()) if mask >> i & 1]
        key = tuple(sum(i**j for i in sites) for j in range(h))
        if key in prior:
            coeffs = [((mask >> i) & 1) - ((prior[key] >> i) & 1)
                      for i in range(mask.bit_length())]
            while coeffs and not coeffs[0]:
                coeffs.pop(0)
            P = tuple(coeffs)
            assert P and P[0] and P[-1] == 1 and extract(P, DELTA)[0] >= h
            return P
        prior[key] = mask
    raise AssertionError("No matching power sums in search range")


def powers():
    rows = []
    for h, D in ((2, 4), (3, 8), (4, 8), (5, 8)):
        P = witness(h)
        b = (D+h)//h
        H, G = power(P, b), square_filter(P, b)
        assert 2*C(H) <= sum(map(abs, P))**b
        checked, M = test_quotient(H, D)
        rows.append(dict(D=D, h=h, P=P, b=b, C=C(H), M=M,
                         H_degree=len(H)-1, G_degree=len(G)-1,
                         difference_entries=checked, products=test_squares(H, G)))
    return rows


def determinant(a):
    # Fraction-free elimination with row pivoting.
    a = [list(row) for row in a]
    previous = sign = 1
    for i in range(len(a)-1):
        j = next(j for j in range(i, len(a)) if a[j][i])
        if j != i:
            a[i], a[j] = a[j], a[i]
            sign = -sign
        pivot = a[i][i]
        for j in range(i+1, len(a)):
            for l in range(i+1, len(a)):
                v = pivot*a[j][l] - a[j][i]*a[i][l]
                assert v % previous == 0
                a[j][l] = v // previous
        previous = pivot
    return sign * a[-1][-1]


def norm_checks():
    # Additional diagnostic. Compute the norm at a primitive p-th root
    # as the determinant of multiplication modulo 1+z+...+z^(p-1).
    tests = divisors = 0
    for H in (power(DELTA, 7), power(witness(3), 3), power(witness(5), 2),
              multiply(power(DELTA, 8), multiply((1,)*3, (1,)*5))):
        m, _ = extract(H, DELTA)
        for p in (2, 3, 5, 7, 11, 13):
            phi = (1,) * p
            a, _ = extract(H, phi)
            # H^(a)/a! has integral coefficients.
            f = tuple(H[i] * comb(i, a) for i in range(a, len(H)))
            rows = []
            for j in range(p-1):
                _, r = divide((0,)*j + f, phi)
                rows.append(r + (0,)*(p-1-len(r)))
            norm = abs(determinant(rows))
            assert norm and norm % p**max(0, m-a) == 0
            assert norm <= (2*C(H)*(len(H)-1)**a)**(p-1)
            tests += 1
            divisors += int(a > 0)
    return dict(primitive_norms=tests, positive_root_multiplicities=divisors)


def mixed_roots():
    # Force several prime powers into H and divide the square annihilator
    # by the cyclotomic factors of the expected product orders.
    P = power(DELTA, 3)
    primes = (2, 3, 5, 7)
    for p in primes:
        P = multiply(P, power((1,)*p, 1 + int(p == 2)))
    H, G = power(P, 2), square_filter(P, 2)
    rows = []
    for i, p in enumerate(primes):
        for q in primes[i+1:]:
            phi = exact((-1,) + (0,)*(p*q-1) + (1,),
                        multiply(DELTA, multiply((1,)*p, (1,)*q)))
            assert len(phi)-1 == (p-1)*(q-1)
            a, b = extract(H, (1,)*p)[0], extract(H, (1,)*q)[0]
            c = extract(G, phi)[0]
            assert a > 0 and b > 0 and c >= a+b-1
            rows.append(dict(order=p*q, required=a+b-1, multiplicity=c))
    return dict(products=test_squares(H, G), pairs=rows)


def optimizer():
    # Rational critical points t=2u^s with B=2sa u^(s+1).
    points = 0
    for s in range(1, 21):
        for u, a in product((F(1, 2), F(1), F(4, 3)), (F(2, 7), F(5))):
            t = 2*u**s
            B = 2*s*a*u**(s+1)
            value = a*t + B/u
            assert s*t*a == B/u
            assert value**(s+1) == (s+1)**(s+1)*2*a*B**s/s**s
            points += 1
    chains = 0
    for n in range(2, 33):
        costs = [F((1 << j)+2, j+1) for j in range(n-1)]
        for sigma in (F(1), F(1, 2), F(3, 5)):
            x = sigma
            for s, a in enumerate(reversed(costs), 1):
                x *= (s+1)**(s+1)*2*a/s**s
            assert x == n**n * 2**(n-1) * sigma * prod(costs)
            chains += 1
    return dict(critical_points=points, chains=chains)


def cube_root(x):
    assert x > 0
    y = 1 << ((x.bit_length()+2)//3)
    while True:
        z = (2*y + x//(y*y))//3
        if z >= y:
            assert y**3 <= x < (y+1)**3
            return y
        y = z


def schedule():
    trials = used = stages = 0
    examples = []
    for n in [*range(2, 129), 256, 512, 1024, 2048]:
        # Exact value of the comparison sum in Section 8, with base-2 logs.
        r = n % 4
        triangle = sum(min(3*j, n-j) for j in range(n-1))
        assert 8*triangle == 3*n*n + r*r - 4*r - 8
        for k in ((1 << (n-1))+1, 1 << n):
            assert (k-1).bit_length() == n
            trials += 1
            active = cheaper = savings = 0
            for j in range(n-1):
                stages += 1
                D = 1 << j
                assert 2*D < k
                h = min(D, cube_root(k//D))//(n+1)**2
                # Test both sides of the floor without approximating F_j.
                assert (h*(n+1)**2)**3 * D <= min(D**4, k)
                assert ((h+1)*(n+1)**2)**3 * D > min(D**4, k)
                if h < 2:
                    continue
                u = h.bit_length()
                b = (D+h)//h
                R = 16*h*h*u
                assert R+2 <= 18*h**3 <= 2**(8*u)
                assert 8*u*h*(h+1)//2 < R+1
                assert u <= n+1 and b*h <= 3*D
                assert 2*b*R**2 <= 1536*D*h**3*(n+1)**2
                assert 2*b*R**2*(n+1)**4 <= 1536*k
                assert 2*b*R**2 <= k
                active += 1
                # Ceiling upper bounds on log_2(R+1), and on the binary
                # logarithm of that stage's cost measured in units log(2).
                upper = b*R.bit_length()
                if upper < D:
                    cheaper += 1
                    savings += j - (upper-1).bit_length()
            used += active
            if k == (1 << n) and n in (64, 128, 256, 512, 1024, 2048):
                examples.append(dict(log2_k=n, eligible=active, strictly_cheaper=cheaper,
                                     guaranteed_log2_savings=savings))
    assert used > 0 and examples[-1]["guaranteed_log2_savings"] > 0
    return dict(lengths=trials, stage_checks=stages, eligible=used, examples=examples)


if __name__ == "__main__":
    print(json.dumps(dict(status="PASS", two_roots=small_filters(), arcs=arc_words(),
                          powers=powers(), norms=norm_checks(), mixed=mixed_roots(),
                          optimizer=optimizer(), schedule=schedule()), sort_keys=True, indent=2))
