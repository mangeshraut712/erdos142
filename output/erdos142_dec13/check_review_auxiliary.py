"""Exact regression cases for the walk, the projection and the block argument."""
from fractions import Fraction
from itertools import product


def progressions(n, k):
    return [sum(1 << (x+i*d) for i in range(k))
            for d in range(1, n) for x in range(n-(k-1)*d)]


def extremizers(n, k):
    forbidden = progressions(n, k)
    free = [s for s in range(1 << n) if all(s & p != p for p in forbidden)]
    r = max(s.bit_count() for s in free)
    return [s for s in free if s.bit_count() == r]


def projection():
    # n=2, q=1 and delta=1/4 meet the drop and size hypotheses.
    assert extremizers(2, 3) == [3]
    assert extremizers(4, 3)[0].bit_count() == 3
    images = {2*a+b: a for a in (0, 1) for b in (0, 1)}
    triples = [tuple(images[i+j] for j in range(3)) for i in range(2)]
    assert [x+z-2*y for x, y, z in triples] == [1, -1]
    assert all(len(set(t)) == 2 for t in triples)


def values(A):
    """Solve each walk by elimination, then improve the jump choices."""
    moves = {y: [(x, 2*y-x) for x in A if x < y and 2*y-x in A] for y in A}
    index = {y: i for i, y in enumerate(A)}
    policy = {y: options[0] for y, options in moves.items() if options}
    seen = set()
    while True:
        state = tuple(policy.values())
        assert state not in seen
        seen.add(state)
        # 2V(y)-V(x)-V(z)=2 for a moving site, V(y)=0 otherwise.
        rows = [[Fraction(2*(i == j)) for j in range(len(A)+1)] for i in range(len(A))]
        for y, (x, z) in policy.items():
            row = rows[index[y]]
            row[index[x]] = row[index[z]] = Fraction(-1)
            row[-1] = Fraction(2)
        for i, row in enumerate(rows):
            pivot = row[i]
            assert pivot > 0
            rows[i] = [v/pivot for v in row]
            for j, other in enumerate(rows):
                if i != j and other[i]:
                    rows[j] = [v-other[i]*w for v, w in zip(other, rows[i])]
        V = {y: rows[i][-1] for y, i in index.items()}
        for y in policy:
            x, z = max(moves[y], key=lambda t: V[t[0]]+V[t[1]])
            if 2*V[y] < 2+V[x]+V[z]:
                policy[y] = (x, z)
        if tuple(policy.values()) == state:
            return V


def lifetimes():
    assert list(values(range(3)).values()) == [0, 1, 0]
    for mask in range(1, 1 << 9):
        A = [y for y in range(9) if mask >> y & 1]
        V = values(A)
        H = max(V.values())
        f = {y: H-V[y] for y in A}
        for y in A:
            assert 0 <= V[y] <= (y-A[0])*(A[-1]-y)
            if len(A) == A[-1]-A[0]+1:
                assert V[y] == (y-A[0])*(A[-1]-y)
            defects = [f[x]+f[2*y-x]-2*f[y] for x in A if x < y and 2*y-x in V]
            if defects:
                assert min(defects) == 2
            else:
                assert V[y] == 0


def prefixes():
    # Bit zero denotes site 1. Test every choice of the first three blocks.
    for k in range(3, 7):
        best = [extremizers(n, k) for n in range(13)]
        forbidden = progressions(27, k)
        for blocks in product(*(best[n] for n in (1, 3, 9))):
            A = sum(bits << (2*3**j) for j, bits in enumerate(blocks))
            assert all(A & p != p for p in forbidden)
            for m in (1, 3, 9):
                for n in range(3*m-1, min(28, 3*m+12)):
                    count = (A & ((1 << n)-(1 << (2*m)))).bit_count()
                    assert best[n+1-3*m][0].bit_count() <= 4*count


if __name__ == "__main__":
    projection()
    lifetimes()
    prefixes()
    print("Projection, 511 exact walk systems and three-block prefix tests passed")
