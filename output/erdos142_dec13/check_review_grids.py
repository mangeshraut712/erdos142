"""Exact finite checks of proof steps in the four upper-bound papers.

These include negative controls for three tempting changes to the argument.
They do not certify any uniform asymptotic estimate.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd


def centered(x, order):
    return (x + order // 2) % order - order // 2


def width_endpoints():
    """CB §2. The lower endpoint of the averaging window can cross a jump."""
    tests = missed = 0
    for order in range(17, 84, 2):
        for freqs in ((1,), (1, 2), (3, 5), (1, 1, 0)):
            lam = Q(1, 10**11 * len(freqs))
            for r in range(2, order // 8 + 1):
                # Widths are measured in multiples of 1/order.
                def bohr(radius):
                    return {x for x in range(order)
                            if all(abs(centered(x * f, order)) <= radius for f in freqs)}

                lo, hi = r * (1 - lam) / 2, r * (1 + lam)
                small, large = bohr(lo), bohr(hi)
                if len(large) * len(bohr(Q(r, 2))) > len(bohr(2*r)) * len(small):
                    missed += 1
                cells = defaultdict(list)
                for x in large:
                    cell = tuple(min(4, (centered(x*f, order) + hi) * 5 // (2*hi))
                                 for f in freqs)
                    cells[cell].append(x)
                assert all((x-y) % order in small
                           for cell in cells.values() for x, y in product(cell, repeat=2))
                assert len(large) <= 5**len(freqs) * len(small)
                tests += 1
    assert missed > 0
    return tests, missed


def fixed_triple():
    """Two triples share sites. A law for the other one can reveal the step."""
    tests = failures = 0
    for order in (7, 9, 11):
        shifts = (-2, -1, 0, 1, 2)
        triples = ((0, 1, 2), (1, 3, 5))
        for i, (a, b, c) in enumerate(triples):
            for other in shifts:
                steps, conditioned, revealed = Counter(), Counter(), defaultdict(set)
                bases = set()
                for hidden in shifts:
                    t = (hidden, other) if i == 0 else (other, hidden)
                    # Law i is a point mass at the other variable.
                    centers = (t[1], t[0])
                    assert centers[i] == other
                    sites = [sum((j-pi[0])*v for pi, v in zip(triples, t)) % order
                             for j in range(6)]
                    h = (sites[b] - sites[a]) % order
                    bases.add(sites[a])
                    assert (sites[c] - sites[a]) % order == 2*h % order
                    steps[h] += 1
                    revealed[centers[1-i]].add(h)
                    if sites[b] % 2 == 0:
                        conditioned[h] += 1
                assert len(bases) == 1
                assert steps == Counter((b-a)*(other+v) % order for v in shifts)
                assert len(steps) == len(shifts) and all(len(x) == 1 for x in revealed.values())
                failures += int(0 < len(conditioned) < len(steps))
                tests += 1
    assert failures > 0
    return tests, failures


def transfer():
    """Translate the restricted moment inequality for both V_i and U."""
    tests = 0
    order = 59
    points = range(order)
    for i, shifts in ((1, (-1, 0, 1)), (2, (-1, 0, 1)), (1, (0,))):
        # The sets are small models of the containment and summation step.
        host = {i*x % order for x in range(-4, 5)}
        interior = {i*x % order for x in range(-3, 4)}
        weights = list(enumerate(shifts, 1))
        assert all((x+i*y) % order in host for x in interior for y in shifts)
        for mask in ((0,), (1, 2, 6, 11), range(0, order, 4)):
            phi = [17 * int(x in mask) for x in points]
            # Clear the common denominator in the shift probabilities.
            F = [sum(w*phi[(x+i*y) % order] for w, y in weights) for x in points]
            local = []
            for a in points:
                # The inner sum is b(a) times the convolution of the normalized
                # local function, with the same cleared denominator.
                local.append(sum(sum(w*(1 + phi[(a+x+i*y) % order])
                                     for w, y in weights if (x+i*y) % order in host)**8
                                 for x in points))
            for t in points:
                region = {(t+x) % order for x in range(-10, 11)}
                centers = {(x-y) % order for x in region for y in interior}
                counts = Counter((a+y) % order for a in centers for y in interior)
                assert all(counts[x] == len(interior) for x in region)
                assert len(interior)*sum(F[x]**8 for x in region) <= sum(local[a] for a in centers)
                tests += 1
    return tests


def integral_division():
    """SG §11. Division takes place on integral lifts, even if p divides M."""
    tests = failures = 0
    for p, k in product((3, 5, 7, 11), (3, 5, 7)):
        d = 2*p+1
        order = d*k*p*1000001
        # k*xi = eta + gamma, with eta distinguished and gamma small.
        eta, gamma = order // d, k
        xi = (eta + gamma) // k
        assert k*xi == eta + gamma and order % p == order % k == 0
        for a in range(-30, 31):
            z = p*d*a
            marked, lifted = Q(eta*z, order), Q(xi*z, order)
            assert marked.denominator == 1 and marked % p == 0
            if abs(lifted - round(lifted)) > Q(1, 1000):
                continue
            n = round(lifted)
            assert Q(xi*(z//p), order) == lifted/p
            assert abs(Q(gamma*z, order)) < Q(1, 10)
            assert k*n % p == 0
            if gcd(k, p) == 1:
                assert n % p == 0
                tests += 1
            else:
                failures += int(n % p != 0)
    assert tests and failures
    return tests, failures


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    print("Width tests and underestimates using the old endpoints", width_endpoints())
    print("Fixed triples and changes after conditioning on success", fixed_triple())
    print("Restricted moments transferred to translates", transfer())
    print("Integral divisions and failures with p dividing k", integral_division())
