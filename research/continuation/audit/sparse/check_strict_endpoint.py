"""Exact finite tests for the strict endpoint growth argument."""
from fractions import Fraction
from json import dumps


def Q(n, j):
    a, b = 0, 1
    for _ in range(j):
        a, b = b, (n+2)*b-a
    return a, b


checks = {'strict': 0, 'plateau': 0, 'crossings': 0, 'integer_witnesses': []}
for n in range(1, 18):
    for j in range(1, 50):
        p, q = Q(n, j)
        assert p > 0 and (n+1)*p < q
        assert p*p-(n+2)*p*q+q*q == 1
        assert (n+2)*p-q in range(p)
        assert (n+1)*p < q <= (n+2)*p
        checks['strict'] += 1
    for b in range(2, 16):
        for a in range(1, b):
            s = (n+1)*b+a
            for u in range(a+1, b):
                delta = min(Fraction(b-u, 3), Fraction(u-a, n+1))
                assert delta > 0
                assert u + delta < b-delta
                assert s-b-u < n*(b-delta)
                assert u + delta + (b-delta) + s-b-u == s
                checks['plateau'] += 1
    for gap in range(1, 14):
        # It suffices to test the largest lengths on both sides.
        T = set(range(gap)) | set(range(2*gap, 2*gap+n*gap))
        for x in range(gap):
            for d in range(1, gap+1+(n+2)*gap//(n+1)):
                if x + (n+1)*d >= gap:
                    assert not all(x + j*d in T for j in range(n+2))
                    checks['crossings'] += 1
    if n <= 9:
        for t in range(6, 200):
            m = t*t
            z = (n+1)**(t+4)
            q = (2*z)**t
            p, w = Q(n, m)
            if 2*q <= w:
                assert z**t > ((n+1)**m)*(1+t*(z-1)**2)
                assert w*w + p*p-(n+2)*p*w == 1
                assert (n+1)*p < w
                checks['integer_witnesses'].append(
                    dict(k=n+2, t=t, m=m, q_bits=q.bit_length(),
                         denominator_bits=w.bit_length()))
                break
        else:
            raise AssertionError(n)
print(dumps(checks, indent=2, sort_keys=True))
