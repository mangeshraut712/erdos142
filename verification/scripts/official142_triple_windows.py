#!/usr/bin/env python3
"""Integer certificate for the threefold dilation criterion."""

from collections import Counter
import json


B = 12
ROWS = range(B, 3*B)
COLS = range(1, B+1)
CRITICAL = (3*B//2, 2*B)


def cells(h, i):
    q = 3*B//(h+1)
    first = 3*B*B//(h+1)
    js = {1+j % B for j in range(h*(i-1)//B, (h+1)*i//B+1)}
    vs = {1+(-q*h-j) % B for j in range(1, q+1)}
    return q, first, js, vs


def update(grid):
    out = {}
    for h in ROWS:
        for i in COLS:
            q, first, js, vs = cells(h, i)
            high = max(grid[r, j] for r in range(first, 3*B) for j in js)
            rem = max(grid[r, j] for r in range(first, 3*B) for j in vs)
            numerator = 200*(q*B*high+i*rem)
            denominator = h*q*(200 if h in CRITICAL else 199)
            out[h, i] = max(grid[h, i], -(-numerator//denominator))
    return out


def check_all(grid, counts):
    for h, i in grid:
        q, first, js, vs = cells(h, i)
        # Independently compare each allowed pair of entries even across different rows.
        for r in range(first, 3*B):
            for j in js:
                for r2 in range(first, 3*B):
                    for v in vs:
                        lhs = 200*(q*B*grid[r, j]+i*grid[r2, v])
                        rhs = h*q*(200 if h in CRITICAL else 199)*grid[h, i]
                        assert lhs <= rhs
                        counts["inequalities"] += 1
                        counts["tight_inequalities"] += int(lhs == rhs)


def test_remainders(counts):
    for n in range(1, 41):
        for m in range(n+1, 3*n+1+3*(n>3*B)):
            h = min(3*B-1, B*m//n)
            for i in COLS:
                q, _, js, vs = cells(h, i)
                if m <= 3*n:
                    rem = (3*n-q*m) % n
                    assert rem == 0 or any((v-1)*n <= B*rem <= v*n for v in vs)
                for z in range(-(-(i-1)*m//B), i*m//B+1):
                    assert any((j-1)*n <= B*(z % n) <= j*n for j in js)
                    counts["integer_remainders"] += 1


def main():
    grid = {(h, i): 1 for h in ROWS for i in COLS}
    for _ in range(57):
        grid = update(grid)
    assert update(grid) == grid
    assert max(grid.values()) == 31
    assert sum(grid.values()) == 5327
    counts = Counter()
    check_all(grid, counts)
    test_remainders(counts)
    print(json.dumps({"status": "ok", "grid_sum": sum(grid.values()),
                      "grid_max": max(grid.values()), **counts}, sort_keys=True))


if __name__ == "__main__":
    main()
