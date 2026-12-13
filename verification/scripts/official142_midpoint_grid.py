"""Certify the exact maximum for strict midpoint defect on the five-by-five grid."""
from collections import Counter
from itertools import combinations
import json


def reflect(center, x):
    return (2*(center % 5) - x % 5) % 5 + 5*((2*(center//5) - x//5) % 5)


def reflection_tables():
    # Split a 25-bit point set into blocks of at most eight bits. Each
    # table entry reflects the selected sites other than the center.
    tables = []
    for center in range(25):
        chunks = []
        for start in range(0, 25, 8):
            table = [0]*(1 << min(8, 25-start))
            for mask in range(1, len(table)):
                low = mask & -mask
                site = start + low.bit_length()-1
                extra = 0 if site == center else 1 << reflect(center, site)
                table[mask] = table[mask ^ low] | extra
            chunks.append(table)
        tables.append(chunks)
    return tables


def is_midpoint(center, mask, tables):
    a, b, c, d = tables[center]
    reflected = a[mask & 255] | b[(mask >> 8) & 255] | c[(mask >> 16) & 255] | d[mask >> 24]
    return bool(mask & reflected)


def core(mask, tables):
    while mask:
        remaining = mask
        midpoints = 0
        while remaining:
            bit = remaining & -remaining
            if is_midpoint(bit.bit_length()-1, mask, tables):
                midpoints |= bit
            remaining ^= bit
        if midpoints == mask:
            break
        mask = midpoints
    return mask


def main():
    tables = reflection_tables()
    pairs = [(x, reflect(0, x)) for x in range(1, 25) if x < reflect(0, x)]
    assert len(pairs) == 12
    histogram = Counter()
    for chosen in combinations(pairs, 10):
        masks = [1]  # The proposed highest point is zero.
        for x, opposite in chosen:
            masks = [s | bit for s in masks for bit in (1 << x, 1 << opposite)]
        for s in masks:
            histogram[core(s, tables).bit_count()] += 1
    assert sum(histogram.values()) == 67584 and histogram[0] == 0

    order = (2, 4, 5, 7, 10, 11, 6, 12, 1, 15)
    witness = sum(1 << x for x in order)
    remainder = witness
    for x in order:
        assert not is_midpoint(x, remainder, tables)
        remainder ^= 1 << x
    # Independently check the strict inequalities of the explicit potential.
    value = {x: 3**j for j, x in enumerate(reversed(order))}
    triples = 0
    for middle in order:
        for left, right in combinations(order, 2):
            if reflect(middle, left) == right:
                assert value[left]+value[right] > 2*value[middle]
                triples += 1
    assert triples > 0 and core(witness, tables) == 0
    print(json.dumps({"eleven_point_candidates": sum(histogram.values()),
                      "core_sizes": dict(sorted(histogram.items())),
                      "attaining_size": len(order), "witness_triples": triples}))


if __name__ == "__main__":
    main()
