#!/usr/bin/env python3
"""Directed exact checks for product selection obstruction."""
from itertools import product
from fractions import Fraction as Q
import json


def centered(x,n):
    return min(x%n,(-x)%n)


def digit_tests():
    # d=2, k=2, single tag, B>2!*K^2.
    count = 0
    for b in (11,13,17):
        cells = range(b*b)
        rows = list(product((1,2),repeat=2))
        for u,v in rows:
            for x in cells:
                form = (u*(x%b)+v*(x//b))*b
                chi = (u*b+v)*x
                assert centered(chi-form,b*b) <= 4*b
                count += 1
        for (u,v),(z,t) in product(rows,repeat=2):
            if u*t == z*v:
                continue
            pairs = {((u*x+v*y)%b,(z*x+t*y)%b) for x,y in product(range(b),repeat=2)}
            assert len(pairs) == b*b
    return count


def labels():
    # A small analogue with one active tag and two observations. Check the
    # lower first moment and the exact action of a shift on character tests.
    b,n = 13,4
    score = 0
    for x in product(range(b),repeat=n):
        if sum(v == 0 for v in x) == 1:
            k = int(x[0] == 0 or x[1] == 0)
            score += Q(1+2*k,2)
    assert score == n*(b-1)**(n-1)
    q,m = 7,3
    cases = 0
    for n in (353,407):
        for c in (3,14,109):
            good = [t for t in range(n) if centered(t*c,n)*q*m <= n]
            for x in range(n):
                a = centered(x*c,n)*q*m
                if a > (2*m-1)*n:
                    continue
                t = max(0,(a+n-1)//n-m)
                for y in good:
                    assert centered((x+y)*c,n)*q*m <= (m+1+t)*n
                    cases += 1
    return cases


def bounds():
    for m,p in ((8,2),(27,3),(64,4),(216,6),(1000,10),(10**6,100)):
        K = m**8
        n = K**(6*p)
        r = n//K
        D = 8*p
        ell = r//K**(2*p)
        q = n*K
        assert ell == K**(4*p-1)
        assert Q(m,K)**(4*p)+Q(1,K)**(4*p) <= Q(2,K**(7*p//2))
        assert 6*K**(2*p)*K**p < K**(7*p//2)
        # Checked without forming (N+1)^(m+1).
        assert 21*m*(m+1) < p*ell
        assert 5*K**(2*p)*ell <= 3**p*q
        assert 10*K*r <= 10*q//K
        assert Q(1,2)*(1+Q(13,K)) <= Q(3,5)
        assert 2*n < (2*K*q)**2


if __name__ == '__main__':
    bounds()
    print(json.dumps(dict(status="passed", digit_errors=digit_tests(),shift_cases=labels()),indent=2))

