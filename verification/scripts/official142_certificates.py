"""Verify bounded-gap certificates and finite transfers for official Erdős 142.

The default exhausts every canonical list for certificates up to 1.2 million
nodes and cross-checks smaller ones without the canonical pruning. For an
exhaustive recount of the largest trees, run with --full (C++17 compiler).
"""
from __future__ import annotations

import argparse
import itertools
import shutil
import subprocess
import tempfile
from fractions import Fraction
from pathlib import Path

# k, maximum gap, first length forcing a hole, canonical node count, witness gaps
CASES = (
    (3, 1, 3, 2, "1"),
    (3, 2, 9, 7, "212"),
    (3, 3, 23, 30, "3231323"),
    (3, 4, 34, 164, "143424341"),
    (3, 5, 73, 1_942, "545354515453545"),
    (3, 6, 113, 54_547, "564626456535654626465"),
    (3, 7, 193, 1_196_876, "767576717675764767576717675767"),
    (3, 8, 238, 72_215_454, "6875873687856878682868785687818757"),
    (3, 9, 384, 6_643_426_155, "98968979896598979868987478986897989569897986989"),
    (4, 1, 4, 3, "11"),
    (4, 2, 18, 33, "22122122"),
    (4, 3, 62, 4_788, "23131332331332331332233"),
    (4, 4, 229, 569_904_587, "1441432443341433442341432341432443341433442341432341432443341433442341441"),
    (5, 1, 5, 4, "111"),
    (5, 2, 32, 351, "12122212221222121"),
)


def has_progression(points, k, step_cap=None):
    if len(points) < k:
        return False
    step_max = (max(points) - min(points)) // (k - 1)
    if step_cap is not None:
        step_max = min(step_max, step_cap)
    return any(all(x + j * d in points for j in range(1, k))
               for x in points for d in range(1, step_max + 1))


def check_witness(k, q, threshold, points):
    assert min(points) == 0 and max(points) + 2 * q == threshold
    assert not has_progression(points, k)
    padded = {x + q - 1 for x in points}
    assert all(any(x + j in padded for j in range(q))
               for x in range(threshold - q))


