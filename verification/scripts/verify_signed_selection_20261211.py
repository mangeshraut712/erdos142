#!/usr/bin/env python3
"""Check signed harmonic selection on actual AP27 lifts and a digit witness."""
from __future__ import annotations

import cmath
from fractions import Fraction as F
from itertools import combinations
import math


def centered(x, p):
    return (x + p // 2) % p - p // 2


def ap27(p, host, occupied, weight):
    a = F(len(occupied), len(host))
    u = {x: int(x in occupied) - a for x in host}
    lift = {x: F(0) for x in host}
    cubic = F(0)
    for x in host:
        for h in range(1, p):
            sites = [(x + i*h) % p for i in range(4)]
            if not all(y in host for y in sites):
                continue
            f = weight(x, h)
            for j, v in enumerate(sites):
                rest = sites[:j] + sites[j+1:]
                lift[v] += f * sum(u[y]*u[z] for y, z in combinations(rest, 2)) / p
                cubic += a * f * math.prod(u[y] for y in rest) / p**2
    n = len(host)
    pairing = abs(sum(u[x]*lift[x] for x in host)) / n
    assert pairing == 3*abs(cubic) / (a*F(n, p))
    return u, lift, pairing


def check_profile(p, host, u, lift, pairing, c, t):
    n = len(host)
    a = -min(u.values())
    levels = {x: (c*x*x + t*x) % p for x in host}
    fibers = {y: [x for x in host if levels[x] == y] for y in set(levels.values())}
    means = {y: sum(lift[x] for x in fiber) / len(fiber) for y, fiber in fibers.items()}
    error = sum(abs(u[x]) * abs(lift[x] - means[levels[x]]) for x in host) / n
    knots = sorted(means)
    profile = [F(0)] * p
    energy = F(0)
    for i, y in enumerate(knots):
        z = knots[(i+1) % len(knots)]
        gap = (z-y) % p or p
        jump = means[z] - means[y]
        energy += p * jump*jump / gap
        for d in range(gap):
            profile[(y+d) % p] = means[y] + jump*d/gap
    assert energy == p * sum((profile[(j+1) % p] - profile[j])**2 for j in range(p))
    assert abs(sum(u[x]*(lift[x]-profile[levels[x]]) for x in host)) / n <= error
    if energy == 0:
        assert pairing <= error
        return False

    # The exact assertions above use rational inputs. Independently evaluate
    # the signed harmonics numerically for every truncation in this field.
    kernel = [cmath.exp(-2j*math.pi*j/p) for j in range(p)]
    norm = math.sqrt(float(energy))
    coeff = [abs(sum(float(profile[y])*kernel[j*y % p] for y in range(p)))/p for j in range(p)]
    assert sum(coeff[1:]) <= norm/2 + 1e-10
    best = 0.0
    for j in range(1, p//2 + 1):
        best = max(best, abs(sum(float(u[x])*kernel[j*levels[x] % p] for x in host))/n)
        tail = sum(coeff[k] for k in range(p) if abs(centered(k, p)) > j)
        assert tail <= norm/math.sqrt(8*j) + 1e-10
        loss = 0 if j == p//2 else math.sqrt(2)*float(a*(1-a))/math.sqrt(j)
        assert best + 1e-10 >= float(2*(pairing-error))/norm - loss
    return pairing > error


def small_fields():
    certified = checks = 0
    for p in (11, 17, 23):
        linear = {x for x in range(p) if abs(centered(x, p)) <= p//3}
        quadratic = {x for x in range(p) if abs(centered(x*x, p)) <= p//3}
        # These small instances test the kernel at a chosen radius. The large
        # AP-free instance below separately checks the exact prescribed one.
        tent = lambda z: F(max(0, 4-abs(centered(z, p))), 4)
        geometries = ((linear, lambda x, h: tent(h)),
                      (quadratic, lambda x, h: tent(2*x*h)*tent(h*h)),
                      (linear & quadratic, lambda x, h: tent(h)*tent(2*x*h)*tent(h*h)))
        for host, weight in geometries:
            for occupied in ({0, 1, p-1}, {x for x in host if centered(x,p) % 3 == 1}):
                u, lift, pairing = ap27(p, host, occupied, weight)
                for c, t in ((1, 0), (1, 1), (2, 1)):
                    certified += check_profile(p, host, u, lift, pairing, c, t)
                    checks += 1
    assert certified > 0
    return checks, certified


def digit_window_counts():
    for m in range(2, 6):
        n = 5**m
        chosen = {-1, 1}
        for j in range(1, m):
            chosen = {x+d*5**j for x in chosen for d in (-1, 0, 1)}
        k = len(chosen)
        assert k == 2*3**(m-1)
        occupancies = [sum(x+i in chosen for i in range(4))
                       for x in range(-(n//2), n//2-2)]
        assert len(occupancies) == n - 3 and max(occupancies) <= 2
        assert sum(occupancies) == 4*k
        assert 3*sum(math.comb(z, 2) for z in occupancies) == 4*k
        assert all(2*y-x not in chosen or 3*y-2*x not in chosen
                   for x in chosen for y in chosen if x < y)


def large_witness():
    exponent = 89
    assert all(exponent % d for d in range(2, math.isqrt(exponent)+1))
    p = 2**exponent - 1
    residue = 4
    for _ in range(exponent-2):
        residue = (residue*residue-2) % p
    assert residue == 0
    n, k = 5**15, 2*3**14
    a = F(k, n)
    # (exponent-1)*2/3 < log(p) < exponent*7/10.
    assert F(k*k, 48*n) >= exponent*F(7, 10)
    assert F(k*k, 48*n) < 2*(exponent-1)*F(2, 3)
    assert 2*n < p and p % 5 == 1
    tent_mass = F(2*n-3, p*p)
    cubic = a/(p*p) * (-F(8,3)*a*k + 8*a*a*k + 12*a**3)
    assert -cubic > a**4*tent_mass
    # The complete mod-five Gauss sum squared is 5 by counting differences.
    diffs = [0]*5
    for x in range(5):
        for y in range(5):
            diffs[(x*x-y*y) % 5] += 1
    assert diffs == [9,4,4,4,4]
    # 1/sqrt(5) < 9/20 and pi < 4 bound the named phase rigorously.
    assert 5*9**2 > 20**2
    assert 1 - F(9,20) - F(4*n*n, 5*p) > F(1,2)
    # T5's log(1/w) term alone exceeds log(p)/100.
    assert p**99 > n**100


if __name__ == '__main__':
    total, positive = small_fields()
    print(f'{total} physical profiles verified; {positive} give a positive full-harmonic certificate')
    digit_window_counts()
    large_witness()
    print('Exact digit/AP/moment counts at four small sizes and the prescribed-radius M_89 witness passed')
