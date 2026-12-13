"""Exact finite checks for the short-difference comparison and scale interpolation."""
from collections import deque
from fractions import Fraction
import json
from pathlib import Path


DATA = (Path(__file__).resolve().parents[2] / "verification/results"
        / "OFFICIAL142_CUTOFFS_20261212.json")


def certify_cycle_mean(k, cutoff, mean):
    """Give every directed cycle an upper bound and find a tight cycle."""
    width = (k - 1) * cutoff
    full_mask = (1 << width) - 1
    forbidden = [
        sum(1 << (start + i * step) for i in range(k))
        for step in range(1, cutoff + 1)
        for start in range(width + 1 - (k - 1) * step)
    ]

    def allowed(word):
        return all(word & edge != edge for edge in forbidden)

    vertices = [word for word in range(1 << width) if allowed(word)]
    index = {word: i for i, word in enumerate(vertices)}
    edges = []
    for i, word in enumerate(vertices):
        for bit in (0, 1):
            extended = 2 * word + bit
            if allowed(extended):
                target = index[extended & full_mask]
                gain = bit * mean.denominator - mean.numerator
                edges.append((i, target, gain))

    potential = [0] * len(vertices)
    for _ in vertices:
        changed = False
        for u, v, gain in edges:
            if potential[u] + gain > potential[v]:
                potential[v] = potential[u] + gain
                changed = True
        if not changed:
            break
    # Summing this inequality around any cycle bounds its mean by the input.
    assert all(potential[u] + gain <= potential[v] for u, v, gain in edges)
    tight = [[] for _ in vertices]
    indegree = [0] * len(vertices)
    for u, v, gain in edges:
        if potential[u] + gain == potential[v]:
            tight[u].append(v)
            indegree[v] += 1
    roots = deque(i for i, degree in enumerate(indegree) if degree == 0)
    removed = 0
    while roots:
        u = roots.popleft()
        removed += 1
        for v in tight[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                roots.append(v)
    assert removed < len(vertices), "A tight cycle must attain the claimed mean"
    return len(vertices)


def check_interpolation(sizes):
    checks = 0
    for j in range(1, (len(sizes) - 1).bit_length()):
        total = 1 << j
        for i in range(j):
            block = 1 << i
            block_density = Fraction(sizes[block], block)
            total_density = Fraction(sizes[total], total)
            for x in range(block, total + 1):
                relative_density = Fraction(sizes[x], x) / block_density
                lower = (1 - Fraction(total, x) * (1 - total_density / block_density)
                         - Fraction(block, x))
                assert lower <= relative_density <= 1 + Fraction(block, x)
                checks += 1
    return checks


def main():
    means = {
        3: [Fraction(2, 3), Fraction(2, 3), Fraction(1, 2), Fraction(4, 9)],
        4: [Fraction(3, 4), Fraction(2, 3), Fraction(2, 3)],
        5: [Fraction(4, 5), Fraction(4, 5)],
    }
    runs = json.loads(DATA.read_text())["runs"]
    vertices = comparisons = interpolations = 0
    for k, row in means.items():
        sizes = [0] + [entry["r"] for entry in runs[str(k)]]
        interpolations += check_interpolation(sizes)
        for cutoff, mean in enumerate(row, 1):
            vertices += certify_cycle_mean(k, cutoff, mean)
            for n in range(4 * cutoff, len(sizes)):
                q = n // (2 * cutoff)
                ratio = Fraction(n, sizes[n]) * mean
                upper = Fraction(n, cutoff * sizes[q])
                assert Fraction(n, n + cutoff) <= ratio <= upper <= Fraction(3*q, sizes[q])
                comparisons += 1
    print(json.dumps({"cycle_mean_certificates": sum(map(len, means.values())),
                      "graph_vertices": vertices, "finite_comparisons": comparisons,
                      "interpolation_checks": interpolations}))


if __name__ == "__main__":
    main()
