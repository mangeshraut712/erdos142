"""Check protected completion tips, their phase estimate, and the robust block bound."""

from cmath import exp
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt, pi, prod, sqrt

from verify_low_mean_fourier_20261211 import Coordinate, arguments, tent_numerator
from verify_phase_witness_20261211 import certified_mersenne


def check_large_margins():
    p = certified_mersenne(4253)
    # Write x=p^(1/20), b=x^-9, K=floor(x²/12). The first inequality,
    # after subtracting 22p²b⁴, follows from 96/x⁷+24/x^16+216 < x⁴.
    lower_x = 16
    assert p > lower_x**20
    assert Fraction(96, lower_x**7) + Fraction(24, lower_x**16) + 216 < lower_x**4
    # 100pb⁴+4/p <= 104 p^(-4/5), and p^(-4/5)/t = p^(-31/256).
    assert Fraction(4, 5) - Fraction(27, 40) - Fraction(1, 256) == Fraction(31, 256)
    assert p**31 > 104**256
    # 16 b³p (pb²/6+1)=(8/3)x^-5+16x^-7.
    assert Fraction(8, 3 * lower_x**5) + Fraction(16, lower_x**7) < 1


    # Uniform probabilities on the host and 2p² scalar tests of order 64.
    d = 32
    assert 2 * 2**(2*d) * d**(2*d+1) * 2**d == 2**422
    assert 2 - d*(1-Fraction(9, 10)-Fraction(1, 128)) == -Fraction(19,20)
    assert p**19 > 2**(424*20)
    assert p > 2**(16*256) and 2*Fraction(1, 2**16)/Fraction(7, 10) < Fraction(1,100)
    assert (4*10000*Fraction(1, 2**16)/Fraction(7,10))**2 < Fraction(99,100)**3
    # Exponents in the variable-epsilon variant, with b=p^(-2/5)L^(-gamma).
    assert 2 + d*(-1+Fraction(4,5)) == -Fraction(22,5)
    assert d*4 == 128 and 2 - 5*Fraction(2,5) == 0
    assert 1-Fraction(5,2)*Fraction(2,5) == 0
    assert 1-2*Fraction(2,5) == Fraction(1,5)


