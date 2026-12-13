"""Exhaustive finite checks for the cutoff decrement's interval reductions."""
from fractions import Fraction
from itertools import product
from cmath import exp
import json
from math import pi, sin


def interval_legal(word, cutoff):
    return not any(
        word[x] and word[x + d] and word[x + 2*d]
        for d in range(1, min(cutoff, (len(word) - 1)//2) + 1)
        for x in range(len(word) - 2*d)
    )


def periodic_legal(word, cutoff):
    period = len(word)
    return not any(
        word[x] and word[(x + d) % period] and word[(x + 2*d) % period]
        for x in range(period) for d in range(1, cutoff + 1)
    )


def check_completion_and_averaging():
    completions = windows = 0
    for n in range(1, 10):
        for word in product((0, 1), repeat=n):
            for cutoff in range(1, n + 3):
                if interval_legal(word, cutoff):
                    assert periodic_legal(word + (0,)*cutoff, cutoff)
                    completions += 1
                if periodic_legal(word, cutoff):
                    # 2E+2 is the last universal length with max step <= E.
                    for length in (cutoff, 2*cutoff + 2):
                        populations = []
                        for x in range(n):
                            window = tuple(word[(x + j) % n] for j in range(length))
                            assert interval_legal(window, length)
                            populations.append(sum(window))
                        assert sum(populations) == length*sum(word)
                        assert max(populations)*n >= length*sum(word)
                        windows += n
    # A step E+1 actually fits on 2E+3 sites and evades steps through E.
    for cutoff in range(1, 10):
        witness = (1,) + (0,)*cutoff
        witness = witness*2 + (1,)
        assert interval_legal(witness, cutoff)
        assert not interval_legal(witness, cutoff + 1)
    return completions, windows


def check_decimation():
    paddings = full = restricted = 0
    for length in range(1, 12):
        padded_length = 4*((length + 3)//4)
        for word in product((0, 1), repeat=length):
            padded = word + (0,)*(padded_length - length)
            if interval_legal(word, length):
                assert interval_legal(padded, padded_length)
                assert padded_length % 4 == 0
                assert 0 <= sum(word)*padded_length - sum(padded)*length <= 3*padded_length
                paddings += 1
                for start in range(padded_length):
                    for step in range(1, padded_length + 1):
                        # Every shorter version is a prefix of this progression.
                        child = padded[start::step]
                        assert interval_legal(child, len(child))
                        full += 1
            for cutoff in range(1, 5):
                if interval_legal(word, cutoff):
                    for step in range(1, cutoff + 1):
                        child_cutoff = cutoff//step
                        for start in range(length):
                            child = word[start::step]
                            assert interval_legal(child, child_cutoff)
                            restricted += 1
    return paddings, full, restricted


def check_constants():
    cases = 0
    for denominator in (9, 17, 128, 257):
        eps = Fraction(1, denominator)
        eta = eps/8
        coefficient = (Fraction(1, 2) - eta)*(1 - eta) - 2*eta
        assert coefficient >= Fraction(1, 2) - eps
        for scale in (1, 2, 3, 16, 128):
            alpha = eta/(16*scale)
            minimum_a = alpha - (1 + eta)*alpha**2
            assert minimum_a >= alpha/2
            assert minimum_a**2 >= (1 - eta)*alpha**2
            c = Fraction(1, 2) - eps
            assert 1/(alpha - c*alpha**2) - 1/alpha == c/(1 - c*alpha)
            cases += 1
    return cases


def check_cyclic_obstruction():
    moments = excess_bounds = deletions = losses = endpoints = fourier = smoothing = 0
    for p in (5, 7, 11, 13):
        triples = {
            (1 << x) | (1 << ((x + h) % p)) | (1 << ((x + 2*h) % p))
            for x in range(p) for h in range(1, p)
        }
        optimum = max((mask for mask in range(1 << p)
                       if all(mask & tri != tri for tri in triples)), key=int.bit_count)
        points = [x for x in range(p) if (optimum >> x) & 1]
        a = Fraction(len(points), p)
        images = [frozenset((u*x + v) % p for x in points)
                  for u in range(1, p) for v in range(p)]
        # Use each affine map with its own weight, including repeated images.
        for size in range(1, p + 1):
            for block in (set(range(size)), {x*x % p for x in range(size)}):
                ell = len(block)
                counts = [len(image & block) for image in images]
                mean = Fraction(sum(counts), len(images))
                variance = sum((x - mean)**2 for x in counts)/len(images)
                assert mean == a*ell
                assert variance == a*(1 - a)*ell*(p - ell)/(p - 1)
                moments += 1
                for cap in range(ell + 1):
                    if cap > mean:
                        excess = Fraction(sum(max(0, x - cap) for x in counts), len(images))
                        assert (cap - mean)*excess <= variance
                        excess_bounds += 1

        survivors = {frozenset(points), frozenset()}
        for d in (3, (p + 1)//2, p):
            for ell in (2, 3):
                hmax = (p - 1)//(d - 1)
                blocks = {}
                for h in range(1, hmax + 1):
                    blocks[h] = []
                    for r in range(h):
                        sites = list(range(r, p, h))
                        blocks[h].extend(frozenset(sites[j:j + ell])
                                         for j in range(0, len(sites) - ell + 1, ell))
                for cap in range(1, ell):
                    for image in set(images):
                        remove = set()
                        total_excess = 0
                        for groups in blocks.values():
                            for block in groups:
                                occupied = sorted(image & block)
                                remove.update(occupied[cap:])
                                total_excess += max(0, len(occupied) - cap)
                        retained = image - remove
                        survivors.add(retained)
                        assert len(remove) <= total_excess
                        losses += bool(remove)
                        deletions += 1
                        for h, groups in blocks.items():
                            assert all(len(retained & block) <= cap for block in groups)
                            for start in range(p):
                                sites = list(range(start, p, h))
                                for m in range(d, len(sites) + 1):
                                    window = frozenset(sites[:m])
                                    count = sum(block <= window for block in groups)
                                    fragment = m - ell*count
                                    assert 0 <= fragment < 2*ell
                                    assert len(retained & window) <= cap*count + fragment
                                    endpoints += 1

        roots = [exp(-2j*pi*j/p) for j in range(p)]
        for retained in survivors:
            mask = sum(1 << x for x in retained)
            assert all(mask & tri != tri for tri in triples)
            density = len(retained)/p
            coeff = [sum(roots[(j*x) % p] for x in retained)/p for j in range(p)]
            triple_sum = sum(coeff[j]**2 * coeff[-2*j % p] for j in range(p))
            assert abs(triple_sum - density/p) < 1e-12
            peak = max(range(1, p), key=lambda j: abs(coeff[j]))
            assert abs(coeff[peak]) + 1e-12 >= density**2 - 1/p
            fourier += 1
            h = pow(peak, -1, p)
            for m in range(1, p + 1):
                kernel = abs(sum(roots[(j*h*peak) % p] for j in range(m))/m)
                assert abs(kernel - sin(pi*m/p)/(m*sin(pi/p))) < 1e-12
                densest = max(sum((x + j*h) % p in retained for j in range(m))/m
                              for x in range(p))
                assert densest + 1e-12 >= density + kernel*abs(coeff[peak])
                smoothing += 1
    assert losses > 0
    return {
        'affine_moments': moments, 'expected_excess_bounds': excess_bounds,
        'deletion_examples': deletions, 'positive_deletions': losses,
        'block_endpoint_checks': endpoints, 'cyclic_fourier_identities': fourier,
        'cyclic_smoothing_checks': smoothing,
    }


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run finite checks without Python optimization.')
    completions, windows = check_completion_and_averaging()
    paddings, full, restricted = check_decimation()
    print(json.dumps({
        'periodic_completions': completions,
        'periodic_windows': windows,
        'padded_hosts': paddings,
        'unrestricted_progressions': full,
        'restricted_progressions': restricted,
        'rational_slack_cases': check_constants(),
        **check_cyclic_obstruction(),
    }))
