"""Exact finite checks of the affine label selection and cyclic Bohr packing."""
from cmath import exp
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from math import gcd, lcm, pi, prod


def label_progressions(vectors, k):
    available = set(vectors)
    edges = set()
    for a, b in combinations(sorted(vectors), 2):
        sequence = tuple(tuple(x + j*(y-x) for x, y in zip(a, b)) for j in range(k))
        if all(v in available for v in sequence):
            edges.add(frozenset(sequence))
    return edges


def largest_free(points, edges):
    for size in range(len(points), -1, -1):
        for choice in combinations(points, size):
            chosen = frozenset(choice)
            if not any(edge <= chosen for edge in edges):
                return chosen


def projection_check(vectors, k):
    t = len(vectors)
    edges = label_progressions(vectors, k)
    bins = sorted(v[0] for v in largest_free([(i,) for i in range(t)],
                  label_progressions([(i,) for i in range(t)], k)))
    # Every bin length is divisible by the coordinate gcd of each difference.
    # This realizes the two bin-hit moments exactly on a finite torus grid.
    length = lcm(*(gcd(*(x-y for x, y in zip(a, b))) for a, b in combinations(vectors, 2)))
    modulus = 4*t*length
    first, second, single = (Counter() for _ in range(3))
    trials = 0
    for angles in product(range(modulus), repeat=len(vectors[0])):
        base = [sum(w*x for w, x in zip(angles, v)) for v in vectors]
        for translation in range(modulus):
            hits = {e: [] for e in bins}
            for v, shift in zip(vectors, base):
                cell, offset = divmod((translation+shift) % modulus, 2*length)
                if cell in hits and offset < length:
                    hits[cell].append(v)
            retained = set()
            for e, occupants in hits.items():
                z = len(occupants)
                first[e] += z
                second[e] += z*(z-1)
                if z == 1:
                    single[e] += 1
                    retained.add(occupants[0])
            assert all(not edge <= retained for edge in edges)
            trials += 1
    for e in bins:
        assert 4*first[e] == trials
        assert 16*t*second[e] == (t-1)*trials
        assert single[e] >= first[e]-second[e]
        assert 16*single[e] >= 3*trials
    assert edges
    return trials


def circle_abs(x, modulus):
    return min(x % modulus, (-x) % modulus)


def bohr(modulus, coordinates, factor=1):
    return {x for x in range(modulus)
            if all(circle_abs(f*x, modulus) <= factor*w for f, w in coordinates)}


def cyclic_progressions(points, modulus, k):
    for x in points:
        for y in points:
            if x == y:
                continue
            step = (y-x) % modulus
            word = tuple((x+j*step) % modulus for j in range(k))
            if all(v in points for v in word):
                yield word


