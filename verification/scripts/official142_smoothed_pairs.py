"""Independent finite checks for the sampling and transfer in U33--U41."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json
from math import ceil, log, prod, sqrt
from random import Random

import numpy as np


def entropy(probabilities):
    return -sum(float(p)*log(float(p)) for p in probabilities if p)


def average(f, offsets):
    n = len(f)
    return [sum(f[(x-y) % n] for y in offsets)/Q(len(offsets)) for x in range(n)]


def slice_checks():
    """Compute both sides of U35 in physical space, including the boundary."""
    rng = Random(33641)
    groups = slices = sites = 0
    for n in [9, 15, 17, 21, 25, 31]:
        for _ in range(12):
            v = set(rng.sample(range(n), n//2))
            y = set(rng.sample(sorted(v), n//3))
            w = [0, 1, n-1]
            vp = {(x+u) % n for x in v for u in w}
            phi = [int(x in y) for x in range(n)]
            f = average(average(phi, w), w)
            q = average(f, y)
            g = [Q(0)]*n
            total = 0
            bad = Q(0)
            delta = Q(len(y), len(v))
            for h in range(n):
                z = {x for x in vp if (x-h) % n in vp}
                total += len(z)
                t = {x for x in y if (x-h) % n in y}
                if not t:
                    continue
                p = Q(len(t), len(y)**2)
                assert {(a+b) % n for a in t for b in w} <= z
                if Q(len(t), len(z)) < delta**2/4:
                    bad += p
                xh = [x*f[(i+h) % n] for i, x in enumerate(f)]
                rh = average(xh, t)
                assert sum(rh) == sum(xh)
                for i in range(n):
                    g[i] += p*rh[i]
                slices += 1
            assert bad <= Q(len(vp)**2, 4*len(v)**2)
            assert total == len(vp)**2 and g == [x*x for x in q]
            sites += n
            groups += 1
    return {"sliced_groups": groups, "nonempty_slices": slices, "square_identity_sites": sites}


def posterior_law(n, t, w, ell):
    fibers = defaultdict(list)
    for v in w:
        for ys in product(t, repeat=ell):
            b = tuple((y+v) % n for y in ys)
            fibers[b].append(v)
    size = len(w)*len(t)**ell
    kernel = [Q(0)]*n
    coupled = defaultdict(Q)
    hist = defaultdict(Q)
    cost = 0.0
    spectrum = np.zeros(n)
    for b, u in fibers.items():
        cost += len(u)/size*log(len(w)/len(u))
        mass = Q(1, size*len(u))
        vec = np.array([int(x in u) for x in range(n)])/len(u)
        spectrum += len(u)/size * abs(np.fft.fft(vec))**2
        for v, vp in product(u, repeat=2):
            h = (vp-v) % n
            yp = tuple((x-vp) % n for x in b)
            assert all((x-v) % n == (y+h) % n for x, y in zip(b, yp))
            hist[yp] += mass
            kernel[h] += mass
            coupled[h, yp] += mass
    assert len(hist) == len(t)**ell and set(hist.values()) == {Q(1, len(t)**ell)}
    assert cost <= ell*log(len({(x+v) % n for x in t for v in w})/len(t)) + 1e-12
    assert sum(kernel) == 1 and all(k == kernel[-i] for i, k in enumerate(kernel))
    assert max(abs(spectrum-np.fft.fft(np.array(kernel, dtype=float)))) < 1e-12
    return kernel, coupled, len(fibers)


def walk_checks():
    """Enumerate the joint law without assuming independence after the shift."""
    steps = nonzero = kernels = buckets = 0
    for n, t, w in [(9, [0, 1, 3, 4], [0, 1, 8]),
                    (11, [1, 2, 4, 6], [0, 2, 9]),
                    (15, [0, 3, 6, 7, 10], [0, 3, 12]),
                    (13, [0, 1, 2, 5], [0, 1, 12, 2, 11])]:
        e = [int(i % 3 == 0 or i in (1, 4)) for i in range(n)]
        g = average(e, [-y for y in t])
        for ell in (1, 2, 3):
            kernel, law, count = posterior_law(n, t, w, ell)
            buckets += count
            kernels += 1
            start = [Q(3, 4), Q(1, 4)]+[Q(0)]*(n-2)
            current = start
            variation = 0.0
            for i in range(5):
                joint = defaultdict(Q)
                for (h, ys), mass in law.items():
                    for x, p in enumerate(current):
                        if p:
                            joint[(x+h) % n, ys] += p*mass
                new = [sum(p*kernel[(x-y) % n] for y, p in enumerate(current))
                       for x in range(n)]
                marginal = [Q(0)]*n
                empirical = Q(0)
                for (x, ys), p in joint.items():
                    marginal[x] += p
                    empirical += p*sum(e[(x+y) % n] for y in ys)/ell
                assert new == marginal
                assert empirical == sum(x*p for x, p in zip(g, current))
                error = abs(empirical-sum(x*p for x, p in zip(g, new)))
                information = sum(float(p)*log(float(p*len(t)**ell/new[x]))
                                  for (x, _), p in joint.items() if p)
                assert float(2*ell*error**2) <= information+1e-12
                assert information <= entropy(new)-entropy(current)+1e-12
                variation += float(error)
                assert 2*ell*variation**2 <= (i+1)*(entropy(new)-entropy(start))+1e-11
                steps += 1
                nonzero += int(error > 0)
                current = new
    assert nonzero > 20
    return {"posterior_kernels": kernels, "observed_tuples": buckets,
            "entropy_steps": steps, "nonzero_empirical_biases": nonzero}

def interpolation_checks():
    identities = margins = 0
    for m in range(1, 27):
        nodes = [j**4 for j in range(1, m+1)]
        weights = [prod((Q(i, i-j) for i in nodes if i != j), start=Q(1))
                   for j in nodes]
        assert sum(map(abs, weights)) <= 4
        assert all(abs(b) <= Q(2, 2**i) for i, b in enumerate(weights))
        for r in range(m):
            assert sum(b*n**r for b, n in zip(weights, nodes)) == int(r == 0)
            identities += 1
        if m <= 6:
            for d in (100, 250, 1000):
                z = 1-Q(1, d*m**3)
                err = 1-sum(b*z**n for b, n in zip(weights, nodes))
                assert abs(err) <= Q(1, 40**m)
                margins += 1
    return {"exact_interpolation_identities": identities, "rational_remainders": margins}


def mixed_checks():
    """Compare signed Fourier and physical sums, with negative real summands."""
    rng = np.random.default_rng(142040)
    trials = negatives = 0
    for n in (11, 15, 17, 25):
        for m in (2, 3, 4):
            nodes = [j**4 for j in range(1, m+1)]
            coeff = [prod(i/(i-j) for i in nodes if i != j) for j in nodes]
            for _ in range(3):
                phi = 1.0*(rng.random(n) < .48)
                y = rng.choice(n, 4, replace=False)
                q = np.mean([np.roll(phi, i) for i in y], axis=0)
                r = rng.random(n)**3
                u = rng.choice(n, 3, replace=False)
                h = np.bincount([(i-j) % n for i, j in product(u, repeat=2)],
                                minlength=n)/len(u)**2
                jlaw = np.zeros(n)
                jlaw[[0, 1, -1]] = 1/3
                z = abs(np.fft.fft(jlaw))**2
                poly = sum(b*z**i for b, i in zip(coeff, nodes))
                terms = np.conj(np.fft.fft(r))*np.fft.fft(q)*np.fft.fft(h)**m/n**2
                negatives += int(min(terms.real) < -1e-14)
                mixed = sum(terms*poly)
                conv = lambda v: (np.roll(v, 1)+v+np.roll(v, -1))/3
                v = q
                for _ in range(m):
                    v = np.mean([np.roll(v, i-j) for i, j in product(u, repeat=2)], axis=0)
                value = 0.0
                for k in range(1, 2*nodes[-1]+1):
                    v = conv(v)
                    if k//2 in nodes and k % 2 == 0:
                        value += coeff[nodes.index(k//2)]*np.mean(v*r)
                assert abs(mixed-value) < 1e-12
                assert value <= 4*np.mean(r)*max(conv(phi))+1e-12
                trials += 1
    assert negatives > 20
    return {"physical_transfer_tests": trials, "signed_cases": negatives}


def constants():
    rho = Q(1, 10**5)
    eta = rho/10
    assert (Q(1, 1000)-72*eta)/4 > 20*rho
    assert 2*eta + rho*(2+12*eta) < 20*rho
    assert (.99999-.00425)**2*1.06*.999 > 1.04
    assert 32/16 > log(2)
    # Both coordinates represent exponents, first of L and then of log L.
    u = (Q(2, 3), Q(1, 3))
    ratio1 = (4-u[0], -u[1])
    ratio2 = (2+2*u[0], 2*u[1]-1)
    assert ratio1 == ratio2 and ratio1[0] > Q(13, 4)
    volume = (ratio1[0]+2, ratio1[1]+1)
    assert (1/volume[0], volume[1]/volume[0]) == (Q(3, 16), Q(1, 8))
    for uval in (15, 21, 100, 1000, 10**5):
        m = ceil(40*(log(2)+uval))
        ell = ceil(10**12*m*(log(2)+uval))
        assert sqrt(m*(log(2/rho)+2*uval)/(2*ell)) < rho/2
        assert log(6)+2*uval-m*log(2) < log(rho**2/8)
    return {"rank_and_volume_balance": True, "entropy_and_tail_scales": 5}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization.")
    print(json.dumps({**slice_checks(), **walk_checks(), **interpolation_checks(),
                      **mixed_checks(), **constants()}, sort_keys=True))
