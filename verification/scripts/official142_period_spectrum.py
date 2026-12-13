"""Finite divisor, wrap-matching, and undeleted affine-image checks."""
from cmath import exp
from fractions import Fraction
from functools import cache
from itertools import combinations
import json
from math import gcd, pi, sin


def triples(length, cyclic):
    if cyclic:
        return {(1 << x) | (1 << ((x + h) % length)) | (1 << ((x + 2*h) % length))
                for h in range(1, length) for x in range(length)}
    return {(1 << x) | (1 << (x + h)) | (1 << (x + 2*h))
            for h in range(1, length) for x in range(length - 2*h)}


@cache
def cyclic_words(length):
    forbidden = triples(length, True)
    return tuple(mask for mask in range(1 << length) if all(mask & edge != edge for edge in forbidden))


def check_spectrum():
    cubics = even_zero = unit_lifts = subgroup_caps = sine_caps = structural = 0
    alpha = {1: Fraction(2, 3), 2: Fraction(2, 3), 3: Fraction(1, 2)}
    for p in range(2, 16):
        roots = [exp(-2j*pi*x/p) for x in range(p)]
        words = cyclic_words(p)
        largest = max(words, key=int.bit_count)
        for mask in words:
            points = [x for x in range(p) if mask >> x & 1]
            a = len(points)/p
            coeff = [sum(roots[t*x % p] for x in points)/p for t in range(p)]
            signed = sum(coeff[s]**2*coeff[-2*s % p] for s in range(p))
            assert abs(signed - a/p) < 1e-12
            assert max(abs(z) for z in coeff[1:]) + 1e-12 >= a*a - 1/p
            cubics += 1
            if p % 2 == 0:
                extra = coeff[p//2]**2*a
                assert abs(extra.imag) < 1e-12 and extra.real >= -1e-12
                even_zero += 1
            if mask not in (largest, 0) and (p > 10 or len(points) < 2):
                continue
            for t in range(1, p):
                g = gcd(t, p)
                q = p//g
                h = next(h for h in range(1, p) if gcd(h, p) == 1 and t*h % p == g)
                unit_lifts += 1
                orbit_max = max(sum((mask >> ((x + j*q) % p)) & 1 for j in range(g))/g
                                for x in range(p))
                assert orbit_max + 1e-12 >= a + abs(coeff[t])
                for d, cap in alpha.items():
                    if g > d:
                        assert orbit_max <= cap + 1e-12
                        subgroup_caps += 1
                for m in range(1, p + 1):
                    kernel = abs(sum(roots[t*j*h % p] for j in range(m)))/m
                    assert abs(kernel - abs(sin(pi*m/q))/(m*sin(pi/q))) < 1e-12
                    maximum = max(sum((mask >> ((x + j*h) % p)) & 1 for j in range(m))
                                  for x in range(p))
                    assert maximum/m + 1e-12 >= a + kernel*abs(coeff[t])
                    for d, cap in alpha.items():
                        assert maximum <= cap*(m + d)
                        sine_caps += 1
        if p <= 11:
            allowed = set(words)
            for cutoff in range(p//2, p):
                if p > 2*cutoff + 1:
                    continue
                forbidden = {(1 << x) | (1 << ((x+h) % p)) | (1 << ((x+2*h) % p))
                             for x in range(p) for h in range(1, cutoff + 1)}
                for mask in range(1 << p):
                    assert (mask in allowed) == all(mask & edge != edge for edge in forbidden)
                    structural += 1
    return {'cyclic_cubic_identities': cubics, 'even_zero_fiber_checks': even_zero,
            'unit_character_lifts': unit_lifts, 'whole_orbit_caps': subgroup_caps,
            'sine_multiplier_caps': sine_caps, 'short_period_graph_masks': structural}


def check_matchings():
    covers = inequalities = positive = 0
    for p in (5, 7, 9, 11):
        wrapped = triples(p, True) - triples(p, False)
        maximum = max(mask.bit_count() for mask in cyclic_words(p))

        @cache
        def matching(word):
            return max((1 + matching(word ^ edge) for edge in wrapped if word & edge == edge), default=0)

        for n in range(p, min(14, p + 3) + 1):
            forbidden = triples(n, False)
            for mask in range(1 << n):
                if any(mask & edge == edge for edge in forbidden):
                    continue
                for start in range(n - p + 1):
                    local = (mask >> start) % (1 << p)
                    count = matching(local)
                    assert local.bit_count() - 3*count <= maximum
                    covers += 1
                    for d, cap in ((1, Fraction(2, 3)), (2, Fraction(2, 3)), (3, Fraction(1, 2))):
                        required = mask.bit_count() - cap*(n - p + 2*d) - maximum
                        assert 3*count >= required
                        positive += required > 0
                        inequalities += 1
    assert positive
    return {'wrapped_matching_covers': covers, 'finite_window_inequalities': inequalities,
            'positive_matching_lower_bounds': positive}


def check_overlap():
    periodic = common_windows = interval_sets = 0
    for actual_period in range(2, 10):
        for cutoff in range(1, 5):
            edges = {(1 << x) | (1 << ((x+h) % actual_period)) | (1 << ((x+2*h) % actual_period))
                     for x in range(actual_period) for h in range(1, cutoff+1)}
            for word in range(1 << actual_period):
                if any(word & edge == edge for edge in edges):
                    continue
                for p in range(2, 2*cutoff + 2):
                    available = set(cyclic_words(p))
                    overlap = [((word >> x) & 1) & ((word >> ((x+p) % actual_period)) & 1)
                               for x in range(actual_period)]
                    for start in range(actual_period):
                        local = sum(overlap[(start+j) % actual_period] << j for j in range(p))
                        assert local in available
                        common_windows += 1
                    assert p*sum(overlap) <= actual_period*max(z.bit_count() for z in available)
                    opposite = sum(((word >> x) ^ (word >> ((x+p) % actual_period))) & 1
                                   for x in range(actual_period))
                    assert opposite == 2*(word.bit_count() - sum(overlap))
                    periodic += 1
    for n in range(2, 14):
        forbidden = triples(n, False)
        for word in range(1 << n):
            if any(word & edge == edge for edge in forbidden):
                continue
            for p in range(2, n+1):
                overlap = word & (word >> p)
                assert overlap.bit_count()*p <= n*max(z.bit_count() for z in cyclic_words(p))
                interval_sets += 1
    return {'periodic_overlap_means': periodic, 'admissible_common_site_windows': common_windows,
            'interval_shift_counts': interval_sets}


def check_undeleted_images():
    moments = orbits = good_windows = 0
    for p in (7, 11, 13):
        opt = max(cyclic_words(p), key=int.bit_count)
        points = [x for x in range(p) if opt >> x & 1]
        a = Fraction(len(points), p)
        images = [frozenset((h*x + v) % p for x in points) for h in range(1, p) for v in range(p)]
        for d in (3, (p + 1)//2, p - 1):
            for ell in (2, 3):
                threshold = Fraction(1, 4)
                blocks = {}
                for h in range(1, (p - 1)//(d - 1) + 1):
                    groups = []
                    for r in range(h):
                        seq = list(range(r, p, h))
                        groups.extend(frozenset(seq[i:i+ell]) for i in range(0, len(seq) - ell + 1, ell))
                    blocks[h] = groups
                bad_by_image = [0]*len(images)
                for groups in blocks.values():
                    for block in groups:
                        counts = [len(block & image) for image in images]
                        assert sum(counts) == len(images)*a*ell
                        variance = sum((v - a*ell)**2 for v in counts)/len(images)
                        assert variance == a*(1-a)*ell*(p-ell)/(p-1)
                        for i, v in enumerate(counts):
                            bad_by_image[i] += abs(v-a*ell) > threshold*ell
                        moments += 1
                block_count = sum(map(len, blocks.values()))
                assert sum(bad_by_image) <= len(images)*block_count*a/(threshold**2*ell)
                image = images[min(range(len(images)), key=bad_by_image.__getitem__)]
                assert len(image) == len(points) and sum(1 << x for x in image) in cyclic_words(p)
                orbits += 1
                for h, groups in blocks.items():
                    if any(abs(len(image & b)-a*ell) > threshold*ell for b in groups):
                        continue
                    for start in range(p):
                        seq = list(range(start, p, h))
                        for m in range(d, len(seq) + 1):
                            window = frozenset(seq[:m])
                            full = ell*sum(b <= window for b in groups)
                            assert m-full < 2*ell
                            assert abs(len(image & window)-a*m) <= threshold*full + (m-full)*max(a, 1-a)
                            good_windows += 1
    return {'affine_block_moments': moments, 'exact_undeleted_optima': orbits,
            'two_sided_window_checks': good_windows}


def check_signed_spans():
    integer_phases = translations = span_bounds = positive_tails = 0
    cases = []
    for n in range(6, 14):
        edges = triples(n, False)
        legal = (w for w in range(1 << n) if all(w & edge != edge for edge in edges))
        cases.append((max(legal, key=int.bit_count), 2*n + 1, n))
    for p in (9, 11, 13, 15):
        cases.append((max(cyclic_words(p), key=int.bit_count), p, (p-1)//2))
    for word, group, length in cases:
        roots = [exp(-2j*pi*x/group) for x in range(group)]
        points = [x for x in range(group) if word >> x & 1]
        weights = [abs(sum(roots[t*x % group] for x in points)/group)**2 for t in range(group)]
        mean = len(points)/group
        assert abs(sum(weights) - mean) < 1e-12
        for ell in (2, 3, 5):
            horizon = length//ell
            mismatch = {}
            for k in range(1, horizon + 1):
                shift = k*ell
                distance = sum(((word >> x) ^ (word >> ((x+shift) % group))) & 1
                               for x in range(group))/group
                measured = sum(w*abs(roots[t*shift % group]-1)**2 for t, w in enumerate(weights))
                assert abs(distance - measured) < 1e-12
                mismatch[k] = distance
                translations += 1
            for rank in (1, 2):
                for q in (2, 3, 4, 5):
                    if q**rank > horizon:
                        continue
                    for gamma in combinations(range(1, group), rank):
                        shift_index = next(k for k in range(1, q**rank + 1) if all(
                            q*min((t*k*ell) % group, (-t*k*ell) % group) <= group for t in gamma))
                        signed_span = {0}
                        for t in gamma:
                            signed_span |= {(v + sign*t) % group for v in signed_span for sign in (-1, 1)}
                        residues = [(t*shift_index*ell) % group for t in signed_span]
                        assert all(q*min(x, group-x) <= rank*group for x in residues)
                        integer_phases += 1
                        tail = sum(w for t, w in enumerate(weights) if t not in signed_span)
                        factor = max(abs(roots[x] - 1)**2 for x in residues)
                        assert factor <= 4*pi*pi*(rank/q)**2 + 1e-12
                        lower = (min(mismatch.values()) - factor*mean)/4
                        assert tail + 1e-12 >= lower
                        positive_tails += lower > 1e-12
                        span_bounds += 1
    assert positive_tails > 0
    return {'signed_span_phase_returns': integer_phases, 'translated_parseval_checks': translations,
            'signed_span_tail_bounds': span_bounds, 'positive_signed_span_certificates': positive_tails}


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run finite checks without Python optimization.')
    print(json.dumps({**check_spectrum(), **check_matchings(), **check_overlap(), **check_undeleted_images(),
                      **check_signed_spans()}))
