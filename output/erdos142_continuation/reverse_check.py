"""Finite checks for reverse.tex. Python 3.10+, standard library only."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from collections import Counter
import json
import re
import sys

if not __debug__:
    sys.exit("Run with assertions enabled.")


def check_source():
    tex = Path(__file__).with_name('reverse.tex').read_text()
    assert tex.count('{') == tex.count('}') and tex.count('$') % 2 == 0
    assert tex.count(r'\[') == tex.count(r'\]')
    assert Counter(re.findall(r'\\begin\{(\w+)\}', tex)) == Counter(
        re.findall(r'\\end\{(\w+)\}', tex))
    assert list(map(int, re.findall(r'\\tag\{(\d+)\}', tex))) == list(range(1, 14))
    return 13


def circular(d, m):
    return min(d % m, (-d) % m)


def grid_checks():
    # Put m circle sites on an integer grid. Test all admissible widths.
    exact = approximate = large_lift = 0
    for m in range(8, 37, 2):
        half = m // 2
        for gap in range(1, half):
            allowed = [i for i in range(m) if i % half < half - gap]
            for x, y, z in product(allowed, repeat=3):
                defect = circular(x + z - 2*y, m)
                u, v, w = (j % half for j in (x, y, z))
                if not defect and circular(x - z, m) <= gap:
                    assert x // half == z // half
                    assert u + w == 2*v
                    assert 2*(u*u + w*w - 2*v*v) == (x-z)**2
                    exact += 1
                if defect <= 1 and x // half == z // half:
                    assert abs(u + w - 2*v) == defect
                    assert (2*(u*u+w*w-2*v*v) ==
                            (x-z)**2 + (u+w-2*v)*(u+w+2*v))
                    assert u + w + 2*v <= 2*m
                    approximate += 1
                if not defect and x // half != z // half and u + w != 2*v:
                    large_lift += 1
    assert large_lift > 0  # Dropping the common half condition can fail.
    return dict(exact=exact, approximate=approximate, mixed_halves=large_lift)


def tree_checks():
    # Represent every tested form using integer coefficients in units of 1/q.
    # For each support of random leaves below, compare all pairs of coefficients.
    forms = fixed = 0
    for q in (4, 8, 16, 32, 64):
        for p in range(2, q+1):
            for left in range(max(1, p-q//2), min(q//2, p-1)+1):
                rand = list(range(left)) + list(range(q//2, q//2+p-left))
                for height in range(1, q.bit_length()):
                    width = 2**height
                    for a in range(0, q, width):
                        values = {(0 if i < a or i >= a+width else
                                   1 if i < a+width//2 else 2) for i in rand}
                        for j in range(9):
                            weights = (0, (2-j)*(q//width), j*(q//width))
                            coeff = {weights[v] for v in values}
                            if len(coeff) == 1:
                                assert coeff == {0} or (width == q and j == 1)
                                fixed += 1
                            else:
                                assert max(coeff)-min(coeff) >= 1
                            forms += 1
    # Check the entire rectangles of affine parameters via their vertices.
    tested = 0
    for k in range(3, 26):
        eps = Q(1, 100*k*k)
        assert 6*k*k*eps < Q(1, 8)
        for t, h in product((Q(3, 4), Q(1)), (0, Q(1, 8))):
            assert 1 <= 2*(t-h) <= 2*(t+h) <= 5
            for j in range(k):
                assert max(abs(t+(j-1)*h), abs(j*(t-h)), abs(j*(t+h))) <= 2*k
                tested += 1
        for h in (0, Q(1, 4)):
            assert 0 < 1-2*h <= 1+2*h <= 2
            for j in range(k):
                assert max(abs((j-1)*h), abs(-1+j*(1-h)), abs(-1+j*(1+h))) <= 2*k
                tested += 1
    return dict(forms=forms, fixed=fixed, propagation_vertices=tested)


def cluster_checks():
    # Interval second difference ranges are open at both ends.
    # Adjacent and separated labels from several groups probe both cuts.
    def label(i):
        if i < 2:
            return i
        return 3*label(i//2) + i % 2
    intervals = []
    for b in range(4):
        u = Q(1, 8*3**b)
        h = u/(8*3**(4*b+4))
        assert h >= Q(1, 64*3**4*16**(2*b))
        choices = set(range(15)) | {15*16**b-1-i for i in range(15)}
        for a in sorted(choices):
            start = u + h*label(a)
            end = start + h/4
            assert u <= start < end <= 9*u/8 < Q(1, 4)
            intervals.append((start, end))
    # Clear the denominators before exhausting triples.
    den = 256*3**25
    ints = [(int(l*den), int(r*den)) for l, r in intervals]
    assert all((l*den, r*den) == pair for (l,r),pair in zip(intervals,ints))
    assert len(set(ints)) == len(ints)
    for x, y, z in product(ints, repeat=3):
        if x[0] + z[0] < 2*y[1] and x[1] + z[1] > 2*y[0]:
            assert x == y == z
    for n in range(2, 1025):
        j = (n-1).bit_length()
        assert n <= 2**j < 2*n
        assert 2*Q(1, 16*2**j)**2 <= Q(1, 16*n*n)
        assert min(circular(a, n) for a in range(1,n)) == 1
    return dict(intervals=len(ints), triples=len(ints)**3, lengths=1023)


if __name__ == '__main__':
    print(json.dumps(dict(tags=check_source(), grid=grid_checks(),
                          tree=tree_checks(), clusters=cluster_checks()),
                     indent=2, sort_keys=True))
