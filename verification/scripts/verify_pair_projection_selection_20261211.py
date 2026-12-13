#!/usr/bin/env python3
"""Check projected-pair phase bounds and the explicit fixed-digit orbit."""
import cmath
from fractions import Fraction
from itertools import permutations
from math import factorial, isqrt, pi, prod


def chirp_max(p, host, occupied, roots, curves):
    density = len(occupied) / len(host)
    return max(abs(sum(((x in occupied) - density) * roots[(c*x*x+t*x) % p]
                       for x in host)) / len(host)
               for c, t in curves if c % p or t % p)


def check_unweighted(p, host, occupied, roots):
    n, k = len(host), len(occupied)
    a = Fraction(k, n)
    checks = observed = 0
    for c, t in ((0, 1), (1, 0), (1, 2)):
        first = [(c*x*x+t*x) % p for x in range(p)]
        degree = 2 if c else 1
        delta = chirp_max(p, host, occupied, roots, ((j*c,j*t) for j in range(1,p)))
        for b, v in ((0, -2), (2, 1)):
            second = [(b*x*x+v*x) % p for x in range(p)]
            e = 2 if b else 1
            counts = [0] * p
            mixed = [0] * p
            for x in host:
                for y in occupied:
                    z = (first[x]+second[y]) % p
                    mixed[z] += 1
                    counts[z] += x in occupied
            support = {z for z in range(p) if counts[z]}
            tests = [support, {max(range(p), key=counts.__getitem__)}, set(range(0,p,2))]
            if len(support) < p:
                tests.append(set(range(p)) - support)
            for test in tests:
                s = Fraction(len(test),n)
                theta = Fraction(sum(counts[z] for z in test),k*k)
                theta0 = Fraction(sum(mixed[z] for z in test),n*k)
                assert theta0 <= degree*s
                lower_sq = a**3*(theta-theta0)**2/(e*s)
                assert delta**2 + 1e-12 >= float(lower_sq)
                observed += theta > degree*s
                checks += 1
    return checks, observed


def check_weighted(p, host, occupied, roots):
    n, k = len(host), len(occupied)
    a, w = Fraction(k,n), Fraction(n,p)
    checks = 0
    for radius, linear, quadratic in ((1,(1,),()), (2,(1,),((1,2),)),
                                     (3,(),((1,0),(1,0)))):
        scale = (radius+1)**(len(linear)+2*len(quadratic))
        curves = ((c,t) for c in (range(p) if quadratic else (0,)) for t in range(p))
        delta = chirp_max(p,host,occupied,roots,curves)
        def factor(z):
            return max(0, radius+1-min(z % p,(-z) % p))
        for i,j,l in permutations(range(4),3):
            diff, occ, mixed = [[0]*p for _ in range(3)]
            for x in range(p):
                for h in range(p):
                    r,v,y = ((x+m*h) % p for m in (i,j,l))
                    if v not in occupied or r not in host:
                        continue
                    weight = prod(factor(z*h) for z in linear)
                    weight *= prod(factor((2*c*x+t)*h)*factor(c*h*h) for c,t in quadratic)
                    occ[y] += weight*(r in occupied)
                    mixed[y] += weight
                    diff[y] += weight*(n*(r in occupied)-k)
            # For each y this numerator equals p*n*scale times its conditional mean.
            energy = Fraction(sum(v*v for v in diff),p*(p*n*scale)**2)
            assert float(energy) <= float(a*w**3)*delta**2 + 1e-14
            for test in ({max(range(p),key=occ.__getitem__)},set(range(1,p,2))):
                theta = Fraction(sum(occ[y] for y in test), k*k*scale)
                theta0 = Fraction(sum(mixed[y] for y in test), n*k*scale)
                signed = Fraction(sum(diff[y] for y in test),p*p*n*scale)
                assert signed == (a*w)**2*(theta-theta0)
                s = Fraction(len(test),n)
                assert theta0 <= s and delta**2+1e-12 >= float(a**3*(theta-theta0)**2/s)
                checks += 1
    return checks


def digit_orbits():
    # Materialize a smaller permutation orbit to test the no-carry argument,
    # all three distinct gap patterns, and the named rounded character.
    base = 13
    orbit = {sum(d*base**j for j,d in enumerate(v)) for v in permutations((0,1,2,3))}
    n = base**4
    p = 4000037
    assert all(p % d for d in range(2,isqrt(p)+1)) and 128*n < p
    assert max(3*x for x in orbit) < p
    for x in orbit:
        for z in orbit-{x}:
            for m in (2,3):
                for l in range(1,m):
                    assert (pow(m,-1,p)*(l*x+(m-l)*z)) % p not in orbit
    assert len({x+y for x in orbit for y in orbit}) <= 7**4
    t = (p+base//2)//base
    root = lambda x: cmath.exp(-2j*pi*((t*x) % p)/p)
    actual = abs(sum(map(root,orbit))/len(orbit)-sum(map(root,range(n)))/n)
    assert actual > .5
    return len(orbit),actual


def explicit_large_case():
    e = 3217
    assert all(e % d for d in range(2,isqrt(e)+1))
    p = 2**e-1
    residue = 4
    for _ in range(e-2):
        residue = (residue*residue-2) % p
    assert residue == 0
    counts = [15]*11 + [14]*21
    d = sum(counts)
    assert d == 459 and sum(i*i*c for i,c in enumerate(counts)) == 146209
    n = 127**d
    k = factorial(d)//prod(factorial(c) for c in counts)
    assert k * prod(factorial(c) for c in counts) == factorial(d)
    assert 128*n < p < 1024*n and n%127 == 0
    assert k*2**1012 > n > 4*k and k*k > 48*2300*n
    assert (e-1)*Fraction(2,3)>2100 and e*Fraction(7,10)<2300
    # log(1024)+log(48)+log(2300) < 20 via exp(20) > (8/3)^20.
    assert 1024*48*2300*3**20 < 8**20
    assert 63**d*2**450 < n
    assert 3*31<127 and 4*31<127 and 3*n<p
    t = (p+63)//127
    assert 2*abs(127*t-p) <= 127
    # 1/sqrt(2)>7/10 and pi<4.
    assert 2*7**2 < 10**2 and Fraction(7,10)-8*Fraction(n,p)>Fraction(1,2)


if __name__ == '__main__':
    unweighted = weighted = positive = 0
    for p in (7,11,13,17):
        roots = [cmath.exp(-2j*pi*t/p) for t in range(p)]
        for host in (set(range(p)),set(range((2*p)//3))):
            occupied = {v for v in (0,1,3) if v in host}
            c,hits = check_unweighted(p,host,occupied,roots)
            unweighted += c
            positive += hits
            weighted += check_weighted(p,host,occupied,roots)
    assert positive > 0
    points, ratio = digit_orbits()
    explicit_large_case()
    print(f'{unweighted} unweighted tests ({positive} with positive occupancy-only bound); {weighted} original-tent tests')
    print(f'{points}-point digit orbit: named correlation/a={ratio:.6f}; exact M_3217 host and digit certificate passed')