def completion_placements(p, host, occupied, radius):
    coords = (Coordinate(0, 1, 0, 3 * p // 4), Coordinate(1, 0, 0, 15 * p // 16))
    assert host == {x for x in range(p) if all(c.contains(x, p) for c in coords)}
    placements = {}
    for x, h in product(range(p), range(1, p)):
        slots = tuple((x + i * h) % p for i in range(4))
        assert not all(v in occupied for v in slots), (p, x, h)
        if not all(v in host for v in slots):
            continue
        weight = prod(tent_numerator(v, radius, p) for v in arguments(coords, x, h))
        if not weight:
            continue
        for j in range(4):
            if all(v in occupied for i, v in enumerate(slots) if i != j):
                placements[x, h, j] = (slots[j], weight)
    return placements


def check_tip_phase_bound(p, host, occupied, placements, directions):
    # K is a convex mixture of the subgroup kernels 1_{cu+tv=0}.
    # Each nonzero (c,t) contributes its uniform Fourier measure on its line.
    # The (0,0) direction, when present, contributes the constant kernel instead.
    tips = Counter()
    for tip, weight in placements.values():
        tips[tip] += weight
    mass = sum(tips.values())
    assert mass and all(tip in host - occupied for tip in tips)
    tip_law = {v: Fraction(weight, mass) for v, weight in tips.items()}
    assert sum(tip_law.values()) == 1

    spectrum = Counter()
    for c, t in directions:
        for j in range(p):
            spectrum[c * j % p, t * j % p] += Fraction(1, p * len(directions))
    assert all(v >= 0 for v in spectrum.values()) and sum(spectrum.values()) == 1
    k0 = spectrum[0, 0]

    def kernel(x, y):
        return Fraction(sum((c * (x*x-y*y) + t * (x-y)) % p == 0
                            for c, t in directions), len(directions))

    def pairing(left, right):
        return sum(q * r * kernel(x, y) for x, q in left.items() for y, r in right.items())

    a = Fraction(len(occupied), len(host))
    uniform_host = {x: Fraction(1, len(host)) for x in host}
    uniform_occupied = {x: Fraction(1, len(occupied)) for x in occupied}
    centered = {x: ((x in occupied) - a) / len(host) for x in host}
    delta = a * (pairing(uniform_occupied, tip_law) - pairing(uniform_host, tip_law))
    collision = pairing(tip_law, tip_law)
    energy = pairing(centered, centered)
    assert sum(centered.values()) == 0 and delta == pairing(centered, tip_law)
    # The weighted sum of squared nonconstant phase biases is exactly energy.
    assert collision >= k0 and energy >= 0 and delta**2 <= energy * (collision - k0)

    # Independently expand every actual phase bias. Check the maximum-frequency
    # statement directly, including the zero coefficient's removal from both factors.
    roots = [exp(2j*pi*i/p) for i in range(p)]
    def phase(law, c, t):
        return sum(float(weight) * roots[(c*x*x + t*x) % p] for x, weight in law.items())

    frequencies = list(product(range(p), repeat=2))
    squares = {ct: abs(phase(centered, *ct))**2 for ct in frequencies}
    # The parabola pair-sum law gives the fourth moment by exact arithmetic.
    pair_sums = Counter()
    for x, px in tip_law.items():
        for y, py in tip_law.items():
            pair_sums[(x+y) % p, (x*x+y*y) % p] += px*py
    tip_collision = sum(py**2 for py in tip_law.values())
    energy_four = 2*tip_collision**2 - sum(py**4 for py in tip_law.values())
    assert sum(mass**2 for mass in pair_sums.values()) == energy_four
    vhat = {ct: phase(tip_law, *ct) for ct in frequencies}
    assert abs(sum(abs(value)**4 for value in vhat.values())/p**2-float(energy_four)) < 1e-12
    for curvature in range(p):
        pairing_line = sum(phase(centered, curvature, t)*vhat[curvature, t].conjugate() for t in range(p))
        assert abs(pairing_line + float(p*a/len(host))) < 1e-11
    for theta in (Fraction(2, 5), Fraction(3, 4)):
        covered = [ct for ct in frequencies if abs(vhat[ct]) >= float(theta)]
        assert len(covered)*theta**4 <= p**2*2*tip_collision**2
        captured = sum(sqrt(squares[ct])*abs(vhat[ct]) for ct in covered)
        assert captured <= float(4*a*(1-a)*p**2*tip_collision**2/theta**3) + 1e-10
    supported = [ct for ct, w in spectrum.items() if ct != (0, 0) and w]
    max_squared = max((squares[ct] for ct in supported), default=0)
    assert abs(sum(float(w) * squares[ct] for ct, w in spectrum.items()) - float(energy)) < 1e-12
    assert abs(sum(float(w) * abs(phase(tip_law, *ct))**2 for ct, w in spectrum.items())
               - float(collision)) < 1e-12
    assert float(delta**2) <= max_squared * float((1-k0) * (collision-k0)) + 1e-12
    # Optimize over real even nonnegative Fourier weights and verify an
    # extremizing cosine by direct physical-space pairings.
    values = {ct: (phase(centered, *ct), phase(tip_law, *ct)) for ct in frequencies
              if ct != (0, 0)}
    ratios = {ct: abs((b*y.conjugate()).real)/abs(y) for ct, (b,y) in values.items()
              if abs(y) > 1e-10}
    best = max(ratios, key=ratios.get)
    if collision > k0:
        mixture_bound = abs(float(delta))/sqrt(float((1-k0)*(collision-k0)))
        assert mixture_bound <= ratios[best]+1e-10
    c, t = best
    def cosine(x, y):
        return (1+roots[(c*(x*x-y*y)+t*(x-y)) % p].real)/2
    numerator = sum(float(mass*weight)*cosine(x,y) for x,mass in centered.items()
                    for y,weight in tip_law.items())
    col = sum(float(v*z)*cosine(x,y) for x,v in tip_law.items() for y,z in tip_law.items())
    assert abs(abs(numerator)/sqrt(0.5*(col-0.5))-ratios[best]) < 1e-10
    return delta != 0


def check_matching(p, host, occupied, edges, tips, mu, linear=False):
    # Edge weights have normalization F/p, so the total is n*m.
    total = sum(weight for _,weight in edges)
    assert total == sum(tips.values()) and total > 0
    col = sum(q*q for q in tips.values())/total**2
    for order in (edges, list(reversed(edges)), sorted(edges, key=lambda x: x[1], reverse=True)):
        used = set()
        for vertices,_ in order:
            if used.isdisjoint(vertices):
                used.update(vertices)
        assert all(not used.isdisjoint(vertices) for vertices,_ in edges)
        t = len(used)//4
        if linear:
            assert total <= 16*mu*t
        else:
            assert p*max(0,total-4-16*mu*t)**2 <= (16*t)**2
    for j in range(1,len(tips)+1):
        largest = sum(sorted(tips.values(), reverse=True)[:j])
        if linear:
            assert largest <= 4*mu*j
        else:
            assert p*max(0,largest-4-4*mu*j)**2 <= (4*j)**2
    assert max(tips.values()) <= 4*Fraction(len(occupied),p)
    if linear:
        assert col <= 4*mu/total
    else:
        excess = max(0,col*total**2 - 4*mu*total - 16*Fraction(len(occupied),p))
        assert p*excess**2 <= (4*total)**2
    for c,z in ((0,1), (1,0), (3,4)):
        projected = Counter()
        for tip,q in tips.items():
            projected[(c*tip*tip+z*tip) % p] += q
        degree = 2 if c else 1
        assert sum(q*q for q in projected.values())/total**2 <= degree*col
    return col


def check_linear_high_mean_matching():
    # Five base-five digits in {0,1,2} force any ordinary four-progression
    # to be constant by reducing its two second differences digit by digit.
    p, radius = 4001, 2
    assert all(p % k for k in range(2,isqrt(p)+1))
    A = {sum(y*5**i for i,y in enumerate(digits)) for digits in product(range(3),repeat=5)}
    assert 2*max(A)<p and len(A) == 243
    # Independently rule out every cyclic four-progression using its first pair.
    assert all((2*y-x) % p not in A or (3*y-2*x) % p not in A for x in A for y in A if x!=y)
    tips = Counter()
    edges = []
    for x in range(p):
        for h in (-2,-1,1,2):
            slots = frozenset((x+i*h) % p for i in range(4))
            missing = slots-A
            if len(missing)==1:
                weight = Fraction(radius+1-abs(h),p*(radius+1))
                tips[next(iter(missing))] += weight
                edges.append((slots,weight))
    a, mu = Fraction(len(A),p), Fraction(radius+1,p)
    total = sum(tips.values())
    assert total > 2*a**3*p*mu
    col = check_matching(p,range(p),A,edges,tips,mu,linear=True)
    assert total/(16*mu)>2 and col <= 4*mu/total < Fraction(1,8)
    return len(edges)


def check_mixed_tips():
    cases = active = 0
    for p in (17, 31):
        host = {x for x in range(3*p//4) if x*x % p < 15*p//16}
        seeds = {0, 1, 2}
        # The explicitly imposed test radius is independent of the asymptotic H.
        radius = 8
        protected = completion_placements(p, host, seeds, radius)
        assert protected == {(0, 1, 3): (3, 576), (3, p-1, 0): (3, 192)}
        assert sum(weight for _, weight in protected.values()) > (radius+1)**3
        assert not completion_placements(p, host, seeds - {1}, radius)
        for occupied in (seeds, host & {0, 1, 2, 5, 6, 7}, host & {0, 1, 2, 6, 7, 8}):
            placements = completion_placements(p, host, occupied, radius)
            if occupied != seeds:
                assert len({tip for tip, _ in placements.values()}) >= 2
            edges = []
            tips = Counter()
            for (x,h,_), (tip,numerator) in placements.items():
                weight = Fraction(numerator,p*(radius+1)**3)
                tips[tip] += weight
                edges.append((frozenset((x+i*h) % p for i in range(4)),weight))
            check_matching(p,host,occupied,edges,tips,Fraction(radius+1,p)**3)
            for directions in (((0, 0),), ((0, 1),), ((1, 0), (0, 1), (1, 1)),
                               ((0, 0), (1, 0), (1, 0), (1, -1))):
                active += check_tip_phase_bound(p, host, occupied, placements, directions)
                cases += 1
    assert active > 0
    return cases, active


def check_robust_blocks():
    # Reuse the positive full-linear-host instance, with A=Omega. Linearity
    # makes the endpoint uniform for each fixed step; any |Z| points can be removed.
    p, m = 2**31 - 1, 3
    h = p // 6
    d = h // (8*m*m)
    mu = Fraction(d + 1, p)
    boundary = Fraction(4*m*(2*m-1)*d, p)
    one_vertex = Fraction(1, p)
    choices = (0, 1, p//16, p//4, p//2, p)
    positive = 0
    for size in choices:
        z = Fraction(size, p)
        surviving = (1-z) * Fraction(h, p)
        # k=1, J=1, and r_3(3)=2. The right side decreases with sigma.
        def rhs(sigma):
            lower = (1-boundary) * max(0, mu-sigma-one_vertex)
            upper = mu + sigma + one_vertex
            return m * lower - 2 * upper - (z * (mu + sigma) + one_vertex)

        upper_sigma = Fraction(1, isqrt(p))
        assert rhs(upper_sigma) <= rhs(0) <= 2 * surviving
        # Narrow lost-tip mass can also be computed exactly in this example.
        assert z * (mu-one_vertex) <= z*mu + one_vertex
        positive += rhs(upper_sigma) > 0
    assert positive == len(choices) - 1
    return len(choices), positive


def check_local_neighbour_degrees():
    # Integer tent numerators have a common denominator, which cancels in
    # both the neighbour averages and the counting bounds below.
    cases = gain_cases = 0
    for p, directions, radius in [(41, (1,), 10), (73, (1, 2), 20)]:
        def distance(x):
            return min(x % p, (-x) % p)

        weights = [prod(max(0, radius+1-distance(d*h)) for d in directions)
                   for h in range(p)]
        mass = sum(weights)
        small_box = [s for s in range(p) if all(distance(d*s) <= 2 for d in directions)]
        assert len(small_box) > 1
        shift_error = max(sum(abs(weights[h]-weights[(h-s) % p]) for h in range(p))
                          for s in small_box)
        for size in (p, 4*p//5):
            host = set(range(size))
            for seeds in ({0, 1, 2}, {2, 3, 4, 17, 18, 19}):
                assert seeds <= host
                holes, occupied_degrees, edges = Counter(), Counter(), []
                for x, h in product(range(p), range(1, p)):
                    row = {(x+j*h) % p for j in range(4)}
                    assert len(row-seeds) > 0
                    if weights[h] and row <= host and len(row-seeds) == 1:
                        holes[next(iter(row-seeds))] += weights[h]
                        for v in row & seeds:
                            occupied_degrees[v] += weights[h]
                        edges.append(row)
                total = sum(holes.values())
                assert total > 0 and sum(occupied_degrees.values()) == 3*total

                best = 0
                for d in (1, 2, 3):
                    direct = [sum(weight for h, weight in enumerate(weights)
                                  if (v+d*h) % p in seeds) for v in range(p)]
                    best = max(best, max(direct))
                    local_sizes = [sum((v+d*s) % p in seeds for s in small_box)
                                   for v in range(p)]
                    for v, value in enumerate(direct):
                        smoothed = sum(weight*local_sizes[(v+d*h) % p]
                                       for h, weight in enumerate(weights))
                        assert abs(smoothed-len(small_box)*value) <= len(small_box)*shift_error
                    assert Fraction(max(direct)-shift_error, mass) <= Fraction(max(local_sizes), len(small_box))
                    if Fraction(max(direct)-shift_error, mass) > Fraction(len(seeds), size):
                        gain_cases += 1
                assert max(holes.values()) <= 4*best
                assert max(occupied_degrees.values()) <= 6*best
                assert sum(q*q for q in holes.values()) <= total*4*best
                for ordered_edges in (edges, reversed(edges)):
                    covered = set()
                    for edge in ordered_edges:
                        if covered.isdisjoint(edge):
                            covered.update(edge)
                    assert all(covered & edge for edge in edges)
                    assert total <= (4*len(covered-seeds)+6*len(covered & seeds))*best
                    assert total <= 22*(len(covered)//4)*best
                cases += 1
    assert gain_cases > 0
    return cases, gain_cases


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check_large_margins()
    cases, active = check_mixed_tips()
    edges = check_linear_high_mean_matching()
    block_cases, positive = check_robust_blocks()
    print("All three large-prime margins and both protected-tip orientations passed.")
    print(f"{cases} actual tip-law tests passed ({active} with nonzero mean difference).")
    print(f"Matching, collision and support bounds passed on 6 mixed cases and {edges} linear completions.")
    print(f"{block_cases} robust block bounds passed ({positive} certified strictly positive).")
    cases, gains = check_local_neighbour_degrees()
    print(f"{cases} local neighbour and matching cases passed, including {gains} dilations certifying gains.")