def packing_check(modulus, coordinates, seeds, k, parent_coordinates=()):
    small = bohr(modulus, coordinates)
    large = bohr(modulus, coordinates, 32)
    parent = bohr(modulus, parent_coordinates)
    domain = bohr(modulus, parent_coordinates, Fraction(1, 2))
    assert small <= domain and len(large) <= 65**len(coordinates)*len(small)
    assert len(parent) <= 5**len(parent_coordinates)*len(domain)
    covered = set()
    centers = []
    for x in [*seeds, *sorted(domain)]:
        if x in domain and x not in covered:
            centers.append(x)
            covered.update((x+v) % modulus for v in large)
    assert domain <= covered
    assert len(centers)*len(large) >= len(domain)
    assert len(centers)*len(small) <= len(parent)

    used = [(f, modulus//(16*w)) for f, w in coordinates if modulus//(16*w) >= 4]
    rotation_probability = prod(Fraction(q//4+1, 8*q) for _, q in used)
    assert rotation_probability >= Fraction(1, 32**len(coordinates))
    labels = {}
    for x in centers:
        vector = []
        for f, q in used:
            # A rotation of zero, with distances measured in units of 1/(M q).
            allowed = [e for e in range(q//4+1)
                       if 16*circle_abs(q*f*x-e*modulus, q*modulus) <= modulus]
            assert len(allowed) <= 1
            if not allowed:
                break
            vector.append(allowed[0])
        else:
            label = tuple(vector)
            assert label not in labels
            labels[label] = x
            for v in small:
                assert all(8*circle_abs(q*f*(x+v)-e*modulus, q*modulus) <= modulus
                           for (f, q), e in zip(used, label))
    assert len(labels)*32**len(coordinates) >= len(centers)
    label_edges = label_progressions(list(labels), k)
    selected = largest_free(sorted(labels), label_edges)
    assert len(selected) >= 2
    assert 16*len(selected) >= 3*len(labels)
    # With the selected labels the whole translates localize every progression.
    owners = {}
    for label in selected:
        x = labels[label]
        for v in small:
            point = (x+v) % modulus
            assert point in parent and point not in owners
            owners[point] = x
    internal = wrapping = 0
    for word in cyclic_progressions(owners, modulus, k):
        assert len({owners[x] for x in word}) == 1
        internal += 1
        wrapping += int(word[0] == modulus-1 and word[1] == 0)
    # Place identical cyclically free pieces in all copies.
    cycles = {frozenset(w) for w in cyclic_progressions(small, modulus, k)}
    piece = largest_free(sorted(small), cycles)
    union = {(labels[e]+v) % modulus for e in selected for v in piece}
    assert len(union) == len(selected)*len(piece)
    assert next(cyclic_progressions(union, modulus, k), None) is None
    return internal, wrapping, len(label_edges)


def interval_check():
    tests = repeated = 0
    for n in range(3, 8):
        m = 2*n+1
        for k in (3, 4, 5):
            edges = label_progressions([(i,) for i in range(n)], k)
            ordinary = {frozenset(v[0] for v in edge) for edge in edges}
            cyclic = {frozenset(w) for w in cyclic_progressions(range(m), m, k)}
            assert ordinary == {e for e in cyclic if max(e) < n}
            repeated += sum(len(e) < k for e in cyclic)
            r = len(largest_free(list(range(n)), ordinary))
            extremizer = largest_free(list(range(m)), cyclic)
            occupancies = [sum((x+z) % m in extremizer for x in range(n)) for z in range(m)]
            assert sum(occupancies) == n*len(extremizer) and max(occupancies) <= r
            tests += 1
    assert repeated > 0
    return tests


def spectral_check():
    # Check the Fourier-to-spatial comparison in (B4), also for repeated
    # representations of a frequency. The example need not be an extremizer
    # for this comparison; extremality enters (B3) in the next proof step.
    cases = [(257, (7,), (4,)), (251, (1, 2), (2, 3)),
             (315, (5, 10), (1, 2)), (255, (17, 15), (1, 1))]
    for m, generators, lengths in cases:
        rank = len(generators)
        frequencies = {sum(a*x for a, x in zip(ns, generators)) % m
                       for ns in product(*(range(-h, h+1) for h in lengths))}
        shape = [x for x in range(m) if all(
            16*rank*h*circle_abs(x*g, m) <= m for g, h in zip(generators, lengths))]
        assert len(shape)*prod(16*rank*h for h in lengths) >= m
        occupied = [0, 1, 3, 4, 9, 10, 12, 13]
        smoothed = Counter((x+y) % m for x in occupied for y in shape)
        denominator = len(occupied)*len(shape)
        squared = m*sum(count**2 for count in smoothed.values())/denominator**2
        peak = m*max(smoothed.values())/denominator
        energy = 0
        for freq in frequencies:
            phase = -2j*pi*freq/m
            assert abs(sum(exp(phase*x) for x in shape)/len(shape)) >= .5-1e-10
            energy += abs(sum(exp(phase*x) for x in occupied)/len(occupied))**2
        assert energy <= 4*squared + 1e-8
        assert squared <= peak + 1e-8
    return len(cases)


if __name__ == "__main__":
    trial_count = (projection_check([(-2,), (-1,), (0,), (1,), (2,)], 4)
                   + projection_check([(0, 0), (1, 1), (2, 2), (0, 1)], 3))
    dependent = [(1, 1), (2, 2), (3, 90)]
    tests = [packing_check(2048, dependent, range(0, 2048, 64), 3, parent)
             for parent in ((), ((1, 768),))]
    tests.append(packing_check(2048, [(1, 2)], range(0, 2048, 128), 4))
    p, q = 257, 259
    first = [(i*p+2)//4 for i in range(4)]
    second = [(i*q+2)//4 for i in range(4)]
    seeds = [a+p*((b-a)*pow(p, -1, q) % q) for a, b in product(first, second)]
    tests.append(packing_check(p*q, [(q, q), (p, p)], seeds, 3))
    assert all(internal and wrapping for internal, wrapping, _ in tests)
    assert sum(c for _, _, c in tests) > 0
    print(json.dumps({"affine_projections": trial_count, "guarded_packings": len(tests),
                      "within_copy_progressions": sum(a for a, _, _ in tests),
                      "forward_wrapping_examples": sum(b for _, b, _ in tests),
                      "excluded_label_progressions": sum(c for _, _, c in tests),
                      "interval_cyclic_comparisons": interval_check(),
                      "spectral_comparisons": spectral_check()}))
