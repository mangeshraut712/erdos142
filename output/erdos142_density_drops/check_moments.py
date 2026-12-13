"""Finite-support tests for the weighted identities (21) through (25).

Free subsets of [0,H) are extended by zero. Their translated suffixes,
reflections and intersections remain available in this finite model. The
maximum here is V_H, which need not equal the infinite optimum V.
"""
from fractions import Fraction as F
import json
import sys

if not __debug__:
    sys.exit("Assertions must be enabled. Run without -O.")


def family(h):
    """Generate each free subset once by extending in increasing order."""
    def extend(a, start):
        yield a
        for x in range(start, h):
            if all(2*y-x not in a for y in a):
                yield from extend(a+(x,), x+1)

    sets = list(extend((), 0))
    # Recover r_3(m) separately for every m and check every triple directly.
    r = [0]*(h+1)
    for a in sets:
        assert all((x+y) % 2 or (x+y)//2 not in a for x in a for y in a if x < y)
        for m in range(1, h+1):
            r[m] = max(r[m], sum(x < m for x in a))
    return sets, r


def kernel(t, h):
    v = [t/(t+j) for j in range(h+2)]
    w = [t/((t+j)*(t+j+1)) for j in range(h+1)]
    assert all(w[j] == v[j]-v[j+1] for j in range(h+1))
    return v, w


def shift_weights(w, v, h):
    # Recover R by direct division, then test the positivity proof separately.
    R, S = [], []
    for n in range(h+1):
        derivative = w[n]*(1-v[n]-v[n+1])
        R.append((derivative-sum(R[i]*w[n-i] for i in range(n)))/w[0])
        S.append(sum(w[i]*w[n-i] for i in range(n+1))/w[n])
        if n == 0:
            assert R[0] == -v[1]
            continue
        d = w[n]/w[n-1]
        delta = v[n-1]-v[n+1]
        assert S[n]-S[n-1] <= w[n//2]*w[(n+1)//2]/w[n] <= 8*delta
        penalty = [w[n-1-i]*(d-w[n-i]/w[n-1-i]) for i in range(1, n)]
        assert all(z >= 0 for z in penalty)
        assert R[n]*w[0] == w[n]*delta + sum(R[i]*z for i,z in enumerate(penalty,1))
        assert w[n]*(S[n]-S[n-1]) == w[n]*w[0]-sum(
            w[i]*z for i,z in enumerate(penalty,1))
        assert R[n] >= w[n]/8
    assert sum(R) <= 0
    return R, [w[n]*S[n] for n in range(h+1)]


def test_scale(h, sets, r, t, counts):
    v, w = kernel(t, h)
    _, half = kernel(t/2, h)
    R, ww = shift_weights(w, v, h)
    scores = [sum((w[j] for j in a), F(0)) for a in sets]
    best = max(scores)
    previous = max(sum((half[j] for j in a), F(0)) for a in sets)
    second = max(sum((ww[j] for j in a), F(0)) for a in sets)
    gap = 1-second/best
    assert 0 <= gap <= 32*(previous/best-1)
    assert previous >= best > 0
    Q = [half[j]/w[j] for j in range(h+1)]
    assert Q[0] <= 2
    for j in range(1, h+1):
        assert Q[j-1]-Q[j] >= (v[j-1]-v[j+1])/4

    # Rational upper bound via the finite harmonic sum of (26).
    beta, drop = {}, {}
    for n in range(1, h+1):
        beta[n] = t * sum(F(1, i) for i in range(n//2+1, n+1)) / ((n+1)//2)
        assert best/(1+n/t) <= F(r[n], n) <= (1+beta[n])*best
        if 2*n <= h:
            drop[n] = 1-F(r[2*n], 2*r[n])
    for a, score in zip(sets, scores):
        chosen = set(a)
        loss = 1-score/best
        B = [F(0)]*(h+1)
        tail = F(0)
        for j in range(h, -1, -1):
            if j in chosen:
                tail += w[j]/best
            B[j] = v[j]-tail
        assert B[0] == loss and min(B) >= 0
        # The infinite remainder from j=H onwards telescopes exactly.
        moment = v[h-1]*v[h] + sum((v[j-1]-v[j+1])*B[j] for j in range(1, h))
        assert moment == v[1]*loss + sum(w[j]*(v[j]+v[j+1]-1)/best for j in a)
        # For i >= H all translated losses b_i equal one. Use the exact
        # tails of R and w, since the total positive R mass is v[1].
        b = [1-sum((w[j-i] for j in a if j>=i), F(0))/best for i in range(h+1)]
        assert min(b) >= 0 and b[0] == loss and b[h] == 1
        assert moment == sum(R[i]*b[i] for i in range(1,h))-sum(R[:h])
        two = 1-sum((ww[j] for j in a), F(0))/best
        assert two == sum(w[i]*b[i] for i in range(h))+v[h]
        assert gap <= two <= w[0]*loss+8*moment
        half_score = sum((half[j] for j in a), F(0))
        # The infinite remainder in the comparison with Q is obtained via
        # sum_{j>=H} (Q_{j-1}-Q_j)v_j = Q_{H-1}v_H - (t/2)/(t/2+H).
        remainder = Q[h-1]*v[h]-t/(t+2*h)
        compare = remainder + sum((Q[j-1]-Q[j])*B[j] for j in range(1, h))
        assert 0 <= moment/4 <= compare == half_score/best-1+Q[0]*loss
        assert compare <= previous/best-1+2*loss
        if score:
            mean = sum(w[j]*v[j] for j in a)/score
            assert 0 <= (1-loss)*(2*mean-1)+v[1]*loss-moment <= 1/(t+1)
        counts["set_scale_pairs"] += 1
        boundary_free = (t+1)*loss
        occupied = 0
        for m in range(1, h+1):
            occupied += (m-1 in chosen)
            diff = m-occupied/best
            if m > 1:
                boundary_free += 2*(t+m-1)*B[m-1]/t
            error = (t+1)*loss+(t+m)**3*moment/t**2
            assert diff == boundary_free-B[m]/w[m-1]
            assert diff <= error
            counts["interval_comparisons"] += 1
            if m % 2 == 0:
                n = m//2
                assert drop[n] <= beta[n]+error/m
                assert sum(b[1:m+1]) >= m-r[m]/best
                assert drop[n] <= beta[n]+8*moment/(m*w[m])
                assert drop[n] <= beta[n]+gap/(m*w[m])
                if 4*t <= drop[n]*n:
                    assert moment >= drop[n]*t/(64*n)
                    assert gap >= drop[n]*t/(8*n)
                    counts["uniform_bias_comparisons"] += 1
                counts["doubling_comparisons"] += 1
                if 8*t <= drop[n]*n and 4*loss <= drop[n]:
                    assert moment >= drop[n]*t**2/(27*n**2)
                    counts["forced_bias_comparisons"] += 1


def check():
    counts = dict.fromkeys(("set_scale_pairs", "interval_comparisons",
                           "doubling_comparisons", "forced_bias_comparisons", "uniform_bias_comparisons"), 0)
    scales = [F(1,128), F(1,24), F(1,4), F(1), F(7,3), F(10)]
    horizons = {}
    for h in (6, 9, 12, 15):
        sets, r = family(h)
        horizons[h] = {"free_sets":len(sets), "r3":r}
        for t in scales:
            test_scale(h, sets, r, t, counts)
    assert counts["forced_bias_comparisons"] > 0
    return {"status":"PASS", "horizons":horizons, "t":list(map(str,scales)), **counts}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
