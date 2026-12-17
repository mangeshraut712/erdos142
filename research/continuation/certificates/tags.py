"""Exact residue and layer tests for BATCH_SHARPNESS.tex."""
from fractions import Fraction as F
from itertools import product
from math import prod
from collections import Counter
import json


def count():
    n = 2
    j = 2
    moduli = (3,5,7,11,13,17)
    sizes = (1,3,4,2,5,6)
    m = n*j
    # Count the elements of the single cyclic group via their remainders.
    events = []
    for x in range(prod(moduli)):
        a = [int(x % p < s) for p,s in zip(moduli,sizes)]
        if sum(a[:n]) != 1:
            continue
        group = a.index(1)
        if all(a[n+group*j:n+(group+1)*j]):
            events.append(tuple(a))
    prior = tuple(F(s,p) for p,s in zip(moduli,sizes))
    weights = [prior[h]*prod(1-prior[t] for t in range(n) if t != h)
               *prod(prior[n+h*j:n+(h+1)*j]) for h in range(n)]
    assert sum(weights) == F(len(events),prod(moduli))

    def power(coords):
        obs = Counter(tuple(a[i] for i in coords) for a in events)
        return sum((F(c,len(events))**2 /
                    prod(prior[i] if b else 1-prior[i] for b,i in zip(key,coords)))
                   for key,c in obs.items())
    projections = []
    for i in range(m):
        w = weights[i//j] / sum(weights)
        u = prior[i//j]
        v = prior[n+i]
        a = (1-w)**2/(1-u) + w**2/(u*v)
        c = (1-w)**2/(1-u) + w**2/u if i%j else F(1)
        assert a == power([i//j,n+i])
        assert c == power([i//j] if i%j else [])
        projections.append(a-c)
    for mask in range(1<<m):
        ids = [i for i in range(m) if (mask >> i) & 1]
        obs = sorted(set([i//j for i in ids]+[n+i for i in ids]))
        assert power(obs) >= 1+sum(projections[i] for i in ids)
    return len(events),prod(moduli),1<<m


def tests():
    rounds = 0
    for n in (1024,2000,10007,2**32):
        for j in (1,2,n,n**2):
            for R in (512,1024,8191,n**4):
                u = F(512,n*n)
                w = F(1,n)
                m = n*j
                mass = (1-w)**2/(1-u)
                c = mass + w*w/u
                a = mass + R*w*w/u
                M = w*R/u
                assert 1 <= c < 1+F(4,1000)
                assert a >= F(199,100) and c < F(97,100)*a <= a <= M
                assert F(1,n) <= a/M <= F(2,n)
                assert n*u*(1-(n-1)*u) >= n*u/2
                if j <= 100 and n<=10007:
                    assert R**j / (n*u*(1-u)**(n-1)) >= 1+m*(a-c)
                rounds += 1
    return rounds


def rounded():
    # At the numerical lower endpoint use the actual +/- rounding window.
    tests = 0
    for n in (1024,2000,3001):
        for j in (1,7,10):
            for R in (512,512**4):
                m = n*j
                d = F(1,m**3)
                u = F(512,n*n)
                v = F(1,R)
                # Bound w_s by cancelling the common product of all unmarked probabilities.
                ratio = ((1+d)/(1-d))**(1+j)*(1-u*(1-d))/(1-u*(1+d))
                a0 = F(1,n)/ratio
                a1 = F(1,n)*ratio
                for w,x,y in product((a0,a1),(u*(1-d),u*(1+d)),(v*(1-d),v*(1+d))):
                    c = (1-w)**2/(1-x)+w*w/x
                    a = (1-w)**2/(1-x)+w*w/(x*y)
                    peak = w/(x*y)
                    assert c < F(1004,1000) and a>F(198,100) and peak >= a
                    tests += 1
    return tests


if __name__ == '__main__':
    ev,sites,cuts = count()
    print(json.dumps({'sites':sites,'hits':ev,'subfamilies':cuts,
                      'parameters':tests(),'rounding':rounded()},sort_keys=True,indent=2))

