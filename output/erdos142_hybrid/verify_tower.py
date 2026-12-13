"""Exact step-function certificate. Python 3 + NumPy."""
import json
import sys
from fractions import Fraction as Q
import numpy as np

if not __debug__:
    sys.exit('Assertions must be enabled.')
N = 400000
RATE = Q(560515, 1000000)
SEED = 10**10
STEPS = 60
# In thousandths on the circle of length 4.
CUTS = ((495, 1450), (550, 1378), (676, 1163))
NODES = ((500, 150), (560, 75), (640, 0))


def ceiling(x, den):
    return -((-x)//den)


def cells(start, stop):
    lo = np.maximum(start, 0)
    hi = np.maximum(stop, lo)
    assert np.all(hi <= 3*N)
    return lo, hi


def build(b, m, final):
    assert 0 < b < 1000 and m > 0 and b+m < 2000
    i = np.arange(N, dtype=np.int64)
    low = b*N + m*i
    high = low+m
    left_num = high-1000*N
    left = ceiling(left_num, 1000)
    if final:
        assert 2*b+m > 2000
        for (a,z),(c,v) in zip(NODES,NODES[1:]):
            assert a < c and z >= v
            use = (1000*i >= a*N) & (1000*i < c*N)
            trim = z*(c*N-1000*i[use]) + v*(1000*i[use]-a*N)
            left[use] = ceiling(left_num[use]*(c-a)+trim, 1000*(c-a))
    lo, hi = cells(left, np.minimum(N, low//1000))
    free = np.maximum(0, low//1000-N)
    j = np.arange(N+1, 3*N+1, dtype=np.int64)
    start = np.maximum(0, ceiling(b*N + m*(j-2*N), 1000))
    assert np.all(start <= 3*N)
    if final:
        r = i[:N//2]+1
        top = np.full(N//2, N, dtype=np.int64)
        for y,z in NODES:
            # N*(U(left)-1) + N*(y/1000 - right + 2*right*z/1000)/(y/1000+right)
            den = y*N+1000*r
            num = (low[:N//2]-1000*N)*den + 1000*N*(y*N+(2*z-1000)*r)
            top = np.minimum(top,num//(1000*den))
        notch = cells(ceiling(left_num[:N//2],1000), top)
    else:
        notch = None
    return lo, hi, free, start, notch


def floor_rate(v, q):
    if isinstance(v, int):
        return (v*RATE.denominator)//(q*RATE.numerator)
    den = q*RATE.numerator
    assert den*RATE.denominator < 2**63
    a, b = np.divmod(v, den)
    return a*RATE.denominator + (b*RATE.denominator)//den


def prefix(x):
    return np.r_[np.int64(0), x.cumsum(dtype=np.int64)]


def compute(ps, mass, plan):
    lo, hi, free, start, notch = plan
    low = 2*((ps[hi]-ps[lo]) + free*mass)
    high = ps[-1]-ps[start]
    if notch is None:
        return floor_rate(np.concatenate([low,high]), 4*N)
    bottom, top = notch
    extra = ps[top]-ps[bottom]
    # First sum in chunks that cannot overflow, then use Python integers.
    def total(v):
        return sum(map(int, v.reshape(-1,32).sum(axis=1,dtype=np.int64)))
    return floor_rate(total(low)+total(high)+total(extra), 16*N*N)


def advance(state, plans):
    x,z,r = state
    mass = floor_rate(r,1)
    assert min(x.min(), z.min(), r, mass) > 0
    assert max(x.max(), z.max(), r, mass) < 5*SEED
    px, pz = prefix(x), prefix(z)
    return compute(px,mass,plans[0]), compute(px,mass,plans[1]), compute(pz,mass,plans[2])


def check():
    assert N == 400000 and RATE > Q(1,2)
    assert 32*4*N*5*SEED < 2**63
    # The largest sum of absolute numerator terms in build() is bounded by
    # (1000*1140+1000*1140)*N**2. The denominator is at most 1140000*N.
    assert 2*1140000*N**2 < 2**63
    plans = [build(b,m,j==2) for j,(b,m) in enumerate(CUTS)]
    x = np.full(3*N, SEED, dtype=np.int64)
    state = x,x,SEED
    for _ in range(STEPS):
        state = advance(state, plans)
    new = advance(state, plans)
    def stats(x):
        return [int(x.min()),int(x.max()),int(x.sum())]
    diffs = [int(np.min(y-x)) for y,x in zip(new,state)]
    assert all(d>0 for d in diffs), diffs
    return dict(status='PASS', lambda_fraction=str(RATE), cells_per_unit=N, steps=STEPS,
                seed=SEED, cuts_per_thousand=CUTS, nodes_per_thousand=NODES,
                X_min_max_sum=stats(state[0]), Z_min_max_sum=stats(state[1]),
                R=state[2], minimum_surpluses=diffs)


if __name__ == '__main__':
    print(json.dumps(check(),indent=2,sort_keys=True))
