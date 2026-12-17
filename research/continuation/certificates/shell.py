"""Exact finite checks for ARITHMETIC_SHELL.tex and the cost lemma.
No numerical Gaussian tail is used as proof of the large-parameter argument.
"""
import itertools, json, math, random
from fractions import Fraction as Q


def digit_test():
    # For every digit cell the split upper bound in the proof works with
    # any decreasing envelope. Test a rational envelope with no rounding.
    nfreq = covered = 0
    slack = Q(1)
    for b in range(2, 9):
        for d in range(1, 5):
            scale = b**d
            for p in (scale+1, 2*scale, 3*scale-1):
                step = 4*b
                top = [Q(b*b, b*b + step*min(j, b-1-j)**2) for j in range(b)]
                bins = [0]*scale
                total = Q(0)
                for k in range(p):
                    bins[(k*scale)//p] += 1
                    j = k
                    product = Q(1)
                    for _ in range(d):
                        a = j*b//p
                        w = Q(p*p, p*p + step*min(j,p-j)**2)
                        assert w <= top[a]
                        product *= top[a]
                        j = (j*b) % p
                        covered += 1
                    total += product
                assert max(bins)*scale <= 2*p
                bound = 2*p*(sum(top)/b)**d
                assert total <= bound
                slack = min(slack, 1 - total/bound)
                nfreq += p
    return {"frequencies": nfreq, "individual_digit_bounds": covered,
            "min_slack": str(slack)}


def ap_test():
    # Integer preimage of a modular filter, offset and cut by a small
    # annulus. Negative test first: there are plenty of integer APs
    # before the modular mask. Every multiplier is tested independently.
    b = 7
    p = 353
    assert all(p % i for i in range(2, math.isqrt(p)+1))
    points = [v for v in itertools.product(range(-3,4), repeat=3)
              if 4 <= sum(x*x for x in v) <= 11]
    codes = [sum(x*b**j for j,x in enumerate(v)) for v in points]
    assert len(set(codes)) == len(codes) and max(codes)-min(codes) < p
    t = {sum(x*3**j for j,x in enumerate(bits))
         for bits in itertools.product(range(2), repeat=5)}
    assert not any((2*y-x)%p in t for x in t for y in t if x != y)
    aps = [(x,y,2*y-x) for x in codes for y in codes if x < y and 2*y-x in codes]
    assert len(aps)>100
    sizes, shifts = [], 0
    for m in range(1,p):
        filt = {x+500 for x in codes if (m*x)%p in t}
        assert not any(2*y-x in filt for x in filt for y in filt if x < y)
        for h in (-2,-1,1,2):
            assert sorted(m*h*j%p for j in range(p)) == list(range(p))
            shifts += 1
        sizes.append(len(filt))
    return {"layers":len(codes), "unmasked_progressions":len(aps),
            "unit_permutations":shifts,"filtered_min":min(sizes),
            "filtered_max":max(sizes), "filtered_progressions":0}


def cost_test():
    rng = random.Random(142)
    total_steps = 0
    for _ in range(400):
        removed = raw = integral = 0
        rank = initial = rng.randint(0,200)
        for _ in range(rng.randrange(0,150)):
            addition = rng.randrange(201)
            new = rng.randrange(rank+addition+1)
            removed += rank + addition - new
            raw += addition
            integral += (rank+addition-new)*5000 - 100*addition
            rank = new
            assert removed == initial+raw-rank
            assert integral == 5000*removed-100*raw
            total_steps += 1
    tested = pairs = 0
    for d in range(1,14):
        for sigma2 in (Q(1,7),Q(1,3),Q(1),Q(7,3)):
            w = d * sigma2
            for s in range(0,6*d):
                vals = [s + 2*w*i for i in range(1,30)]
                for delta in (-w/2,0,w/2,Q(1,9)):
                    b = vals[(s+d)%len(vals)] + delta
                    assert sum(abs(x-b)<w/2 for x in vals) <= 1
                    tested += len(vals)
                    for x,y in zip(vals,vals[1:]):
                        assert y-x == 2*w
                        pairs += 1
    return {"rank_steps":total_steps, "radius_tests":tested, "spacing":pairs}


def tilt_test():
    # Pointwise Gaussian square completion, checked before exponentiation.
    n=0
    for a in range(-9,11):
        for t in (Q(1,10),Q(3,8),Q(1),Q(13,5),Q(1000)):
            for beta in (Q(1,2821),-Q(1,2821)):
                r=1-2*t*beta
                for x in range(-20,21):
                    assert r>0 and (-(x-a)**2/(2*t) + beta*x**2 ==
                          -(x-a/r)**2/(2*(t/r)) + beta*a*a/r)
                    assert beta*a*a/r-beta*a*a == 2*t*beta**2*a*a/r
                    n += 1
    return {"tilt_square_completions":n}


if __name__ == "__main__":
    print(json.dumps(dict(cost=cost_test(), arithmetic=ap_test(),
                          tilt=tilt_test(), digit=digit_test()), sort_keys=True, indent=2))
