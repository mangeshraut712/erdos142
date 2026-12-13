"""Integer and rational checks for the finite interval relaxation in Section 11."""
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import sys

import numpy as np

if not __debug__:
    sys.exit("Run without -O so the checks execute.")

HERE = Path(__file__).resolve().parent
L = 256


def upper_witness():
    data = json.loads((HERE / "grid_profiles.json").read_text())
    R = data.pop("R")
    assert sorted(map(int, data)) == list(range(1, L+1))
    # This bound makes every subsequent signed 64-bit sum exact.
    for row in [R, *data.values()]:
        assert all(type(v) is int and 0 <= v <= 10**9 for v in row)
    assert len(R) == L+1 and R[0] == 0
    assert (R[128], R[256]) == (59904, 70848)
    assert Fraction(R[256], R[128]) == Fraction(123, 104)
    counts = Counter()
    for i in range(1, L+1):
        assert R[i] >= R[i-1]
        counts["monotonicity"] += 1
        for j in range(1, min(i, L-i)+1):
            assert R[i+j] <= R[i]+R[j]
            counts["splits"] += 1
            if 2*i+j <= L:
                assert R[2*i+j] >= R[i]+R[j]
                counts["packings"] += 1
    for src, row in data.items():
        a = int(src)
        assert len(row) == a+1 and row[0] == 0
        for i in range(1, a+1):
            assert row[i]+row[a-i] == R[a] and row[i] >= row[i-1]
            counts["profile_positions"] += 1
            for j in range(i):
                assert row[i]-row[j] <= R[i-j]
                counts["windows"] += 1
        f = np.asarray(row, dtype=np.int64)
        # Each pair 0 <= b < y <= a occurs exactly once.
        B, Ym1 = np.triu_indices(a)
        Y = Ym1+1
        for d in range(1, (L-a)//2+1):
            X = np.minimum(np.minimum((d+B)//2, d+2*B-Y), a)
            U = np.maximum(np.maximum((Y+a-d+1)//2, 2*Y-B-d), 0)
            ok = (X > 0) & (U < a)
            x, u, y, b = X[ok], U[ok], Y[ok], B[ok]
            # Check the gap conditions independently of the endpoint formula.
            assert np.all(x+np.maximum(x, y-b) <= d+b)
            assert np.all(y+np.maximum(y-b, a-u) <= d+u)
            loss = np.maximum(0, f[np.minimum(x, y)]-f[np.maximum(u, b)])
            assert np.all(f[x]+f[y]-f[b]+R[a]-f[u]-loss <= R[a+2*d])
            counts["source_host_pairs"] += 1
            counts["slice_inequalities"] += len(x)
    return dict(counts)


def lower_certificate():
    # Sum nonnegative multiples of allowed slacks, with R_0 and F_0 zero.
    # Only the source a=128 is needed. The residual coefficients must be
    # exactly R_256 - (123/104) R_128.
    terms = Counter()
    lines = (HERE / "grid_weights.txt").read_text().splitlines()
    assert lines[0] == "[128]"
    for line in lines[1:]:
        weight, name, *coords = line.split()
        w = Fraction(weight)
        assert w > 0
        v = list(map(int, coords))
        def add(key, i, sign):
            assert 0 <= i <= (L if key == "R" else 128)
            if i:
                terms[key, i] += sign*w
        def R(i, s):
            add("R", i, s)
        def F(i, s):
            add("F", i, s)
        if name == "m":
            i, = v
            R(i, 1)
            R(i-1, -1)
        elif name in ("s", "p"):
            i, j = v
            assert i >= j >= 1
            if name == "s":
                R(i, 1)
                R(j, 1)
                R(i+j, -1)
            else:
                R(2*i+j, 1)
                R(i, -1)
                R(j, -1)
        elif name == "w":
            a, b, i = v
            assert a == 128 and 0 <= b < i <= a
            R(i-b, 1)
            F(i, -1)
            F(b, 1)
        elif name == "c":
            a, i, s = v
            assert a == 128 and s in (-1, 1)
            R(a, s)
            F(i, -s)
            F(a-i, -s)
        elif name == "t":
            a, H, x, b, y, u = v
            assert (a, H) == (128, 256)
            assert 0 < x <= u < a and 0 <= b < y <= a
            assert x+max(x, y-b) <= 64+b and y+max(y-b, a-u) <= 64+u
            R(H, 1)
            F(x, -1)
            F(y, -1)
            F(b, 1)
            R(a, -1)
            F(u, 1)
        else:
            raise ValueError(line)
    assert {k:v for k,v in terms.items() if v} == {
        ("R", 256): Fraction(1), ("R", 128): -Fraction(123, 104)}
    return len(lines)-1


if __name__ == "__main__":
    result = {"weighted_rows":lower_certificate(), "constraints":upper_witness(),
              "optimum":"123/104", "status":"PASS"}
    print(json.dumps(result, indent=2, sort_keys=True))
