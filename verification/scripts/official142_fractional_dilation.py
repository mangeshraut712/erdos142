"""Exact finite tests for the fractional dilation argument (D129)-(D134)."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd
import json

from official142_overlap_windows import free, matching, profile


@lru_cache(None)
def words(k):
    """Enumerate nonconstant floor increments by exact interval elimination."""
    out = set()
    for bits in product(range(2), repeat=k-1):
        if min(bits) == max(bits):
            continue
        y = [sum(bits[:i]) for i in range(k)]
        lower, upper = Fraction(0), Fraction(1)
        for j in range(1, k):
            for i in range(j):
                lower = max(lower, Fraction(y[j]-y[i]-1, j-i))
                upper = min(upper, Fraction(y[j]-y[i]+1, j-i))
        if lower < upper:
            beta = (lower + upper)/2
            phase = max(y[i]-i*beta for i in range(k))
            assert 0 <= phase < 1
            assert [int(i*beta+phase) for i in range(k)] == y
            out.add(tuple(y))
    return out


def admissible_masks(n, k, q):
    masks = set()
    for y in words(k):
        for start in range(n):
            for step in range(1-n, n):
                seq = [start + i*step + q*y[i] for i in range(k)]
                if 0 <= min(seq) and max(seq) < n:
                    assert any(abs(a-2*b+c) == q for a,b,c in
                               zip(seq,seq[1:],seq[2:]))
                    masks.add(sum(1 << a for a in set(seq)))
    return masks


def comparisons(counters):
    for k in range(3, 6):
        r = profile(14, k)
        for n in range(1, 8):
            for q in range(1, n+2):
                h = n-1+q
                masks = admissible_masks(n,k,q)
                for mask in range(1, 1 << n):
                    if not free(mask,n,k):
                        continue
                    hits, used = matching(m for m in masks if m & mask == m)
                    size = (mask & ~used).bit_count()
                    assert size >= mask.bit_count()-k*hits
                    for length in range(1, 15):
                        z, rem = divmod(length,h)
                        interpolated = (h-rem)*r[z]
                        if rem:
                            interpolated += rem*r[z+1]
                        assert r[length]*h >= size*interpolated
                        if length <= (k-1)*n:
                            assert interpolated == length
                        counters['dilation_bounds'] += 1
                    counters['positive_matchings'] += int(hits > 0)


def fibers(counters):
    # With h=n-1+q, breakpoints of every endpoint in t are multiples
    # of 1/h. Integrating on the open cells is exact.
    for n in (3, 5, 7):
        for q in range(1, 8):
            h = n-1+q
            for c in range(1,q+1):
                if gcd(c,q) != 1:
                    continue
                for length in (n-1,n,n+1,2*n,3*n+1):
                    sums = [0]*n
                    for j in range(q*h):
                        start = j//h+1
                        sources = {}
                        for a in range(n):
                            lo = (length*a+j)//h+1
                            first = lo+(c*a-lo)%q
                            bound = (length*(a+q)+j)//h+1
                            sites = range(first,bound,q)
                            assert len(sites) in (length//h, (length+h-1)//h)
                            sums[a] += len(sites)
                            for x in sites:
                                assert start <= x < start+length and x not in sources
                                sources[x] = a
                        counters['phase_cells'] += 1
                        for x in sources:
                            for d in range(1,(start+length-1-x)//2+1):
                                seq = [sources[x]]
                                for i in range(1,5):
                                    if x+i*d not in sources:
                                        break
                                    seq.append(sources[x+i*d])
                                    if i < 2:
                                        continue
                                    steps = [v-u for u,v in zip(seq,seq[1:])]
                                    counters['lifted_progressions'] += 1
                                    if max(steps) == min(steps):
                                        continue
                                    low = min(steps)
                                    assert max(steps)-low == q
                                    assert all((v-seq[0]-t*low)%q == 0
                                               for t,v in enumerate(seq))
                                    y = tuple((v-seq[0]-t*low)//q for t,v in enumerate(seq))
                                    assert y in words(len(seq))
                                    counters['nonconstant_steps'] += 1
                                    if len(set(seq)) < len(seq):
                                        assert any(abs(v)*b == a*q for v in steps
                                                   for b in range(1,len(seq))
                                                   for a in range(1,b+1))
                                        counters['repeated_sources'] += 1
                    assert sums == [length*q]*n
                    counters['integrated_fibers'] += n


def main():
    if not __debug__:
        raise RuntimeError("Run without optimization")
    counters = Counter()
    comparisons(counters)
    fibers(counters)
    assert counters['positive_matchings'] and counters['repeated_sources']
    print(json.dumps(counters,sort_keys=True))


if __name__ == '__main__':
    main()
