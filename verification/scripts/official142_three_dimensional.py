"""Integer upper certificate for the scalar masks in (T25)."""
from fractions import Fraction
import json


SITES = 30
UNIT = 3200
CAP = 3808
assert Fraction(CAP, UNIT) == Fraction(119, 100)


def quarter_weights(k):
    """Weights times 3200 at points closest to the central slice."""
    assert 0 <= k < 4
    base, bonus = [], []
    for i in range(SITES):
        z = min(4*i+k+1, 120-4*i-k)
        assert 0 <= z <= 60
        w = z*z - 3*max(0, z-40)**2
        assert 0 <= w <= CAP
        base.append(w)
        bonus.append(min(4*w, CAP)-w)
    return base, bonus


def survivors(mask):
    """An independent final test of all forbidden triples in a candidate."""
    retained = [i for i in range(SITES) if mask & (1 << i)]
    allowed = 0
    for i in retained:
        if not any(i+j+20 == 2*k for j in retained for k in retained):
            allowed |= 1 << i
    return allowed


def optimize(k):
    base, bonus = quarter_weights(k)
    best, pair, visits = 0, None, 0

    def visit(j, kept, eligible, bound):
        nonlocal best, pair, visits
        if bound <= best:
            return
        visits += 1
        if j < 0:
            pair = kept, eligible & kept
            best = bound
            return

        # Include j. All newly forbidden bonus indices involve j as
        # the midpoint or as the other endpoint. Include p=j as well.
        bit = 1 << j
        extended = kept | bit
        forbidden = 0
        left = extended
        while left:
            p = left.bit_length()-1
            for i in (2*j-p-20, 2*p-j-20):
                if 0 <= i < SITES:
                    forbidden |= 1 << i
            left ^= 1 << p
        loss = 0
        left = eligible & forbidden
        while left:
            i = left.bit_length()-1
            loss += bonus[i]
            left ^= 1 << i
        visit(j-1, extended, eligible & ~forbidden, bound-loss)

        # Exclude j. Its bonus may have been removed by an earlier pair.
        loss = base[j] + (bonus[j] if eligible & bit else 0)
        visit(j-1, kept, eligible & ~bit, bound-loss)

    visit(SITES-1, 0, (1 << SITES)-1, sum(base)+sum(bonus))
    kept, active = pair
    assert active == survivors(kept)
    assert best == sum(base[i] for i in range(SITES) if kept & (1 << i)) + sum(
        bonus[i] for i in range(SITES) if active & (1 << i))
    return best, visits, kept, active


def interval_mask(first, last):
    return sum(1 << i for i in range(first, last+1))


def check():
    results = [optimize(k) for k in range(4)]
    scores = [row[0] for row in results]
    visited = [row[1] for row in results]
    assert scores == [41222, 41192, 41231, 41234]
    assert visited == [45660, 46964, 46650, 46749]
    for k, (_, _, kept, active) in enumerate(results):
        shift = int(k >= 2)
        assert kept == interval_mask(10-shift, 23-shift)
        assert active == interval_mask(17-shift, 23-shift)
    bound = Fraction(sum(scores), 4*10*UNIT)
    assert bound == Fraction(164879, 128000)
    # Small and large gamma branches of the per-coordinate comparison.
    cap = Fraction(119, 100)
    baseline = 4*Fraction(297354, 10**6)
    assert bound**2 < baseline**3 < cap**3
    assert (bound/cap)**2 < cap
    return {"quarter_maxima": scores, "nonpruned_nodes": visited,
            "bound_before_slice_factor": str(bound)}


if __name__ == '__main__':
    print(json.dumps(check(), sort_keys=True))
