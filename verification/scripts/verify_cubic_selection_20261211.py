#!/usr/bin/env python3
"""Check signed cubic selection and exact boundary counts on finite hosts."""

from cmath import exp
from fractions import Fraction as Fr
from itertools import combinations, product
from math import isqrt, log, prod, tau


SLOTS = tuple(combinations(range(4), 3))


def tent(x, p, H):
    v = x % p
    return Fr(max(0, H + 1 - min(v, p - v)), H + 1)


def radius_modes(coords, p, H, roots):
    weights = [abs(sum(roots[-t * x % p] for x in range(H + 1)))**2 / (p * (H + 1))
               for t in range(p)]
    modes = {(0, 0, 0): 1}
    for c, b, _, _ in coords:
        increments = [(c, 0, b)] + ([(0, c, 0)] if c else [])
        for shift in increments:
            new = {}
            for mode, weight in modes.items():
                for t, ft in enumerate(weights):
                    key = tuple((m + t * s) % p for m, s in zip(mode, shift))
                    new[key] = new.get(key, 0) + weight * ft
            modes = new
    assert abs(sum(modes.values()) - 1) < 1e-12
    return modes


def check_case(p, H, coords, selected):
    def locations(x):
        return [(c*x*x + b*x - first) % p for c, b, first, _ in coords]

    host = {x for x in range(p) if all(v < coord[3] for v, coord in zip(locations(x), coords))}
    A = host & selected
    assert 0 < len(A) < len(host)
    a = Fr(len(A), len(host))
    u = [int(x in A) - a * int(x in host) for x in range(p)]
    boundary = set()
    cover_size = 0
    for j, coord in enumerate(coords):
        for end in (False, True):
            sliver = set()
            for x in host:
                where = locations(x)[j]
                if (coord[3] - 1 - where if end else where) < 12*H:
                    sliver.add(x)
            cover_size += len(sliver)
            boundary |= sliver
    k = sum(1 + bool(c) for c, *_ in coords)
    assert cover_size <= 24 * k * H

    full = restricted = actual_boundary_cost = 0
    degrees = [[Fr(0) for x in range(p)] for i in range(4)]
    for x, h in product(range(p), repeat=2):
        weight = prod(tent((2*c*x+b)*h, p, H) * (tent(c*h*h, p, H) if c else 1)
                      for c, b, _, _ in coords)
        sites = [(x + i*h) % p for i in range(4)]
        for i in range(4):
            degrees[i][sites[i]] += weight / p
        for S in SLOTS:
            term = weight * prod(u[sites[i]] for i in S)
            full += term
            if sites[6 - sum(S)] in host:
                restricted += term
            elif term:
                assert sites[S[0]] in boundary
    for S in SLOTS:
        actual_boundary_cost += sum(abs(u[v]) * degrees[S[0]][v] for v in boundary) / p
    full /= p*p
    restricted /= p*p
    assert abs(full - restricted) <= actual_boundary_cost
    # The examples use at most one linear and one independent quadratic generator,
    # for which the correlations in M4 factor and mu is exactly ((H+1)/p)^k.
    mu = Fr(H+1, p)**k
    b, occupied_boundary = Fr(len(boundary),p), Fr(len(boundary & A),p)
    assert actual_boundary_cost <= 4*((mu + Fr(1, isqrt(p)))*(occupied_boundary + a*b) + Fr(1, p))

    roots = [exp(1j * tau * x / p) for x in range(p)]
    modes = radius_modes(coords, p, H, roots)
    assert abs(modes[0,0,0] - float(mu)) < 1e-12
    assert max(modes.values()) <= float(mu) + 1e-12
    Q = [[sum(float(ux) * roots[(-c*x*x-z*x) % p] for x, ux in enumerate(u)) / p
          for z in range(p)] for c in range(p)]
    energy = sum(v*v for v in u)/p
    assert all(abs(sum(abs(z)**2 for z in row) - float(energy)) < 1e-12 for row in Q)
    fourth = sum(abs(z)**4 for row in Q for z in row)
    assert abs(fourth - float(2*energy**2 - sum(v**4 for v in u)/(p*p))) < 1e-12
    magnitudes = sorted((abs(z) for row in Q for z in row), reverse=True)
    peak = magnitudes[0]
    partial_energy = 0
    for count, magnitude in enumerate(magnitudes, start=1):
        partial_energy += magnitude*magnitude
        assert partial_energy <= float(energy)*(1 + (count-1)/p**0.5) + 1e-12
        if magnitude*magnitude > float(energy)/p**0.5:
            assert count*(magnitude*magnitude - float(energy)/p**0.5) <= float(energy)*(1-1/p**0.5) + 1e-12
    cutoff = float(-full / (24*energy)) if full < 0 else 0
    discarded = signed_count = negative_large = 0
    reconstructed = 0j
    for S in SLOTS:
        i, j, kslot = S
        direction = (j-kslot, kslot-i, i-j)
        for (C, N, beta), weight in modes.items():
            gamma = []
            for slot in S:
                other = [l for l in S if l != slot]
                denom = (slot-other[0])*(slot-other[1])
                gamma.append((N - sum(other)*C)*pow(denom, -1, p) % p)
            theta_i = beta * pow(i-j, -1, p) % p
            theta = (theta_i, -theta_i, 0)
            for t in range(p):
                factors = [Q[-c % p][(d*t-phi) % p] for c, d, phi in zip(gamma, direction, theta)]
                term = prod(factors)
                reconstructed += weight * term
                if min(map(abs, factors)) < cutoff:
                    discarded += weight * abs(term)
                elif term.real < 0:
                    signed_count += weight
                    negative_large -= weight * term.real
    assert abs(reconstructed - float(full)) < 1e-10
    if full < 0:
        assert discarded <= float(-full)/2 + 1e-10
        assert negative_large + 1e-10 >= float(-full)/2
        assert signed_count > 0 and peak**3 * signed_count + 1e-10 >= float(-full)/2
        # Independent enumeration using only additive pairs of heavy chirps.
        spectrum = {(c,z) for c in range(p) for z in range(p) if abs(Q[c][z]) >= cutoff}
        assert len(spectrum) * cutoff**4 <= fourth + 1e-12
        reduced_count = 0
        adverse_pairs = 0
        for first, second in product(spectrum, repeat=2):
            third = tuple((-x-y) % p for x,y in zip(first, second))
            if third not in spectrum:
                continue
            triad = (first, second, third)
            if prod(Q[c][z] for c,z in triad).real >= 0:
                continue
            adverse_pairs += 1
            for S in SLOTS:
                C = -sum(l*c for l,(c,_) in zip(S,triad)) % p
                N = -sum(l*l*c for l,(c,_) in zip(S,triad)) % p
                beta = -sum(l*z for l,(_,z) in zip(S,triad)) % p
                reduced_count += modes.get((C,N,beta), 0)
        assert abs(reduced_count - signed_count) < 1e-9
        assert reduced_count <= 4 * float(mu) * adverse_pairs + 1e-9
    return full < 0


