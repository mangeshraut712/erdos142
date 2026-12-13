#!/usr/bin/env python3
"""Check size-biased localization using all independent translates of each window."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod


def distance(x, p):
    return min(x % p, (-x) % p)


def mask(xs):
    return sum(1 << x for x in xs)


def members(bits):
    while bits:
        lowest = bits & -bits
        yield lowest.bit_length()-1
        bits -= lowest


def check_case(p, radius, coords):
    # Use integer residuals |host| u to keep both computations exact.
    rank = len(coords)
    full = (1 << p)-1
    parents = [mask(x for x in range(p) if (q*x-first) % p < width)
               for q,first,width in coords]
    host = full
    for parent in parents:
        host &= parent
    occupied = host & mask(x for x in range(p) if (x*x+3*x+4) % 13 < 8)
    nh, na = host.bit_count(), occupied.bit_count()
    assert 0 < na < nh
    residual = [nh*((occupied >> x) & 1)-na*((host >> x) & 1) for x in range(p)]
    counts = [0, 0, 0, 0]
    for slots in combinations(range(4), 3):
        span = max(slots)-min(slots)
        length = span*(radius+1)
        assert p > 6*length
        adjacent = next(i for i in slots if i+1 in slots)
        other = next(i for i in slots if i not in (adjacent,adjacent+1))
        windows = [[mask(x for x in range(p) if (q*x-start) % p < length)
                    for start in range(p)] for q,_,_ in coords]
        collars = [[mask(x for x in range(p) if distance(q*x-edge,p) <= length)
                    for edge in (first,first+width)] for q,first,width in coords]

        # The pair and signed-three-point predictions are evaluated before
        # forming any product-window intersection.
        def weight(h, width):
            return prod(max(0,width-distance(q*h,p)) for q,_,_ in coords)
        pair_weights = [weight(h,length) for h in range(p)]
        pair_mass = Fraction(sum(pair_weights), p*length**rank)
        signed_weighted = sum(weight(h,radius+1) *
                              sum(prod(residual[(x+i*h) % p] for i in slots) for x in range(p))
                              for h in range(p))
        signed_form = Fraction(signed_weighted, p*p*(radius+1)**rank)
        sum_sq = sum_signed = 0
        point_weights = [0]*p
        tiny_sizes = {b: 0 for b in (Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(1))}
        for starts in product(range(p), repeat=rank):
            cell = full
            for family,start in zip(windows, starts):
                cell &= family[start]
            if not cell:
                continue
            xs = list(members(cell))
            n = len(xs)
            sum_sq += n*n
            for x in xs:
                point_weights[x] += n
            for x,y in product(xs, repeat=2):
                z = (x+(other-adjacent)*(y-x)) % p
                if (cell >> z) & 1:
                    sum_signed += residual[x]*residual[y]*residual[z]
            if cell & host and cell & ~host:
                assert any(cell & ~parent and any(not (cell & ~edge) for edge in edges)
                           for parent,edges in zip(parents,collars))
                counts[1] += 1
            if not (cell & ~host):
                for b in tiny_sizes:
                    if n <= b*p*pair_mass:
                        tiny_sizes[b] += n*n
            counts[0] += 1

        assert Fraction(sum_sq,p**rank) == Fraction(length,p)**rank * p*p * pair_mass
        assert Fraction(sum_signed,p**rank) == Fraction(length,p)**rank * p*p * signed_form
        assert Fraction(sum_signed,sum_sq) == signed_form/pair_mass
        assert all(p*wt == sum_sq for wt in point_weights)
        assert p*sum(point_weights[x] for x in members(occupied)) == sum_sq*na
        for b, tiny in tiny_sizes.items():
            assert Fraction(tiny,sum_sq) <= b*Fraction(nh,p)
            counts[2] += (tiny > 0 and b < 1)
        counts[3] += signed_form < 0
    return counts + check_adjacent_pairs(p, radius, coords, host, occupied)


def check_adjacent_pairs(p, radius, coords, host, occupied):
    length = radius+1
    rank = len(coords)
    placements = [(i,j,k) for i in range(3)
                  for j,k in permutations(s for s in range(4) if s not in (i,i+1))]
    weights = [prod(max(0,length-distance(q*h,p)) for q,_,_ in coords) for h in range(p)]
    mass = Fraction(sum(weights),p*length**rank)
    B = [(occupied >> x) & 1 for x in range(p)]
    P = [(host >> x) & 1 for x in range(p)]
    predicted, reference_predictions = [], []
    for i,j,k in placements:
        numerator = sum(weights[h]*B[(x+i*h) % p]*B[(x+(i+1)*h) % p]*
                        B[(x+j*h) % p]*P[(x+k*h) % p] for h in range(p) for x in range(p))
        predicted.append(Fraction(numerator,p*p*length**rank))
        numerator = sum(weights[h]*B[(x+(i+1)*h) % p]*B[(x+j*h) % p]
                        for h in range(p) for x in range(p))
        reference_predictions.append(Fraction(numerator,p*p*length**rank))

    # Compute depth using the distance to the actual coordinate complement.
    deep = host
    windows = []
    for q,first,width in coords:
        windows.append([mask(x for x in range(p) if (q*x-t) % p < length) for t in range(p)])
        if width < p:
            outside = [s for s in range(p) if (s-first) % p >= width]
            deep &= mask(x for x in range(p) if min(distance(q*x-s,p) for s in outside) >= 4*radius+1)

    counts = [0]*len(placements)
    reference = [0]*len(placements)
    law_checks = 0
    sum_sq = deep_pairs = outside_window = exterior_fourth = 0
    for starts in product(range(p),repeat=rank):
        cell = (1 << p)-1
        for family,t in zip(windows,starts):
            cell &= family[t]
        if not cell:
            continue
        xs = list(members(cell))
        sum_sq += len(xs)**2
        occupied_xs = [x for x in xs if B[x]]
        if occupied_xs:
            a_t = Fraction(len(occupied_xs),len(xs))
            for index,(i,j,k) in enumerate(placements):
                theta0 = check_pair_laws(xs,occupied_xs,B,j-i,p)
                reference[index] += len(xs)**2*a_t*theta0
                law_checks += 1
        for x,y in product(xs,repeat=2):
            h = y-x
            for index,(i,j,k) in enumerate(placements):
                z,v = (x+(j-i)*h) % p, (x+(k-i)*h) % p
                if cell & deep:
                    assert P[x] and P[y] and P[z] and P[v]
                    deep_pairs += (x != y)
                if B[x] and B[y] and B[z]:
                    counts[index] += P[v]
                    outside_window += bool(P[v] and not ((cell >> z) & 1))
                    exterior_fourth += 1-P[v]
    assert Fraction(sum_sq,p**rank) == Fraction(length,p)**rank*p*p*mass
    for actual,expected in zip(counts,predicted):
        assert Fraction(actual,sum_sq) == expected/mass
    for actual,expected in zip(reference,reference_predictions):
        assert actual/sum_sq == expected/mass
    return [len(placements),deep_pairs,outside_window,exterior_fourth,law_checks]


def check_pair_laws(xs, occupied, B, j, p):
    n, m = len(xs), len(occupied)
    def image(x,y):
        return ((1-j)*x+j*y) % p
    ref = Counter(image(x,y) for x,y in product(xs,occupied))
    occ = Counter(image(x,y) for x,y in product(occupied,repeat=2))
    assert sum(ref.values()) == n*m and sum(occ.values()) == m*m
    assert occ.keys() <= ref.keys()
    difference = Fraction(0)
    for z,count in ref.items():
        probability = Fraction(count,n*m)
        ratio = Fraction(occ[z],m*m)/probability
        assert 0 <= ratio <= Fraction(n,m)
        difference += probability*(1-ratio)*B[z]
    theta0 = Fraction(sum(B[image(x,y)] for x,y in product(xs,occupied)),n*m)
    theta = Fraction(sum(B[image(x,y)] for x,y in product(occupied,repeat=2)),m*m)
    assert difference == theta0-theta
    return theta0


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    cases = [(47, 1, [(3,38,30)]),
             (101, 4, [(1,82,66),(50,73,64)]),
             (71, 2, [(9,50,49),(-9,20,59)]),
             (43, 1, [(7,35,29),(14,25,34),(7,14,38)])]
    counts = [check_case(*case) for case in cases]
    cells, partials, tiny, negative, adjacent, deep, outside, rejected, laws = map(sum,zip(*counts))
    assert all(x > 0 for x in (cells,partials,tiny,negative))
    print(f'{len(cases)*4} exact size-biased normalizations and signed product-window identities.')
    print(f'{cells} nonempty translated windows, {partials} verified boundary collars.')
    print(f'{tiny} nonvacuous tiny-window bounds with b<1, {negative} negative normalized signed forms.')
    assert all(v > 0 for v in (deep,outside,rejected))
    print(f'{adjacent} exact adjacent-pair completion identities, {deep} off-diagonal deep-window checks.')
    print(f'{outside} valid completions used a third point outside its pair window; {rejected} failed the fourth-slot host test.')
    print(f'{adjacent} exact reference-pair expectations and {laws} conditional convolution law checks.')