def count_lists(k, q, canonical):
    # Direct test of arithmetic tuples ending at the newly appended site.
    # This recurrence is independent of the native future-forbidden mask.
    longest = nodes = 0

    def visit(points, last, previous):
        nonlocal longest, nodes
        nodes += 1
        longest = max(last, longest)
        first = q - previous + 1 if canonical else 1
        for gap in range(first, q + 1):
            y = last + gap
            if k == 3:
                # Previously occupied sites at offsets d and 2d would finish a triple.
                banned = any(y - d in points and y - 2*d in points
                             for d in range(1, y//2 + 1))
            else:
                banned = any(all(y-j*d in points for j in range(1, k))
                             for d in range(1, y//(k-1) + 1))
            if not banned:
                points.add(y)
                visit(points, y, gap)
                points.remove(y)

    visit({0}, 0, q)
    return longest + 2*q, nodes


def fast_triples(q):
    # A fresh occupied site x bans x+d for every earlier x-d.
    # With offsets measured relative to x, this is a shift and union.
    longest = nodes = 0

    def visit(last, backwards, banned, previous):
        nonlocal longest, nodes
        nodes += 1
        longest = max(longest, last)
        for gap in range(q - previous + 1, q + 1):
            if (banned >> gap) & 1:
                continue
            prior = backwards << gap
            visit(last + gap, prior | 1, (banned >> gap) | prior, gap)

    visit(0, 1, 0, q)
    return longest + 2*q, nodes


def coloring_checks():
    checks = 0
    for k in (3, 4):
        for n in range(2, 11):
            # Find one exact extremizer on this interval.
            candidates = (set(xs) for size in range(n, 0, -1)
                          for xs in itertools.combinations(range(n), size))
            extremizer = next(points for points in candidates if not has_progression(points, k))
            modulus = 2*n
            translates = [{(x+t) % modulus for x in extremizer} for t in range(modulus)]
            for points in translates:
                assert all(not all((x+j*d) % modulus in points for j in range(k))
                           for x in points for d in range(1, modulus))
            colors, uncovered = {}, set(range(modulus))
            while uncovered:
                best = max(translates, key=lambda block: len(block & uncovered))
                chosen = best & uncovered
                assert len(chosen)*modulus >= len(extremizer)*len(uncovered)
                color = 1 + max(colors.values(), default=-1)
                for x in chosen:
                    colors[x] = color
                uncovered -= chosen
            # Test the construction even in cases with several possible codes.
            palette = max(colors.values()) + 1
            m = 1
            while True:
                codes = next((xs for xs in itertools.combinations(range(m), palette)
                              if not has_progression(set(xs), k)), None)
                if codes is not None:
                    break
                m += 1
            encoded = {2*m*i + codes[colors[i]] for i in range(n)}
            assert not has_progression(encoded, k)
            ordered = sorted(encoded)
            assert all(y-x <= 3*m-1 for x, y in zip(ordered, ordered[1:]))
            assert min(ordered) < 2*m and 2*m*n-1-max(ordered) < 2*m
            # Include every row, then test the graph across the seam of 2mP.
            cyclic_graph = {2*m*i + codes[colors[i]] for i in range(modulus)}
            period = 2*m*modulus
            assert all(not all((x+j*d) % period in cyclic_graph for j in range(k))
                       for x in cyclic_graph for d in range(1, period))
            cyclic_order = sorted(cyclic_graph)
            distances = [y-x for x, y in zip(cyclic_order, cyclic_order[1:]+[cyclic_order[0]+period])]
            assert min(distances) >= m+1 and max(distances) <= 3*m-1
            checks += 1
    return checks


def decrement_checks():
    checks = 0
    for k, q, h in ((3, 2, 9), (3, 3, 23), (3, 4, 34), (3, 5, 73),
                     (4, 3, 62), (4, 4, 229)):
        for D in range(1, q):
            n = 3*h+1
            for shift in (0, 3):
                base = k+1
                digits = {0}
                for pos in range(5):
                    digits = {x + a*base**pos for x in digits for a in (0, 1)}
                occupied = {x+shift for x in digits if x+shift < n}
                assert not has_progression(occupied, k)
                compressed = set()
                next_site = empty_run = 0
                for x in range(n):
                    if x in occupied:
                        compressed.add(next_site)
                        next_site += 1
                        empty_run = 0
                    else:
                        empty_run += 1
                        next_site += empty_run <= D
                removed = n - next_site
                endpoints = sum(all(x-j not in occupied for j in range(D+1))
                                for x in range(D, n))
                assert removed == endpoints
                assert removed*(h-D) >= (q-D)*(n-h+1)
                assert len(compressed) == len(occupied)
                assert not has_progression(compressed, k, D)
                if D == 1:
                    assert k*len(occupied) <= (k-1)*(n-removed+D)
                checks += 1
    return checks


def thinning_checks():
    # Enumerate all thinnings of two different three-AP-free sets, and test
    # the disjoint-support product bound on affine maps modulo twice the size.
    from math import gcd
    from random import Random
    rng = Random(142)
    trials = 0
    for n, occupied in [(10, {0, 1, 3, 4, 9}), (12, {0, 2, 3, 5, 9})]:
        assert not has_progression(occupied, 3)
        modulus = 2*n
        units = [u for u in range(1, modulus) if gcd(u, modulus) == 1]
        for image_count in range(1, 9):
            for _ in range(8):
                maps = [(rng.choice(units), rng.randrange(modulus)) for _ in range(image_count)]
                supports = [{z for z in occupied if any((u*z+b) % modulus == x for u, b in maps)}
                            for x in range(n)]
                assert sum(map(len, supports)) <= image_count*len(occupied)
                low = [s for s in supports if n * len(s) <= 2*image_count*len(occupied)]
                assert 2*len(low) >= n
                disjoint = []
                used = set()
                for support in low:
                    if not used.intersection(support):
                        disjoint.append(support)
                        used.update(support)
                assert len(disjoint)*(1+image_count**2) >= len(low)
                possible = 2**len(occupied)
                covers = 0
                independent = 0
                for flags in itertools.product((False, True), repeat=len(occupied)):
                    retained = {x for x, keep in zip(sorted(occupied), flags) if keep}
                    covers += all(retained & support for support in supports)
                    independent += all(retained & support for support in disjoint)
                product_probability = Fraction(1)
                for support in disjoint:
                    product_probability *= 1-Fraction(1, 2**len(support))
                assert covers <= independent and Fraction(independent, possible) == product_probability
                trials += 1
    return trials


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="compile and recount all canonical trees")
    args = parser.parse_args()
    if not __debug__:
        parser.error("run with assertions enabled")
    for k, q, h, nodes, gaps in CASES:
        points = set(itertools.accumulate((int(x) for x in gaps), initial=0))
        check_witness(k, q, h, points)
        if nodes <= 1_200_000:
            result = fast_triples(q) if k == 3 else count_lists(k, q, True)
            assert result == (h, nodes), (k, q, result)
        if nodes < 6_000:
            assert count_lists(k, q, False)[0] == h
    if args.full:
        compiler = shutil.which("c++")
        if not compiler:
            parser.error("the full recount requires a C++17 compiler")
        with tempfile.TemporaryDirectory() as tmp:
            binary = Path(tmp) / "gap_search"
            source = Path(__file__).with_name("official142_gap_search.cpp")
            subprocess.run([compiler, "-std=c++17", "-O3", str(source), "-o", str(binary)], check=True)
            for k, q, h, nodes, _ in CASES:
                run = subprocess.run([str(binary), str(k), str(q), str(h)],
                                     check=True, capture_output=True, text=True)
                counts, positions = run.stdout.splitlines()
                assert tuple(map(int, counts.split())) == (h, nodes)
                check_witness(k, q, h, set(map(int, positions.split())))
                print(f"Full recount passed for k={k}, q={q}: H={h}, {nodes} nodes", flush=True)
    print(f"PASS {len(CASES)} gap witnesses, {sum(row[3]<=1_200_000 for row in CASES)} small tree recounts, "
          f"{coloring_checks()} coloring transfers, {decrement_checks()} compression checks, "
          f"and {thinning_checks()} affine-cover thinning cases.")


if __name__ == "__main__":
    main()
