"""Finite arithmetic checks for the near-double terminal alphabet. Standard library."""
import json
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt


def isprime(q):
    return q > 1 and all(q % j for j in range(2, isqrt(q) + 1))


def mul(a, b, q):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x * y
    return [x % q for x in c]


def shapes(d, q):
    """Entry i is the vector of coefficients of H_r(i) in ascending r-powers."""
    k = 2*d - 1
    w = [1]
    for i in range(k):
        w = mul(w, [1, -i], q)  # descending powers of t
    h = [[1]]
    for m in range(1, d):
        a = [w[m], -w[m-1]] + [0] * (m-1)
        for j in range(1, m):
            z = mul(h[j], h[m-j], q)
            a = [x-y for x,y in zip(a,z)]
        h.append([(x * ((q+1)//2)) % q for x in a])
    assert h[-1][-1] % q
    return [[sum(i**(d-j) * h[j][l] for j in range(l,d)) % q
             for l in range(d)] for i in range(k)]


def difference(a, b, q):
    h = [(x-y) % q for x,y in zip(a,b)]
    assert h[-1]
    return h


def coprime(a, b, q):
    a, b = a[:], b[:]
    while len(b) > 1:
        inv = pow(b[-1], -1, q)
        while len(a) >= len(b):
            m = len(a)-len(b)
            v = (inv*a[-1]) % q
            for i in range(len(b)-1):
                a[m+i] = (a[m+i] - v*b[i]) % q
            a.pop()
            while a and a[-1] == 0:
                a.pop()
        a, b = b, a
    return len(b) == 1


def check(d, q):
    k = 2*d - 1
    assert isprime(q) and q >= k
    s = shapes(d,q)
    pairs = {(i,j):difference(s[i],s[j],q) for i,j in combinations(range(k),2)}
    assert len(pairs) == comb(k,2)
    if k == q:
        for i,a in enumerate(s):
            assert a == [comb(d,j) * (-1)**j * i**(d-j) % q for j in range(d)]
        tested = None
    else:
        tested = 0
        for i in range(k-2):
            diffs = [pairs[i,j] for j in range(i+1,k)]
            for a,b in combinations(diffs,2):
                assert coprime(a,b,q), (i,d,q)
                tested += 1
        assert tested == comb(k,3)
    eta = F(1,d-1)
    assert 3-k*eta == 2-d*eta == 1-eta
    assert (1-eta)/2 == F(d-2,2*d-2)
    return {"k":k,"D":d,"prime":q,"pairs":len(pairs),"tested_triples":tested,
            "prime_identity":k==q,"exponent":str((1-eta)/2),"loss":str((1+eta)/2)}


def sanity(d, q):
    """Enumerate all polynomials P of degree <=d and compare with the predicted cases."""
    k = 2*d - 1
    h = d//2
    assert isprime(q) and q > k
    def evaluate(coef,x):
        return sum(a*x**j for j,a in enumerate(coef)) % q
    small = {tuple(evaluate(coef,i) for i in range(k))
             for coef in product(range(q), repeat=h+1)}
    a = shapes(d,q)
    large = {tuple((m*evaluate(c,r)+b)%q for c in a)
             for m in range(1,q) for r,b in product(range(q), repeat=2)}
    assert len(large) == q*q*(q-1)
    observed = set()
    for coeff in product(range(q),repeat=d+1):
        word = tuple(evaluate(coeff,i) for i in range(k))
        squares = [x*x % q for x in word]
        for j in range(d+1):
            squares = [(y-x)%q for x,y in zip(squares,squares[1:])]
        if not any(squares):
            observed.add(word)
    assert small.isdisjoint(large)
    assert observed == small | large
    return {"k":k,"D":d,"prime":q,"small":len(small),"exceptional":len(large)}


if __name__ == "__main__":
    inputs = [(3,5),(4,7),(8,1000000007),(16,31),(32,1000000007),(64,127)]
    print(json.dumps({"classification":[sanity(3,7),sanity(4,11)],
                      "collision_checks":[check(d,q) for d,q in inputs]},sort_keys=True))