def check_prescribed_radius_jump():
    # A rank-one interval and its occupied leftmost subinterval. Bounds on log p
    # suffice for exact checks involving the unknown floor of the actual radius.
    p = 2**127 - 1
    n, k = p//4, p//512
    a = Fr(k,n)
    # 84 < log(p) < 89, by 2/3 < log(2) < 7/10 and p > 2^126.
    for repeats in (1, 2):
        # The same defining phase may be listed twice. Put the initial point
        # of its interval just before p, so its left slice may wrap at zero.
        # In interval coordinates A occupies the first k points in either case.
        lo, hi = a*a*n // (48*repeats*89), a*a*n // (48*repeats*84)
        assert 0 < lo <= hi and 24*hi < min(k,n-k)
        assert repeats * 24*hi <= a*a*n/84  # Cover sum counts repetitions.
        assert 12*lo > a**3*n/16  # Occupied boundary union counts them once.
        assert 12*lo >= a**3*n/(64*repeats)
        assert a < a*84/32 <= a*89/32 <= 1


def check_radial_obstruction():
    # Use arbitrary block signs (phases 0 or pi). All zero-sum triple
    # products must still be -1 before scaling by kappa cubed.
    p = 1_000_003
    for M in (2, 3, 5, 8):
        frequencies = [100*M**3 + (4*M**2+1)*j + j*j for j in range(1,M+1)]
        assert 12 * max(frequencies) < p
        coeff = {}
        for j, freq in enumerate(frequencies):
            for sign in (-1,1):
                coeff[sign*freq % p] = (-1)**j
                coeff[sign*2*freq % p] = -1
        assert len(coeff) == 4*M and sum(value*value for value in coeff.values()) == 4*M
        zero_step = triples = 0
        for x,y in product(coeff, repeat=2):
            z = (-x-y) % p
            if z not in coeff:
                continue
            assert coeff[x]*coeff[y]*coeff[z] == -1
            triples += 1
            zero_step += sum((i*x+j*y+k*z) % p == 0 for i,j,k in SLOTS)
        assert triples == 6*M and zero_step == 4*M

    # Bracket the enormous example using 1400 < log(2^2203-1) < 1600.
    # Use a nearby rational density and compare squared kappa bounds exactly.
    p = 2**2203 - 1
    a = Fr(1,64*1536)
    U = a*(1-a)
    M = (1-a) // (36*a**3)
    kappa2 = U/(4*M)
    assert (3*a*a)**2 <= kappa2 <= (Fr(301,100)*a*a)**2
    first = 100*M**3 + 4*M**2 + 2
    last = 100*M**3 + (4*M**2 + 1)*M + M*M
    assert 12*last < p and (4*M)**2 < p
    mu_lo = Fr(a*a*p // (48*1600) + 1, p)
    mu_hi = Fr(a*a*p // (48*1400) + 1, p)
    eta = 1/(4*(mu_lo*first)**2)
    assert eta < a**3 and (a**3*mu_hi/(24*U))**2 < kappa2
    # The total signed completion statistic, divided by a^3 mu, lies strictly
    # inside (0,2) even after permitting the absolute diagonal bound 32/p.
    cubic_hi = Fr(301,100)*a*a*U*(1+5*eta)
    cubic_lo = 3*a*a*U
    diagonal = 32/(p*mu_lo)
    assert 4*a**3 - cubic_hi - diagonal > 0
    assert 4*a**3 + 12*a*U*eta - cubic_lo + diagonal < 2*a**3
    assert 1/(8*U) > 1601  # ensures the pointwise union bound is < 1.


def check_line_restriction():
    # Verify the dissociated Riesz-product constant coefficient exactly.
    p = 257
    packet = (1, 3, 9, 27)
    sums = {0: Fr(1)}
    for index, value in enumerate(packet, start=1):
        new = dict(sums)
        for residue, weight in sums.items():
            for direction in (-1,1):
                z = (residue + direction*value) % p
                new[z] = new.get(z, 0) + weight / (4*index)
        sums = new
    assert sums[0] == 1 and len(sums) == 3**len(packet)
    host = set(range(180))
    A = {x for x in host if x % 13 in (0,1,2,4,5)}
    a = Fr(len(A),len(host))
    u = [int(x in A) - a * int(x in host) for x in range(p)]
    rho = float(sum(map(abs,u)) / p)
    roots = [exp(1j*tau*z/p) for z in range(p)]
    for c, shift, dilation in ((0,0,1),(7,12,3),(-3,20,-2)):
        restricted = 0
        for value in packet:
            freq = shift + dilation*value
            coeff = sum(float(v)*roots[(-c*x*x - freq*x) % p] for x,v in enumerate(u)) / p
            restricted += abs(coeff)**2
        assert restricted <= 64*rho*rho*(1-log(rho))

    # Directly cover the adverse collinear terms on the AP-free low-mean
    # sample. The finite inequality uses its actual cubic deficit D.
    p, A = 13, {0,1,2,4,5}
    a = len(A)/p
    roots = [exp(1j*tau*z/p) for z in range(p)]
    coeff = [0] + [sum(roots[-t*x % p] for x in A)/p for t in range(1,p)]
    lines = []
    Y = 0
    for i,j,k in SLOTS:
        line = []
        for t in range(p):
            values = [coeff[d*t % p] for d in (j-k,k-i,i-j)]
            term = prod(values).real
            Y += term
            line.append((t,term,min(map(abs,values))))
        lines.append(line)
    assert Y < 0
    cutoff = -Y/(24*a*(1-a))
    K = 0
    for line in lines:
        covers = []
        for t,term,size in line:
            if term >= 0 or size < cutoff:
                continue
            for packet in covers:
                trial = packet+[t]
                if all(sum(x*v for x,v in zip(signs,trial)) % p
                       for signs in product((-1,0,1), repeat=len(trial)) if any(signs)):
                    packet.append(t)
                    break
            else:
                assert t != 0
                covers.append([t])
        for packet in covers:
            assert sum(abs(coeff[t])**2 for t in packet) <= 4*a*a*log(1/a)
        K = max(K,len(covers))
    assert K > 0 and max(map(abs,coeff)) >= -Y/(32*K*a*a*log(1/a))


def main():
    p = 13
    low_mean_set = {0, 1, 2, 4, 5}
    occupancies = [sum((x+i*h) % p in low_mean_set for i in range(4))
                   for x in range(p) for h in range(1, p)]
    assert max(occupancies) == 3 and occupancies.count(3) == 18
    assert Fr(18, p*p) <= 2*Fr(5, p)**3
    configurations = [
        (13, 1, [], low_mean_set),
        (11, 1, [], {0, 1, 3, 5}),
        (13, 1, [], {0, 1, 3, 9}),
        (13, 1, [], {0, 1, 2, 3, 4}),
        (11, 2, [(0, 1, 8, 9)], {0, 1, 8, 9}),
        (11, 1, [(1, 0, 0, 9)], {0, 1, 2, 4}),
        (11, 1, [(0, 2, 0, 10), (1, 1, 7, 9)], {0, 1, 4, 7}),
    ]
    configurations.append((11, 1, [(1, 0, 0, 9)], set(range(11)) - {0, 1, 2, 4}))
    configurations.append((11, 1, [(0, 2, 0, 10), (1, 1, 7, 9)], set(range(11)) - {4}))
    signs = [check_case(*cfg) for cfg in configurations]
    assert signs[0] and signs[-1]
    signed = sum(signs)
    check_prescribed_radius_jump()
    check_radial_obstruction()
    check_line_restriction()
    print('Riesz constant term, restricted energies and a collinear packet cover passed.')
    print('Radial signed obstruction passed four exact frequency counts and a large-prime interval check.')
    print(f'{len(configurations)} exact boundary and numerical Fourier checks passed; {signed} negative cubic sums.')
    print('The prescribed-radius same-rank boundary density jump passed exact rational bounds.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    main()
