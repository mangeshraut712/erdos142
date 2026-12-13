#!/usr/bin/env python3
"""Check the positive parabola smoothing and its same-translate increment."""
from cmath import exp
from fractions import Fraction as Fr
from itertools import combinations, product
from math import prod, sqrt, tau

from verify_cubic_selection_20261211 import radius_modes, tent


TRIPLES = tuple(combinations(range(4), 3))


def check_case(p, radius, coords, occupied, box):
    points = list(product(range(p), repeat=2))
    roots = [exp(1j*tau*k/p) for k in range(p)]
    def inner(alpha, z):
        return alpha[0]*z[0] + alpha[1]*z[1]
    def distance(x):
        return min(x % p, (-x) % p)
    phi = [(x*x % p, x) for x in range(p)]
    host = {x for x in range(p) if all((c*x*x+b*x-first) % p < width
                                      for c,b,first,width in coords)}
    occupied = host & occupied
    assert 0 < len(occupied) < len(host)
    w, a = Fr(len(host), p), Fr(len(occupied), len(host))
    u = [int(x in occupied)-a*int(x in host) for x in range(p)]
    V = {z for z in points if all(distance(inner(alpha, z)) <= width for alpha,width in box)}
    beta = Fr(len(V), p*p)
    overlaps = dict.fromkeys(points, 0)
    for s, t in product(V, repeat=2):
        overlaps[(s[0]-t[0]) % p, (s[1]-t[1]) % p] += 1
    K = {z: Fr(card * p*p, len(V)**2) for z, card in overlaps.items()}
    kh = {alpha: abs(sum(roots[-inner(alpha,z) % p] for z in V)/len(V))**2 for alpha in points}
    assert sum(K.values()) == p*p and K[0,0] == 1/beta
    assert abs(sum(kh.values()) - float(1/beta)) < 1e-10
    for alpha in points:
        direct = sum(float(K[z])*roots[-inner(alpha,z) % p] for z in points)/(p*p)
        assert abs(direct - kh[alpha]) < 1e-10 and kh[alpha] <= 1+1e-12

    matrix = [[K[(sx-tx) % p, (sy-ty) % p]/p for tx,ty in phi] for sx,sy in phi]
    rows = [sum(row) for row in matrix]
    g = 1/(float(beta)*sqrt(p))
    assert all(p*beta**2*(r-1)**2 <= 1 for r in rows)
    assert all(row[j] == matrix[j][i] for i,row in enumerate(matrix) for j in range(p))
    def smooth(f):
        return [sum(weight*y for weight,y in zip(row, f)) for row in matrix]
    v, Ps = smooth(u), smooth([int(x in host) for x in range(p)])
    energy = sum(z*z for z in u)/p
    assert energy == w*a*(1-a)
    for f in (u, [Fr((x*x+3*x) % 7-3) for x in range(p)]):
        assert sum(z*z for z in smooth(f)) <= max(rows)**2 * sum(z*z for z in f)
    assert all(0 <= z <= max(rows) for z in Ps) and sum(Ps)/p <= max(rows)*w
    def spectrum(f):
        return {alpha: sum(float(z)*roots[-inner(alpha,xy) % p] for z,xy in zip(f,phi))/p
                for alpha in points}
    Q, Qv = spectrum(u), spectrum(v)
    weighted_energy = sum(kh[alpha]*abs(Q[alpha])**2 for alpha in points)
    physical_energy = sum(s*t for s,t in zip(u,v))/p
    assert abs(weighted_energy-float(physical_energy)) < 1e-11
    assert 0 <= physical_energy <= max(rows)*energy
    weighted_cost = sum(kh[alpha]*abs(Q[alpha]) for alpha in points)/sqrt(p)
    cauchy_bound = sqrt((1+g)*float(energy/beta)/p)
    l1_bound = g*float(sum(map(abs,u))/p)
    assert weighted_cost <= min(l1_bound, cauchy_bound)+1e-11
    e = min(l1_bound, cauchy_bound)
    assert abs(sum(v)/p) <= e + 1e-12
    filtered = {alpha: kh[alpha]*Q[alpha] for alpha in points}
    gram = {alpha: sum(roots[inner(alpha,xy) % p] for xy in phi)/p for alpha in points}
    for c,t in points:
        reconstructed = sum(filtered[k,s]*gram[(k-c) % p, (s-t) % p] for k,s in points)
        assert abs(Qv[c,t]-reconstructed) < 1e-11
        assert abs(Qv[c,t]-filtered[c,t]) <= e+1e-11

    # Compute the two physical signed cubics before any Fourier operations.
    weights = {(x,h): prod(tent((2*c*x+b)*h,p,radius) * (tent(c*h*h,p,radius) if c else 1)
                            for c,b,_,_ in coords) for x,h in points}
    def cubic(f):
        return sum(wt*sum(prod(f[(x+i*h) % p] for i in S) for S in TRIPLES)
                   for (x,h),wt in weights.items())/(p*p)
    original, physical = cubic(u), cubic(v)
    modes = radius_modes(coords, p, radius, roots)
    signed = smoothed = attenuated = loss = 0.
    for S in TRIPLES:
        i,j,k = S
        ds = (j-k, k-i, i-j)
        for (C,N,eta), wt in modes.items():
            slopes = []
            for l in S:
                a1,a2 = (index for index in S if index != l)
                slopes.append((N-(a1+a2)*C)*pow((l-a1)*(l-a2), -1, p) % p)
            shift = eta*pow(i-j, -1, p) % p
            for t in range(p):
                alphas = [(-c % p, (d*t-z) % p) for c,d,z in zip(slopes,ds,(shift,-shift,0))]
                real = prod(Q[alpha] for alpha in alphas).real
                retention = prod(kh[alpha] for alpha in alphas)
                signed += wt*real
                smoothed += wt*prod(Qv[alpha] for alpha in alphas).real
                attenuated += wt*retention*real
                loss += wt*max(-real, 0)*(1-retention)
    assert abs(float(original)-signed) < 1e-10 and abs(float(physical)-smoothed) < 1e-10
    assert attenuated <= float(original)+loss+1e-10
    assert abs(float(physical)-attenuated) <= 12*e*(1+g)**2*float(energy)+1e-10

    # Compute the candidate cells independently of the convolution matrix.
    # On each row verify both identities, then find a single actual translate
    # with *both* gains whenever the stated pointwise criterion holds.
    kappa = Fr(1,1000)
    hits = 0
    for x,(sx,sy) in enumerate(phi):
        sums = []
        for tx,ty in V:
            translate = (sx-tx, sy-ty)
            C = [y for y in host if ((phi[y][0]-translate[0]) % p,
                                     (phi[y][1]-translate[1]) % p) in V]
            sums.append((sum((u[y] for y in C),Fr(0))/p, Fr(len(C),p)))
        assert sum(z for z,m in sums) == len(V)*beta*v[x]
        assert sum(m for z,m in sums) == len(V)*beta*Ps[x]
        if v[x] > kappa*a*(Ps[x]+w):
            hits += 1
            z,m = max(sums, key=lambda pair: pair[0]-kappa*a*pair[1])
            assert z > kappa*a*(m+beta*w) and m > 0
            assert z/m > kappa*a and m/w > kappa*a*beta
    extra_mu_fails = attenuated > float(original) + modes[0,0,0]*loss + 1e-9
    return hits, loss, float(original) < -1e-12, extra_mu_fails, cauchy_bound < l1_bound


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    cases = [(7, 1, [(0,1,0,7)], {0,1,2}, [((0,1),1)]),
             (7, 1, [(0,1,0,7)], {3,4,5,6}, [((0,1),1)]),
             (7, 1, [(1,0,0,5)], {0,1,6}, [((1,0),2), ((1,1),1)]),
             (11, 2, [(0,1,8,9), (1,1,7,9)], {0,1,4,7}, [((0,1),1), ((1,1),2)]),
             (7, 2, [(1,0,0,6), (1,0,0,6)], {0,1,6}, [((1,1),2)]),
             (7, 1, [(0,1,0,7)], {0,1,2}, [])]
    results = [check_case(*args) for args in cases]
    hits = sum(item[0] for item in results)
    assert hits >= 3 and any(item[1] > 1e-8 for item in results)
    assert any(item[2] for item in results) and any(item[3] for item in results)
    assert any(item[4] for item in results)
    print(f'{len(results)} linear, quadratic and mixed presentation/Bohr cases passed.')
    print(f'Exact convolution and cell identities; {hits} positive rows led to simultaneous density and mass gains.')
    print('Direct signed cubics, attenuation losses and Fourier comparisons passed (absolute tolerance 1e-10).')
