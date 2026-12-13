#!/usr/bin/env python3
"""Check the two mixed-tent retention bounds and the finite signed obstruction."""

from cmath import exp
from collections import defaultdict
from fractions import Fraction as Fr
from itertools import combinations, product
from math import floor, prod, sqrt, tau
from random import Random

from verify_cubic_selection_20261211 import radius_modes, tent


TRIPLES = tuple(combinations(range(4), 3))
TOL = 2e-10


def check_mixed_case(p, radius, coords, selected, W, grid):
    roots = [exp(1j*tau*x/p) for x in range(p)]
    points = list(product(range(p), repeat=2))
    host = {x for x in range(p) if all((c*x*x+b*x-start) % p < size
                                       for c, b, start, size in coords)}
    A = host & selected
    assert 0 < len(A) < len(host)
    a = Fr(len(A), len(host))
    u = [int(x in A)-a*int(x in host) for x in range(p)]
    energy = sum(z*z for z in u)/p
    rho = sum(abs(z) for z in u)/p
    assert rho == 2*energy
    Q = {(c, z): sum(float(v)*roots[(-c*x*x-z*x) % p]
                     for x, v in enumerate(u))/p for c, z in points}
    modes = radius_modes(coords, p, radius, roots)
    physical = sum(prod(tent((2*c*x+b)*h, p, radius)*(tent(c*h*h, p, radius) if c else 1)
                        for c, b, _, _ in coords) *
                   sum(prod(u[(x+i*h) % p] for i in S) for S in TRIPLES)
                   for x, h in points)/(p*p)
    nu = [0.]*p
    terms = defaultdict(float)
    offsets = []
    signed = 0.
    for S in TRIPLES:
        i, j, k = S
        ds = (j-k, k-i, i-j)
        assert sum(d*d for d in ds) <= 14
        adj = next(l for l in S if l+1 in S)
        signs = tuple(int(l == adj+1)-int(l == adj) for l in S)
        free = signs.index(0)
        assert ds[free] == -1 and sum(s*l for l, s in zip(S, signs)) == 1
        slot_laws = [defaultdict(float) for _ in S]
        for (C, N, beta), weight in modes.items():
            line = []
            for slot, (l, sign) in enumerate(zip(S, signs)):
                v, w = (n for n in S if n != l)
                denom = (l-v)*(l-w)
                assert 6 % denom == 0
                curv = ((v+w)*C-N)*pow(denom, -1, p) % p
                off = (curv, -sign*beta % p)
                line.append(off)
                slot_laws[slot][off] += weight
            neg_line_mass = 0.
            for t in range(p):
                alphas = tuple((c, (z+d*t) % p) for (c, z), d in zip(line, ds))
                assert alphas[free][1] == -t % p
                real = prod(Q[key] for key in alphas).real
                signed += weight*real
                neg_line_mass += max(0., -real)
                if real < 0:
                    nu[t] -= weight*real
                    terms[alphas] -= weight*real
            assert neg_line_mass <= float(rho*energy)+TOL

        # Check the exact Fejer product for every difference, even with
        # dependence or repetition among the host phase coefficients.
        for l, sign, law in zip(S, signs, slot_laws):
            v, w = (n for n in S if n != l)
            inv = pow((l-v)*(l-w), -1, p)
            for z, y in points:
                characteristic = sum(weight*roots[(c*z+t*y) % p]
                                     for (c, t), weight in law.items())
                shape = prod(tent((v+w)*c*inv*z-sign*b*y, p, radius) *
                             (tent(-c*inv*z, p, radius) if c else 1)
                             for c, b, _, _ in coords)
                assert abs(characteristic-float(shape)) < TOL
            offsets.append(law)
    assert abs(signed-float(physical)) < TOL
    assert abs(sum(nu)-sum(terms.values())) < TOL

    distances = [sum(m*(1-roots[t*h % p].real) for t, m in enumerate(nu))
                 for h in range(p)]
    def marginal(positions):
        return sum(distances[(y-z) % p] for y, z in product(positions, repeat=2))/len(positions)**2

    def check_cell(V):
        freq = {(c, t): abs(sum(roots[(c*z+t*y) % p] for z, y in V)/len(V))**2
                for c, t in points}
        loss = sum(m*(1-prod(freq[alpha] for alpha in alphas)) for alphas, m in terms.items())
        slices = defaultdict(list)
        for z, y in V:
            slices[z].append(y)
        e_slice = sum(len(ws)*marginal(ws) for ws in slices.values())/len(V)
        assert e_slice <= loss+TOL
        assert any(2*len(ws)*p >= len(V) and marginal(ws) <= 2*loss+TOL
                   for ws in slices.values())
        size = Fr(len(V),p)
        n = floor(size)
        ordered = sorted(distances)
        partial = float(size-n)*ordered[n] if n < p else 0.
        lower = (sum(ordered[:n])+partial)/float(size)
        assert lower <= e_slice+TOL
        return loss, freq

    # Use oblique and non-product sets for the converse.
    arbitrary = [[(z,y) for z,y in points if (z*z+2*z*y+y) % p < p//2],
                 [(z,y) for z,y in points if (z+y) % p < (p+1)//2],
                 [(z,y) for z,y in points if z == y], points]
    for v in arbitrary:
        check_cell(v)

    conditions = [(c*pow(6, -1, p), 0) for c, _, _, _ in coords if c]
    conditions += [(0, b) for _, b, _, _ in coords if b]
    cells = defaultdict(list)
    for z, y in points:
        if y in W:
            key = tuple(((c*z+b*y) % p)*grid//p for c,b in conditions)
            cells[key].append((z, y))
    k = sum(1+int(bool(c)) for c, _, _, _ in coords)
    omega_mass = marginal(W)
    good = False
    for V in cells.values():
        # The sum of the offset errors is checked before replacing it by
        # the coarse rank/width bound used in the theorem.
        loss, freq = check_cell(V)
        projected = sum(m*(1-freq[0,t]) for t, m in enumerate(nu))
        fejer_error = sum(sum(weight*(1-freq[h]) for h, weight in law.items())
                          for law in offsets)
        assert fejer_error <= 12*37*len(coords)*p/((radius+1)*grid)+TOL
        assert loss <= 28*projected+2*float(rho*energy)*fejer_error+TOL
        if 2*len(V)*grid**k >= p*len(W) and projected <= 2*omega_mass+TOL:
            assert loss <= 56*omega_mass+888*len(coords)*float(rho*energy)*p/((radius+1)*grid)+TOL
            good = True
    assert good
    return len(cells), float(physical) < -TOL, sum(nu), len(offsets)*p*p


def check_completion_expansion():
    # Check each multiplicity against the physical mixed tent on a signed
    # field before using absolute estimates for the very large prime.
    p, radius, seed = 29, 3, 4
    q, a = 0.037, 0.2
    eta = (radius+1)/p
    mu = eta**3
    f = [float(tent(x, p, radius)) for x in range(p)]
    roots = [exp(1j*tau*x/p) for x in range(p)]
    u = [2*q*(roots[seed*x % p].real - roots[2*seed*x % p].real) for x in range(p)]
    coeff = {sign*seed % p: q for sign in (-1,1)}
    coeff.update({sign*2*seed % p: -q for sign in (-1,1)})
    zero_weights = [eta**2*sum(f[x]*roots[-b*x % p] for x in range(p)).real/p for b in range(p)]
    T = signed = diagonal = singles = pairs = cubic = zero_cubic = 0.
    for x,h in product(range(p), repeat=2):
        F = f[h]*f[(2*x+1)*h % p]*f[h*h % p]/(p*p)
        zero_F = eta**2*f[h]/(p*p)
        v = [u[(x+i*h) % p] for i in range(4)]
        T += F
        singles += F*sum(v)
        pairs += F*sum(v[i]*v[j] for i,j in combinations(range(4),2))
        for S in TRIPLES:
            c = prod(v[i] for i in S)
            cubic += F*c
            zero_cubic += zero_F*c
            triple = F*prod(a+v[i] for i in S)
            if h:
                signed += triple
            else:
                diagonal += triple
    assert abs(signed+diagonal-(4*a**3*T + 3*a*a*singles + 2*a*pairs + cubic)) < TOL
    per_step = defaultdict(int)
    for S in TRIPLES:
        for freqs in product(coeff, repeat=3):
            if sum(freqs) % p == 0:
                assert abs(prod(coeff[t] for t in freqs)+q**3) < TOL
                per_step[-sum(i*t for i,t in zip(S,freqs)) % p] += 1
    assert sum(per_step.values()) == 24 and per_step[0] == 4
    assert abs(zero_weights[0]-mu) < TOL
    assert abs(zero_cubic+q**3*sum(zero_weights[b]*n for b,n in per_step.items())) < TOL


def check_proper_host_centering():
    for p, width in ((101,1), (211,2), (307,3)):
        host = {x for x in range(p) if (x-(p-1)//2) % p >= width
                and (x*x+x) % p >= width}
        assert 0 not in host and (p-1)//2 not in host
        assert ((p-1)//2*((p-1)//2+1)) % p >= width
        assert (-(p-1)//2) % p >= width
        w = Fr(len(host),p)
        b = 1-w
        assert b <= Fr(3*width,p) and w >= Fr(1,2)
        u = [Fr(0) if x == p-1 else Fr((-1)**x,2) for x in range(p)]
        assert sum(u) == 0
        U = sum(x*x for x in u)/p
        m0 = sum(u[x] for x in host)/len(host)
        v = [(u[x]-m0)*int(x in host) for x in range(p)]
        var = sum(x*x for x in v)/p
        assert sum(v) == 0 and b <= U/4
        assert U-var == sum(u[x]**2 for x in range(p) if x not in host)/p+w*m0*m0
        assert 0 <= U-var <= b
        scale2 = w*U/var
        assert scale2*var == w*U
        scaled = [sqrt(float(scale2))*float(z) for z in v]
        assert abs(sqrt(float(scale2))-1) <= 3*float(b/U)
        assert max(map(abs, scaled)) <= 1
        assert sum(abs(y-float(x)) for x,y in zip(u,scaled))/p <= 4*float(b/U)


def check_signed_obstruction():
    # Independently enumerate support relations for modular frequency blocks.
    rng = Random(142)
    p = 1_000_003
    for m in (5, 12, 25):
        while True:
            seeds = rng.sample(range(1,p), m)
            support = {(sign*s) % p for s in seeds for sign in (-2,-1,1,2)}
            triples = {(v,w,(-v-w) % p) for v,w in product(support, repeat=2)
                       if (-v-w) % p in support}
            if len(support) == 4*m and len(triples) == 6*m:
                break
        for s in seeds:
            assert (s,s,-2*s % p) in triples and (-s % p,-s % p,2*s % p) in triples
        for S in TRIPLES:
            i,j,k = S
            d = (j-k,k-i,i-j)
            active = {t for t in support if all((x*t) % p in support for x in d)}
            expected = {sign*s % p for s in seeds for sign in (-1,1)} if k-i == 2 else set()
            assert active == expected

    # Rigorous probability and error margins at the known Mersenne prime.
    p = 2**4253-1
    a = Fr(1,64*3000)
    U = a*(1-a)
    m = (1-a)//(36*a**3)
    q2 = U/(4*m)
    # 2800 < log p < 3000 via 2/3 < log 2 < 7/10.
    assert 4252*Fr(2,3) > 2800 and 4253*Fr(7,10) < 3000
    assert Fr(8,3)**13 > 96*3000 and 2*13 < Fr(2800,100)
    assert a >= Fr(1,64*2*2800)
    # A union over all ordered singleton, pair and triple coincidences.
    assert 10*((4*m)**3 + (4*m)**2 + 4*m) < p
    assert m//32 > 4260 and 1/(8*U) > 4260
    eta_lo = a*a/(96*3000)
    D_lo = a**3 * eta_lo**3
    assert eta_lo*p > 2
    assert (16*m*U)**2*q2*10_000 < p*D_lo**2
    assert 18*m*(Fr(2,m*m)+Fr(1,p)) < Fr(1,10)
    sigma_hi = Fr(1,2**2126)
    assert p*sigma_hi**2 > 1
    q_hi = 4*a*a
    assert q_hi*q_hi > q2
    X_hi = 4*m*q_hi
    delta_hi = Fr(m**4,4*p*p)/eta_lo**2
    ambient = (4*a**3+12*a*a*X_hi+12*a*X_hi**2+16*m*q_hi*U)*sigma_hi + Fr(32,p)
    relative = ambient/D_lo + (12*a*U + 20*m*q_hi**3)*delta_hi/a**3
    assert relative < Fr(1,100) and sigma_hi < eta_lo**3/100
    assert q2*U**2 < (Fr(301,100)*a**3)**2
    # The persistent negative mass divided by D is qU/a^3.
    assert q2*U**2 > (Fr(299,100)*a**3)**2
    assert Fr(299,100)*Fr(3,4)*Fr(1,2) > Fr(11,10)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    cases = [(7, 1, [(0,1,0,7)], {3,4,5,6}, {0,1,4,5,6}, 2),
             (7, 1, [(1,2,0,6)], {0,1,3,5}, {1,2,3,4}, 3),
             (11, 2, [(0,1,8,9),(1,1,7,9)], {0,1,4,7}, {1,2,4,7,9,10}, 2),
             (7, 2, [(1,0,0,6),(1,0,0,6)], {0,1,6}, {0,1,2,3}, 3)]
    results = [check_mixed_case(*args) for args in cases]
    assert any(x[1] for x in results) and all(x[2] > 1e-7 for x in results)
    check_completion_expansion()
    check_proper_host_centering()
    check_signed_obstruction()
    print(f'{len(cases)} cubics reconstructed; {sum(x[3] for x in results)} Fejer characteristic identities.')
    print(f'{sum(x[0] for x in results)} grid cells and {4*len(cases)} arbitrary sets passed marginal checks.')
    print('Mixed signed completion expansion, modular packets, and exact margins at 2^4253-1 passed.')
