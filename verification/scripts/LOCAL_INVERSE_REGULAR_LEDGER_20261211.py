#!/usr/bin/env python3
"""Finite arithmetic checks for the regular-parent recurrence and mass argument."""
from cmath import exp
from fractions import Fraction
from itertools import product
from math import pi, prod
from random import Random


def norm(x, p):
    residue = x % p
    return min(residue, p - residue)


def digit_boxes():
    rng = Random(142)
    cases = 0
    for p, k, rank in [(101, 10, 2), (257, 6, 3), (1009, 31, 2), (1009, 10, 3),
                       (65537, 256, 2), (65537, 40, 3)]:
        intervals = [(0, 3), (1, 5), (5, 3), (13, 9), (7, 12)]
        den = 16
        for trial in range(16):
            coords = [rng.choice(intervals) for _ in range(rank)]
            freq = [k**j for j in range(rank)]
            def in_interval(residue, start, units):
                return (residue*den-start*p) % (den*p) < units*p

            count = sum(all(in_interval(f*x % p, start, units)
                            for f, (start, units) in zip(freq, coords)) for x in range(p))
            target = prod(Fraction(units, den) for _, units in coords)
            # At most 2 endpoints per cycle from each real interval condition.
            discrepancy_bound = Fraction(4*rank,k) + Fraction(2*sum(freq)+2,p)
            assert abs(Fraction(count, p)-target) <= discrepancy_bound

            # Independently count the inner digit filters on the entire k-adic grid.
            # Uniform words are enumerated for the small cases, including wrapped arcs.
            if k**rank <= 1100:
                valid_digits = []
                for start, units in coords:
                    valid_digits.append({d for d in range(k)
                                         if (d*den-start*k) % (den*k) + den <= units*k})
                passed = sum(all(d in allowed for d, allowed in zip(word, valid_digits))
                             for word in product(range(k), repeat=rank))
                assert passed == prod(map(len, valid_digits))
                for allowed, (_, units) in zip(valid_digits, coords):
                    assert 0 <= Fraction(units,den)-Fraction(len(allowed),k) <= Fraction(2,k)
            cases += 1
    return cases


