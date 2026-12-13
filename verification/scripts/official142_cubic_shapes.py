"""Cubic quotient checks. Test one quadruple per reflection orbit."""
import json
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, prod, factorial


def mul(a, b, q):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x * y
    return [x % q for x in c]


def shapes(d, q):
    """Entry i is the vector of coefficients of G_r(i) in ascending r-powers."""
    k = 2*d - 1
    w = [1]
    for i in range(k):
        w = mul(w, [1, -i], q)
    h = [[1]]
    for m in range(1, d):
        a = [w[m], -w[m-1]] + [0] * (m-1)
        for j in range(1, m):
            z = mul(h[j], h[m-j], q)
            a = [x-y for x,y in zip(a,z)]
        h.append([(x * ((q+1)//2)) % q for x in a])
    return [[sum(i**(d-j) * h[j][l] for j in range(l,d)) % q
             for l in range(d)] for i in range(k)]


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


def recurrence(d,q):
    for a,b,c in product(range(-2,3),repeat=3):
        u = [1]
        for j in range(1,d):
            t = sum((3*i-2*j)*v*u[j-i] for i,v in enumerate((a,b,c),1) if j >= i)
            u.append(t*pow(2*j,-1,q)%q)
        assert mul(u,u,q)[:d] == [1,a%q,b%q,c%q]+[0]*(d-4)


def test(d,q=1000000007):
    k = 2*d-3
    assert all(q%j for j in range(2, isqrt(q)+1))
    witness = {16:19,32:37}[d]
    assert d+2 <= witness <= k and all(witness%j for j in range(2,isqrt(witness)+1))
    alpha = F(2,(k-1)//3)
    assert alpha*(k-1) >= 4 and alpha*((k+1)//2-1) >= 3 and alpha*((k+2)//3-1) == 2
    assert (1-alpha)/2 == {16:F(7,18),32:F(9,20)}[d]
    recurrence(d,q)
    s = shapes(d-1,q)
    for v in range(4):
        def value(i,x):
            return sum(t*pow(x,j,q) for j,t in enumerate(s[i]))%q
        assert all((value(i,k-1-v)-(-1)**(d-1)*(value(k-1-i,v)-value(k-1,v)))%q==0
                   for i in range(k))
    r = {}
    for i,j,l in combinations(range(k),3):
        a = [((x-y)*(i-l)-(x-z)*(i-j))%q for x,y,z in zip(s[i],s[j],s[l])]
        assert a[-1] == 0 and a[-2]
        r[i,j,l] = a[:-1]
    tested = reflected = 0
    for i,j,l,m in combinations(range(k),4):
        if (i+m,j+l) > (k-1,k-1):
            reflected += 1
            continue
        assert coprime(r[i,j,l],r[i,j,m],q), (i,j,l,m)
        tested += 1
    assert tested + reflected == comb(k,4)
    assert tested - reflected == comb(k//2,2)
    assert (len(r),tested,reflected) == {16:(3654,11921,11830),32:(35990,261145,260710)}[d]
    return {"k":k,"D":d,"terminal_exponent":str((1-alpha)/2),
            "triples":len(r),"checked":tested,"reflected":reflected}


def binary_test():
    """Exhaust possible size-d fibers X at small degrees. Test telescoping product."""
    results = {}
    for d in range(3,11):
        k = 2*d-1
        tested = 0
        for x in combinations(range(k),d):
            y = [j for j in range(k) if j not in x]
            c = prod(y[0]-i for i in x)
            assert any(prod(j-i for i in x) != c for j in y[1:])
            tested += 1
        assert tested == comb(k,d)
        results[d] = tested
        assert sum(comb(i,d-1) for i in range(k)) == comb(k,d-1)
        assert sum(range(d-1,k)) - sum(range(d-1)) == d*d-1 > k
    z = F(10)
    limit = F(10*factorial(4)**2,factorial(7))
    assert limit == F(8,7) > 1
    for s in range(5,201):
        z *= F(s*s-9,s*s)
        assert z == limit*F((s+1)*(s+2)*(s+3),s*(s-1)*(s-2)) > limit
    return {"tested_fibers":results, "product_limit":str(limit)}


if __name__ == "__main__":
    print(json.dumps({"binary_test":binary_test(),"cubic_graph":[test(16),test(32)]},sort_keys=True))
