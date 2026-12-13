"""Exact checks of the finite hypotheses and recurrences for algebraic_shells.tex."""
import json
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt


def prime(q):
    return q > 1 and all(q % i for i in range(2,isqrt(q)+1))


def fixed_shape(d, q):
    """P5 shape G for 2d-2 slots. Coefficients are in descending powers of t."""
    k = 2*d-2
    w = [1] + [0]*k
    for i in range(k):
        for m in range(i+1,0,-1):
            w[m] = (w[m] - i*w[m-1]) % q
    g = [1]
    for m in range(1,d-1):
        g.append(((w[m] - sum(g[j]*g[m-j] for j in range(1,m)))*((q+1)//2)) % q)
    for m in range(d-1):
        assert sum(g[j]*g[m-j] for j in range(m+1))%q == w[m]
    return [sum(x**(d-1-j)*g[j] for j in range(d-1))%q for x in range(k)]


def no_collinear_triple(d, q):
    y = fixed_shape(d,q)
    k = 2*d-2
    tested = 0
    for i,j,l in combinations(range(k),3):
        assert ((y[i]-y[j])*(i-l) - (y[i]-y[l])*(i-j))%q, (d,i,j,l)
        tested += 1
    assert tested == comb(k,3)
    return tested


def sqrt_recurrence(n):
    """Check the homogeneous recurrence and first-order expansion as exact polynomials.
    Entry c[j][i] is the coefficient of b^i a^(j-2i)."""
    c = [[F(1)],[F(1)]]
    def coef(j,i):
        return c[j][i] if 0 <= i < len(c[j]) else F(0)
    for j in range(2,n):
        c.append([((3-2*j)*coef(j-1,i)+(3-j)*(coef(j-2,i)+coef(j-2,i-1)))/j
                  for i in range(1+j//2)])
        assert c[j][:2] == [0,F((-1)**(j-2),2)]
        for i in range(1+j//2):
            assert sum(coef(m,l)*coef(j-m,i-l) for m in range(j+1)
                       for l in range(max(0,i-(j-m)//2),min(i,m//2)+1)) == int(j==2)
    return n-1


if __name__ == "__main__":
    q = 1_000_000_007
    assert prime(q)
    results = {"coefficient_degree":sqrt_recurrence(24),"prime":q,"inputs":{}}
    for d,r in [(8,11),(16,19),(32,37),(64,67),(128,131)]:
        assert prime(r) and d+2 <= r <= 2*d-2
        for e in (1,2):
            k = 2*d-e
            alpha = F(e,d-e)
            beta = (1-alpha)/2
            assert 2+e-alpha*k <= 1-alpha
            row = {"D":d,"binary_prime":r,"terminal_exponent":str(beta),"loss":str(1-beta)}
            if e == 2:
                assert 3-alpha*(d-1) == 1-alpha
                assert 2-alpha*(d-1) < 1-alpha
                assert 2*d-4 > d
                row["noncollinear_triples"] = no_collinear_triple(d,q)
            results["inputs"][k] = row
    print(json.dumps(results,sort_keys=True))