def host_geometry():
    cases = 0
    for p, frequencies in [(101, (1, 3)), (193, (5, 9)), (257, (1, 16)),
                           (383, (1, 7, 49)), (809, (1, 9, 81))]:
        for radius in (17, 29, 43):
            box = {x for x in range(p) if all(norm(f*x, p) <= radius for f in frequencies)}
            for cutoff in (3, 5, 8):
                cells = {}
                for x in box:
                    residues = [(f*x+p//2) % p - p//2 for f in frequencies]
                    key = tuple((z+radius) // (cutoff+1) for z in residues)
                    cells.setdefault(key, []).append(x)
                largest = max(cells.values(), key=len)
                small_box = {x for x in range(p) if all(norm(f*x,p) <= cutoff for f in frequencies)}
                assert {(x-largest[0]) % p for x in largest} <= small_box
                assert len(small_box)*len(cells) >= len(box)
                length = 2*cutoff+1
                tent_sum = sum(prod(max(length-norm(f*x,p),0) for f in frequencies)
                               for x in range(p))
                assert tent_sum * 2**len(frequencies) >= len(small_box)*length**len(frequencies)
                inner = {x for x in range(p)
                         if all(norm(f*x,p) <= radius-3*cutoff for f in frequencies)}
                for x, h in product(inner, small_box):
                    assert all((x+j*h) % p in box for j in range(4))
                cases += 1
    return cases


def original_ledger():
    count = 0
    for d, k, q, s in product((2, 4, 9), (2, 3), (1, 4, 15), (0, 5, 12)):
        current = s
        for i in range(13):
            assert current <= (k*d)**i * (s+q)
            current = k*d*current+q
            count += 1
    return count


def marked_triple_constants():
    cases = 0
    # Unknown gains from the inverse theorem only enter the choice of theta.
    for delta, gain in product(
        (Fraction(1, 10**8), Fraction(1, 32), Fraction(2, 7), Fraction(999, 1000)),
        (Fraction(1, 10**10), Fraction(1, 100), Fraction(1, 2)),
    ):
        theta = min(delta / 32, gain / (2 * (1 + gain)))
        cap_gain = delta * theta / 192
        shell_shortfall = delta * theta / 192  # units of aw
        discarded = delta / 32 + 3 * (cap_gain + shell_shortfall) / theta
        assert discarded <= delta / 16
        denominator = (1 - discarded) * (1 - theta)**3
        assert denominator >= 1 - 5 * delta / 32
        paired = (1 - delta + delta / 16) / denominator
        assert paired <= 1 - delta / 2
        centered = 1 - paired - 3 * delta / 24
        assert centered >= delta / 4
        # e < 3 and 2^(1/k) <= 2.
        assert centered / (3 * 2) >= delta / 24
        assert (delta / 24) / 4 == delta / 96
        assert (1 + gain) * (1 - theta) >= 1 + gain / 2
        assert cap_gain > 0
        cases += 1
    return cases


def marked_diagonals():
    p, radius = 17, 3
    host = {x for x in range(p) if norm(x - 3, p) <= 5}
    occupied = {0, 2, 3, 6}
    assert occupied <= host
    density = Fraction(len(occupied), len(host))
    mass = Fraction(len(host), p)
    for marked in range(4):
        restored = off_diagonal = 0
        for x, h in product(range(p), repeat=2):
            points = [(x+i*h) % p for i in range(4)]
            if points[marked] in host and all(points[i] in occupied for i in range(4) if i != marked):
                weight = max(0, radius+1-norm(h, p))
                restored += weight
                if h:
                    off_diagonal += weight
        assert Fraction(restored-off_diagonal, p*p*(radius+1)) == density*mass/p
    return 4


def pair_perturbations():
    shifts = caps = 0
    for p, frequencies, radius, cutoff in [(61, (1,), 4, 1), (101, (1, 2), 6, 2)]:
        outer_radius = p // 3
        def box(x, width):
            return all(norm(f*x, p) <= width for f in frequencies)

        host = {x for x in range(p) if box(x-3, outer_radius)}
        occupied = {x for x in host if (x*x+3*x+1) % 7 in (0, 1, 3)}
        bohr = [x for x in range(p) if box(x, cutoff)]
        weight = [prod(max(0, radius+1-norm(f*h, p)) for f in frequencies) for h in range(p)]
        directions = [h for h, value in enumerate(weight) if value]
        for i in range(4):
            for j in range(i+1, 4):
                d = j-i
                overlap = [sum((x+d*h) % p in occupied for x in occupied) for h in range(p)]
                original = sum(weight[h]*overlap[h] for h in directions)
                local = [sum((x+d*s) % p in occupied for s in bohr) for x in range(p)]
                perturbed = sum(weight[h]*local[x]*local[(x+d*h) % p]
                                for x in range(p) for h in directions)
                total = 0
                for s, t in product(bohr, repeat=2):
                    shifted = sum(weight[h]*overlap[(h+t-s) % p] for h in directions)
                    translated = [weight[(h-t+s) % p] for h in range(p)]
                    assert shifted == sum(w*n for w, n in zip(translated, overlap))
                    assert abs(shifted-original) <= len(occupied) * sum(
                        abs(old-new) for old, new in zip(weight, translated)
                    )
                    total += shifted
                    shifts += 1
                assert total == perturbed

                # The additive-coordinate inner box keeps both whole translates
                # inside; an occupied first translate puts the center in the outer box.
                inner = {x for x in range(p) if box(x-3, outer_radius-d*(radius+cutoff))}
                outer = {x for x in range(p) if box(x-3, outer_radius+d*cutoff)}
                assert inner and all(not local[x] or x in outer for x in range(p))
                centers = inner | {(x+d*h) % p for x in inner for h in directions}
                assert all((x+d*s) % p in host for x in centers for s in bohr)
                cap = max(local[x] for x in centers)
                assert perturbed <= sum(weight) * (len(inner)*cap**2 + len(outer-inner)*len(bohr)**2)
                caps += 1
    return shifts, caps


def centered_quartic():
    p, radius = 31, 3
    host = {x for x in range(p) if norm(x-5, p) <= 10}
    masks = list(product((False, True), repeat=4))
    cases = 0
    for occupied in ({0, 1, 2}, {0, 2, 3, 6}, {1, 2, 5, 8}, {0, 1, 2, 6, 7, 8}):
        assert occupied <= host
        a, w = Fraction(len(occupied), len(host)), Fraction(len(host), p)
        raw = dict.fromkeys(masks, 0)
        signed = Fraction()
        for x, h in product(range(p), repeat=2):
            points = [(x+i*h) % p for i in range(4)]
            assert h == 0 or not all(y in occupied for y in points)
            weight = max(0, radius+1-norm(h, p))
            signed += weight * prod((y in occupied) - a*(y in host) for y in points)
            for bits in masks:
                if all(y in (occupied if bit else host) for y, bit in zip(points, bits)):
                    raw[bits] += weight
        den = p*p*(radius+1)
        grouped = [Fraction(sum(total for bits, total in raw.items() if sum(bits) == n), den)
                   for n in range(5)]
        assert grouped[4] == a*w/p
        assert signed/den == a*w/p-a*grouped[3]+a**2*grouped[2]-a**3*grouped[1]+a**4*grouped[0]
        mu = Fraction(radius+1, p)
        assert grouped[0] <= w*mu
        safe = {x for x in host if norm(x-5, p) <= 10-3*radius}
        for bits, count in raw.items():
            if sum(bits) == 1:
                assert Fraction(count, den) >= Fraction(len(occupied & safe), p)*mu
        cases += 1
    for delta in (Fraction(1, 10**6), Fraction(1, 33), Fraction(1, 2), Fraction(99, 100)):
        assert (1+delta/8)**2 + delta/2 <= 1+delta
        for loss in (0, Fraction(1, 1000), Fraction(1, 20)):
            assert -4*(1-delta)+6*(1+delta)-4*(1-loss)+1 == -1+10*delta+4*loss
    return cases


def integer_block_transfer():
    # On a rank-one interval, all displacements of length at most M-1
    # keep the eroded host inside the parent, even for holes at either end.
    comparisons = 0
    p = 127
    host = set(range(13, 105))
    for length in (3, 6, 11):
        erosion = set(range(13+length-1, 105-length+1))
        loss = len(host-erosion)
        for step in (-1, 1):
            for occupied in ({13, 15, 18, 20, 45, 76, 104}, {18, 32, 41, 44, 97, 98, 99}):
                assert not any(all((x+j*h) % p in occupied for j in range(4))
                               for x in occupied for h in range(1, p))
                scores = [sum((x+i*step) % p in occupied for i in range(length)) for x in host]
                for index in range(length):
                    assert all((x-index*step) % p in host for x in erosion)
                    assert sum((x+index*step) % p in occupied for x in host) >= len(occupied)-loss
                assert max(scores)*len(host) >= sum(scores) >= length*(len(occupied)-loss)
                comparisons += 1
    return comparisons


def derivative_energy():
    cases = 0
    for p, frequencies, radius in [(17, (1,), 3), (23, (1, 3), 5), (31, (2,), 4)]:
        residues = range(p)
        weights = [prod(max(0, radius+1-norm(f*h, p)) for f in frequencies)
                   for h in residues]
        host = {x for x in residues if all(norm(f*(x-2), p) <= p//3 for f in frequencies)}
        inner = {x for x in host if all(norm(f*(x-2), p) <= p//3-1 for f in frequencies)}
        shell = host-inner
        assert inner and shell
        root = [exp(-2j*pi*t/p) for t in residues]
        first = [x for x in residues if all(norm(f*x, p) <= radius for f in frequencies)]
        second = [x for x in residues if all(norm(f*x, p) <= max(2, radius-1) for f in frequencies)]
        kernel = [0]*p
        for s, t, v, z in product(first, first, second, second):
            kernel[(s-t+v-z) % p] += 1
        mass = sum(kernel)
        assert mass == (len(first)*len(second))**2 and all(kernel[h] == kernel[-h] for h in residues)

        def correlate(left, right):
            return [sum(left[x]*right[(x+h) % p] for x in residues) for h in residues]

        def convolve_kernel(values):
            return [sum(kernel[v]*values[(h-v) % p] for v in residues) for h in residues]

        indicator = [int(x in host) for x in residues]
        host_pairs = correlate(indicator, indicator)
        size = len(host)
        for occupied in (shell, inner, {min(shell), max(inner)}, host-{min(inner)}):
            trimmed = occupied & inner
            count = len(occupied)
            # u and its trimmed version are scaled by |host| throughout.
            u = [size*(x in occupied)-count*indicator[x] for x in residues]
            new_u = [size*(x in trimmed)-len(trimmed)*indicator[x] for x in residues]
            difference = sum(abs(old-new) for old, new in zip(u, new_u))
            pairs = correlate(u, u)
            new_pairs = correlate(new_u, new_u)
            assert max(abs(old-new) for old, new in zip(pairs, new_pairs)) <= 2*size*difference

            square = [q*q for q in new_pairs]
            smoothed = convolve_kernel(square)
            smoothed_tent = convolve_kernel(weights)
            assert max(smoothed) == smoothed[0]
            pairing = sum(weight*q for weight, q in zip(weights, smoothed))
            assert pairing == sum(weight*q for weight, q in zip(smoothed_tent, square))
            assert pairing <= sum(weights)*sum(k*q for k, q in zip(kernel, square))
            variation = sum(abs(wt*mass-sw) for wt, sw in zip(weights, smoothed_tent))
            assert abs(pairing-mass*sum(wt*q for wt, q in zip(weights, square))) <= variation*max(square)

            left, right = correlate(u, indicator), correlate(indicator, u)
            absolute = list(map(abs, u))
            envelope = correlate(absolute, absolute)
            alpha = size-2*count
            beta = 2*count*(size-count)
            assert all(size*z == alpha*v + beta*flag
                       for z, v, flag in zip(absolute, u, indicator))
            horizontal = [0.0]*p
            adaptive = [0.0]*3
            bound = sum(wt*q*q for wt, q in zip(weights, envelope))
            for h in residues:
                assert size**2*envelope[h] == alpha**2*pairs[h] + (
                    alpha*beta*(left[h]+right[h]) + beta**2*host_pairs[h])
                spectrum = [abs(sum(u[x]*u[(x+h) % p]*root[t*x % p] for x in residues))**2
                            for t in residues]
                assert max(spectrum) <= envelope[h]**2 + 1e-7
                for t, value in enumerate(spectrum):
                    horizontal[t] += weights[h]*value
                ranked = sorted(spectrum, reverse=True)
                for i in range(len(adaptive)):
                    adaptive[i] += weights[h]*sum(ranked[:i+1])
            assert abs(horizontal[0]-sum(w*q*q for w, q in zip(weights, pairs))) < 1e-6
            assert max(horizontal) <= horizontal[0]+1e-6
            assert all(total <= (i+1)*bound+1e-6 for i, total in enumerate(adaptive))
            cases += 1
    return cases


def trimmed_moments():
    p = 101
    host = {x for x in range(p) if norm(x, p) <= 28}
    inner = {x for x in host if norm(x, p) <= 22}
    first, second = range(-2, 3), range(-1, 2)
    kernel = [0]*p
    for s, t, v, z in product(first, first, second, second):
        kernel[(s-t+v-z) % p] += 1
    cases = 0
    for occupied in ({0}, set(range(-7, 8, 2)), {x for x in inner if x % 3}, inner):
        occupied = {x % p for x in occupied}
        assert occupied <= inner
        mean = square = 0
        uncentered = baseline = 0
        for h, weight in enumerate(kernel):
            if not weight:
                continue
            assert all((x+h) % p in host and (x-h) % p in host for x in inner)
            occupation_pairs = sum((x+h) % p in occupied for x in occupied)
            parent_pairs = sum((x+h) % p in host for x in host)
            parent = Fraction(parent_pairs, len(host))
            assert Fraction(len(inner), len(host)) <= parent <= 1
            y = Fraction(len(host)*occupation_pairs, len(occupied)**2)
            z = Fraction(sum((len(host)*(x in occupied)-len(occupied))
                             * (len(host)*((x+h) % p in occupied)-len(occupied)*((x+h) % p in host))
                             for x in host), len(host)*len(occupied)**2)
            assert y-(1+z) == 1-parent
            mean += weight*z
            square += weight*z*z
            uncentered += weight*y*y
            baseline += weight*(1+z)**2
        assert mean >= 0 and baseline == sum(kernel)+2*mean+square
        # Squared form of ||1+Z||_2 <= ||Y||_2 + shell/host.
        error_square = sum(kernel)*Fraction(len(host-inner), len(host))**2
        remainder = baseline-uncentered-error_square
        assert remainder <= 0 or remainder**2 <= 4*uncentered*error_square
        cases += 1
    return cases


if __name__ == "__main__":
    shifts, caps = pair_perturbations()
    print(f"PASS {digit_boxes()} digit-box cases, {host_geometry()} shell and mass cases, "
          f"{original_ledger()} recurrence bounds, {marked_triple_constants()} marked-triple "
          f"constant checks, {marked_diagonals()} restored diagonal identities, "
          f"{shifts} pair perturbations, {caps} interior pair bounds, {centered_quartic()} quartic expansions, "
          f"{integer_block_transfer()} progression samplings, {derivative_energy()} derivative energy "
          f"cases and {trimmed_moments()} trimmed moment comparisons")
