"""Exhaust two-copy gluing inequalities and deletion certificates on short intervals."""
from functools import lru_cache
from itertools import combinations
import json


@lru_cache(maxsize=None)
def progression_masks(n, k):
    return tuple(sum(1 << (a + j*d) for j in range(k))
                 for d in range(1, (n-1)//(k-1)+1)
                 for a in range(n-(k-1)*d))


def is_free(mask, edges):
    return all(mask & edge != edge for edge in edges)


@lru_cache(maxsize=None)
def free_sets(n, k):
    edges = progression_masks(n, k)
    return [tuple(x for x in range(n) if (mask >> x) & 1)
            for mask in range(1 << n) if is_free(mask, edges)]


@lru_cache(maxsize=None)
def extremum(n, k):
    edges = progression_masks(n, k)
    for size in range(n, -1, -1):
        for choice in combinations(range(n), size):
            if is_free(bits(choice), edges):
                return size
    raise AssertionError("Empty set must be admissible")


def bits(xs):
    return sum(1 << x for x in xs)


def separated(n, k, e, f, extrema):
    sums = {a+b for a in e for b in f}
    differences = {a-b for a in e for b in f}
    loss_sum = 0
    for t in range(n+1):
        p = n+t
        left = [a for a in e if 2*a-p not in sums]
        right = [b for b in f if 2*b+p not in sums]
        repaired = bits(left) | (bits(right) << p)
        assert is_free(repaired, progression_masks(n+p, k))
        if k == 3 and t == 0:
            joined = bits(e) | (bits(f) << p)
            trace = len(sums & {2*a-p for a in e}) + len(sums & {2*b+p for b in f})
            assert trace == len(e)+len(f)-repaired.bit_count()
            assert (trace == 0) == is_free(joined, progression_masks(2*n, k))
        loss = len(e)+len(f)-repaired.bit_count()
        deficit = max(0, len(e)+len(f)-extrema[2*n]-extrema[t])
        assert loss >= deficit
        loss_sum += loss
        assert loss_sum <= max(len(e),len(f))*len(sums)
        assert (t+1)*deficit <= max(len(e),len(f))*min(len(sums),len(differences))
    return n+1


def overlapping(n, k, e, extrema):
    sums = {a+b for a in e for b in e}
    overlap_total = mark_total = 0
    for p in range(1, n+1):
        left = [a for a in e if 2*a-p not in sums and 2*a-2*p not in sums]
        right = [a for a in e if 2*a+p not in sums and 2*a+2*p not in sums]
        repaired = bits(left) | (bits(right) << p)
        assert is_free(repaired, progression_masks(2*n, k))
        mark_total += 2*len(e)-len(left)-len(right)
        overlap_total += (bits(e) & (bits(e) << p)).bit_count()
    assert overlap_total == len(e)*(len(e)-1)//2
    assert mark_total <= 2*len(e)*len(sums)
    assert n*extrema[2*n] >= 2*n*len(e)-overlap_total-2*len(e)*len(sums)
    return n


def exterior(n, k, e, extrema):
    h = (k+1)//2
    f = tuple(n-1-a for a in e)
    right_extensions = {a+h*d for a in e for d in range(1, n)
                        if a+h*d >= n and all(a+j*d in e for j in range(1,h))}
    total = 0
    for t in range(n+1):
        p = n+t
        first = [a for a in e if p+n-1-a not in right_extensions]
        last = [b for b in f if p+b not in right_extensions]
        repaired = bits(first) | (bits(last) << p)
        assert is_free(repaired, progression_masks(n+p, k))
        lost = 2*len(e)-repaired.bit_count()
        assert lost == 2*sum(p+b in right_extensions for b in f)
        total += lost
        deficit = max(0, 2*len(e)-extrema[2*n]-extrema[t])
        assert (t+1)*deficit <= 2*len(e)*len(right_extensions)
    assert total <= 2*len(e)*len(right_extensions)
    return n+1


def interleavings():
    total = 0
    for k in range(3, 17):
        q = 1 << (k.bit_length()-1)
        if q == k:
            assert extremum(k//2, k) == k//2 and extremum(k, k) == k-1
        for n in range(1, 9):
            for e in free_sets(n, k):
                counts = [sum(x % (q//2) == a for x in e) for a in range(q//2)]
                for a, count in enumerate(counts):
                    if count != min(counts):
                        continue
                    odd = [2*x+1 for x in e if x % (q//2) != a]
                    joined = bits(2*x for x in e) | bits(odd)
                    assert is_free(joined, progression_masks(2*n, k))
                    assert q*joined.bit_count() >= (2*q-2)*len(e)
                    total += 1
    return total


def main():
    checks = {"separated_offsets": 0, "overlapping_offsets": 0, "exterior_offsets": 0,
              "positive_dyadic_deficits": 0, "interleaved_masks": interleavings()}
    for k in (3,4,5):
        extrema = [extremum(n,k) for n in range(13)]
        for n in range(2,7):
            sets = free_sets(n, k)
            for e in sets:
                checks["overlapping_offsets"] += overlapping(n,k,e,extrema)
                checks["exterior_offsets"] += exterior(n,k,e,extrema)
                for f in sets:
                    checks["separated_offsets"] += separated(n,k,e,f,extrema)
                    checks["positive_dyadic_deficits"] += int(len(e)+len(f)>extrema[2*n])
    assert checks["positive_dyadic_deficits"] > 0
    print(json.dumps(checks))


if __name__ == "__main__":
    main()
