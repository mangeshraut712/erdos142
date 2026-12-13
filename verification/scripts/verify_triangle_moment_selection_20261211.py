#!/usr/bin/env python3
"""Check the restricted chirp moments and signed participation bound."""
from cmath import exp
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, prod, sqrt, tau


def multiplicity(freqs, k, p):
    sums = Counter((sum(c for c,t in terms) % p, sum(t for c,t in terms) % p)
                   for terms in combinations_with_replacement(freqs,k))
    return max(sums.values())


def restriction(p, Q, freqs, k, l1, roots, direct=False):
    m = len(freqs)
    same_curve = len({c for c,t in freqs}) == 1
    size = factorial(k)*multiplicity(freqs,k,p) + (0 if same_curve else m**k/sqrt(p))
    energy = sum(abs(Q[v])**2 for v in freqs)
    bound = l1**(2-1/k)*size**(1/k)
    assert energy <= bound+1e-12
    if direct and energy > 1e-18:
        # Extremizing coefficient vector in the dual estimate, plus a
        # different unit vector to exercise complex moment cross terms.
        vectors = [[Q[v]/sqrt(energy) for v in freqs],
                   [roots[j*j % p]/sqrt(m) for j in range(m)]]
        for coeff in vectors:
            g = [sum(z*roots[(c*x*x+t*x) % p] for z,(c,t) in zip(coeff,freqs))
                 for x in range(p)]
            assert sum(abs(z)**(2*k) for z in g)/p <= size*(1+1e-12)
    return bound


def case(p, H, coords, host, A):
    w, a = len(host)/p, len(A)/len(host)
    roots = [exp(1j*tau*j/p) for j in range(p)]
    u = [(x in A)-a*(x in host) for x in range(p)]
    assert abs(sum(u))<1e-12
    Q = {(c,t):sum(u[x]*roots[(-c*x*x-t*x) % p] for x in range(p))/p
         for c,t in product(range(p), repeat=2)}
    U = w*a*(1-a)
    l1 = sum(map(abs,u))/p
    assert abs(l1-2*U)<1e-12
    S = list(combinations(range(4),3))
    def tent(x):
        return max(0,H+1-min(x % p,(-x) % p))/(H+1)
    # Calculate the physical cubic and compute the independent three-variable
    # weight spectrum by orthogonality of the nonnegative tent on F_p^3.
    def lifted(v,y,z):
        return prod(tent(c*y+b*v)*(tent(c*z) if c else 1) for c,b in coords)
    physical = sum(lifted(h,2*x*h,h*h)*sum(prod(u[(x+i*h) % p] for i in s) for s in S)
                   for x,h in product(range(p),repeat=2))/p**2
    changes = {(0,0,0):1.}
    kernel = [abs(sum(roots[-t*x % p] for x in range(H+1)))**2/(p*(H+1)) for t in range(p)]
    for c,b in coords:
        for direction in ([(c,0,b),(0,c,0)] if c else [(0,0,b)]):
            new = Counter()
            for v,weight in changes.items():
                for j,harmonic in enumerate(kernel):
                    key = tuple((l+j*d) % p for l,d in zip(v,direction))
                    new[key] += weight*harmonic
            changes = new
    mu = changes[(0,0,0)]
    assert abs(mu-sum(lifted(*v) for v in product(range(p),repeat=3))/p**3)<1e-12
    direct_tests = 0
    for freqs in ([(0,1),(0,2),(0,3)],[(1,0),(1,2),(0,3),(2,1)],[(0,1),(0,p-1),(1,0),(p-1,0)]):
        for k in (2,3,4,6):
            restriction(p,Q,freqs,k,l1,roots,True)
            direct_tests += 1
    if physical >= -1e-10:
        return direct_tests,0,False
    D = -physical
    cut = D/(24*U)
    heavy = [v for v,q in Q.items() if abs(q)>=cut]
    degree = Counter()
    deficit = 0.
    absolute = 0.
    for first,second in product(heavy,repeat=2):
        third = tuple((-i-j) % p for i,j in zip(first,second))
        factors = [Q[first],Q[second],Q[third]]
        if abs(factors[-1]) < cut or prod(factors).real >= 0:
            continue
        triad = (first,second,third)
        def weight(order):
            return sum(changes.get(((-sum(i*c for i,(c,t) in zip(s,order))) % p,
                                    (-sum(i*i*c for i,(c,t) in zip(s,order))) % p,
                                    (-sum(i*t for i,(c,t) in zip(s,order))) % p),0.) for s in S)
        # Permutations include multiplicities for repeated frequencies.
        symmetrized = sum(weight(order) for order in permutations(triad))/6
        if symmetrized==0:
            continue
        degree[first] += symmetrized/(4*mu)
        deficit -= weight(triad)*prod(factors).real
        absolute += symmetrized*abs(prod(factors))
    max_q = max(abs(Q[v]) for v in degree)
    weighted_energy = sum(b*abs(Q[v])**2 for v,b in degree.items())
    assert D/2 <= deficit+1e-11 <= absolute+2e-11
    assert absolute <= 4*mu*max_q*weighted_energy+1e-11
    freq_list = sorted(degree)
    # A partition into small blocks makes an exact multiset enumeration
    # possible even for all participating small-field frequencies at k=6.
    blocks = [freq_list[i:i+3] for i in range(0,len(freq_list),3)]
    for k in (3,4,6):
        cap = sum(max(degree[v] for v in block)*restriction(p,Q,block,k,l1,roots)
                  for block in blocks)
        assert weighted_energy <= cap+1e-11
        assert max_q/w+1e-11 >= D/(8*mu*w*cap)
    return direct_tests,3, D >= a**3*w*mu-1e-12


if __name__ == '__main__':
    data = [(7,0,[(0,1)],set(range(6)),{0,1,3,4}),
            (11,2,[(0,1)],set(range(11)),{0,1,3,4,6,8,9}),
            (13,3,[(0,1)],set(range(13)),{0,1,2,4,5}),
            (11,2,[(0,1),(1,1)],set(range(9)),{0,1,3,4,6,8}),
            (7,1,[(1,0)],set(range(7)),{0,1,2,4,5})]
    # At H=0 the first host uses its prescribed radius; its deficit is exactly
    # a^3 w mu at a=2/3. It tests the finite lemma independently of T5.
    assert Fraction(4)*Fraction(2,3)*Fraction(1,3)*Fraction(1,3)==Fraction(2,3)**3
    direct = cubic = eligible_deficit = 0
    for args in data:
        d,c,good = case(*args)
        direct += d
        cubic += c
        eligible_deficit += good
    assert cubic >= 6 and eligible_deficit > 0
    print(f'{direct} restricted-moment checks; {cubic} signed-degree selections; {eligible_deficit} deficits at or above the stated threshold')
