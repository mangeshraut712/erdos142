"""Rigorous enclosures for the infinite V, U and G in the three-term problem.

Finite optima by exact search. Continue each witness greedily, and bound
the unrestricted infinite remainder using the proof in Section 23.
"""
from fractions import Fraction as F
from math import lcm
import json
import sys

if not __debug__:
    sys.exit("Assertions must be enabled. Run without -O.")

H = 64
END = 512
SCALES = (F(1,4), F(1,2), F(1), F(2), F(4), F(8))


def free(a):
    points = set(a)
    return len(points) == len(a) and not any(
        2*y-x in points for x in a for y in a if x < y)


def optimal(w):
    """Solve all suffixes from the right. Each earlier choice bans later thirds."""
    h = len(w)
    unit = lcm(*(x.denominator for x in w))
    weight = [int(x*unit) for x in w]
    assert all(0 < y == x*unit for x, y in zip(w, weight))
    suffix = [0]*(h+1)
    winners = [()]*(h+1)
    nodes = 0

    def search(i, chosen, banned, score):
        nonlocal nodes, best, record
        nodes += 1
        if score > best:
            best, record = score, chosen
        # If the unrestricted suffix cannot improve the best, no later first
        # choice can either. All suffix values used here were solved earlier.
        while i < h and score+suffix[i] > best:
            if not (banned >> i & 1):
                new = banned
                for j in chosen:
                    new |= 1 << (2*i-j)
                search(i+1, chosen+(i,), new, score+weight[i])
            i += 1

    for i in range(h-1, -1, -1):
        best, record = suffix[i+1], winners[i+1]
        search(i+1, (i,), 0, weight[i])
        suffix[i], winners[i] = best, record
        assert free(record) and min(record) >= i
        assert sum(weight[j] for j in record) == best
    return [F(x,unit) for x in reversed(suffix)], record, nodes


def extend(a):
    old = set(a)
    for j in range(H, END):
        if all(2*i-j not in old for i in old):
            old.add(j)
    out = sorted(old)
    assert free(out) and out[:len(a)] == list(a)
    return out


def enclose(weights, r):
    assert len(weights) == END+1 and sum(weights) < 1
    assert all(weights[i] >= weights[i+1] for i in range(H, END))
    opt, a, nodes = optimal(weights[:H])
    witness = extend(a)
    lower = sum(weights[i] for i in witness)
    # The first END-H sites after the search are split into H-blocks.
    # Prefix counts within each block are at most r(j).
    upper = opt[H]+sum(weights[i]*(r[i%H+1]-r[i%H]) for i in range(H, END))
    upper += r[H]*(weights[END]+(1-sum(weights[:END]))/H)
    assert 0 < opt[H] <= lower <= upper < 1
    return lower, upper, {"nodes":nodes, "finite_optimum":str(opt[H]),
                          "witness":witness, "bounds":outward(lower, upper)}


def outward(lo, hi):
    """Round the left endpoint down and the right endpoint up."""
    scale = 10**6
    def fmt(n):
        return f"{n//scale}.{n%scale:06d}"
    pair = [fmt(lo*scale//1), fmt(-((-hi)*scale//1))]
    assert F(pair[0]) <= lo <= hi <= F(pair[1])
    return pair


def crosscheck():
    # Compare small weighted optimizations with full enumeration.
    for h in range(1, 13):
        subsets = [tuple(i for i in range(h) if m >> i & 1) for m in range(1 << h)]
        for w in ([F(1)]*h, [F(1+i*i, 1+(i*7)%5) for i in range(h)]):
            best = max(sum(w[i] for i in a) for a in subsets if free(a))
            assert optimal(w)[0][-1] == best


def check():
    crosscheck()
    r, _, nodes = optimal([F(1)]*H)
    assert r[H] == 20 and END % H == 0
    data = {}
    for t in SCALES:
        assert 8*t <= H
        w = [t/(t+j)/(t+j+1) for j in range(END+1)]
        u = [sum(w[i]*w[n-i] for i in range(n+1)) for n in range(END+1)]
        vlo, vhi, V = enclose(w, r)
        ulo, uhi, U = enclose(u, r)
        gap = outward(1-uhi/vlo, 1-ulo/vhi)
        assert 0 < F(gap[0]) <= F(gap[1]) < 1
        data[str(t)] = {"V":V, "U":U, "G":gap}
    return {"status":"PASS", "horizon":H, "tail_start":END, "nodes_unweighted":nodes,
            "r3":list(map(int,r)), "infinite_enclosures":data}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
