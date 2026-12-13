"""Exact finite checks for the separated-block deduction of the logarithmic bound."""
import json
from fractions import Fraction
from itertools import combinations


def extremizer(length, terms):
    """Search in decreasing order of size, checking every allowable difference."""
    interval = range(1, length + 1)
    progressions = [
        set(range(start, start + terms * step, step))
        for step in range(1, (length - 1) // (terms - 1) + 1)
        for start in range(1, length - (terms - 1) * step + 1)
    ]
    for size in range(length, -1, -1):
        for candidate in combinations(interval, size):
            points = set(candidate)
            if all(not row <= points for row in progressions):
                return points
    raise AssertionError("The empty set is progression-free")


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    # Test the entire windows, independently of any particular extremizer.
    owner = {}
    for j in range(5):
        length = 4 ** j
        owner.update(dict.fromkeys(range(3 * length + 1, 4 * length + 1), j))
    triples = 0
    for x, y in combinations(sorted(owner), 2):
        z = 2 * y - x
        if z in owner:
            assert owner[x] == owner[y] == owner[z]
            triples += 1

    sizes = {}
    for terms in (3, 4, 5):
        union = set()
        densities = []
        sizes[terms] = []
        for length in (1, 4, 16):
            sample = extremizer(length, terms)
            densities.append(Fraction(len(sample), length))
            sizes[terms].append(len(sample))
            union.update(3 * length + x for x in sample)
        for first, second in combinations(sorted(union), 2):
            step = second - first
            assert any(first + i * step not in union for i in range(2, terms))
        mass = sum(Fraction(1, x) for x in union)
        assert mass >= sum(densities) / 4
        assert all(right <= left for left, right in zip(densities, densities[1:]))
    print(json.dumps({"status": "passed", "within_window_triples": triples,
                      "extremal_sizes_at_1_4_16": sizes}))


if __name__ == "__main__":
    main()
