"""Finite lattice, Fourier-moment and conic checks for the quadratic digit sections."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, pi, sqrt
import json


def convolution(left, right):
    out = Counter()
    for (x, y), a in left.items():
        for (u, v), b in right.items():
            out[x+u, y+v] += a*b
    return out


def signed_digit_law(m, signs):
    law = {(0, 0): 1}
    for sign in signs:
        step = {(sign*x, sign*x*x): 1 for x in range(m)}
        law = convolution(law, step)
    return law


def moment_checks():
    checked = 0
    for m in range(3, 10):
        triples = signed_digit_law(m, (1, 1, 1))
        pair_count = sum(n*n for n in triples.values())
        directions = 0
        for h1, h2 in product(range(1-m, m), repeat=2):
            h3 = -h1-h2
            if abs(h3) >= m:
                continue
            for x in range(max(0, -h1), min(m, m-h1)):
                for y in range(max(0, -h2), min(m, m-h2)):
                    for z in range(max(0, -h3), min(m, m-h3)):
                        directions += (2*(x*h1+y*h2+z*h3) + h1*h1+h2*h2+h3*h3 == 0)
        assert directions == pair_count
        for signs in ((1, -1, 1, -1), (1, 1, 1, 1)):
            law = signed_digit_law(m, signs)
            assert all((y-x) % 2 == 0 for x,y in law)
            assert sum(law.values()) == m**len(signs)
            for p, q in [(3, 1), (2, 1), (5, 3), (3, 2), (-3, 5), (m*m+1, 7)]:
                b = Fraction(p, q)
                p, q = b.numerator, b.denominator
                row_spacing = q if p % 2 == q % 2 else 2*q
                lines = {}
                for (s, u), count in law.items():
                    lines.setdefault(q*u-p*s, []).append((s, count))
                for points in lines.values():
                    start = points[0][0]
                    assert all((s-start) % row_spacing == 0 for s, _ in points)
                # Compare the scalar projection with direct one-dimensional summation.
                direct = Counter({0:1})
                for sign in signs:
                    values = [sign*(q*x*x-p*x) for x in range(m)]
                    updated = Counter()
                    for t,n in direct.items():
                        for step in values:
                            updated[t+step] += n
                    direct = updated
                assert direct == {t:sum(c for _,c in pts) for t,pts in lines.items()}
                checked += 1
    return checked


def holder_checks():
    # Each pair of integer coefficients represents u + v sqrt(2). This
    # checks irrational relative weights and centers by integer arithmetic.
    checked = 0
    for m, dimension in product((3, 4, 5), (4, 5)):
        quadratics = [(1,0,-1,0), (0,1,2,-2), (2,1,1,-1),
                      (1,1,4,2), (2,0,0,1)]
        columns = []
        for a,b,c,d in quadratics[:dimension]:
            columns.append(Counter((a*x*x+c*x,b*x*x+d*x) for x in range(m)))
        combined = {(0,0):1}
        for column in columns:
            combined = convolution(combined,column)
        peak = Fraction(max(combined.values()),m**dimension)
        even = dimension - dimension % 2
        upper_product = Fraction(1)
        for column in columns:
            half = {(0,0):1}
            for _ in range(even//2):
                half = convolution(half,column)
            upper_product *= Fraction(sum(n*n for n in half.values()),m**even)
        assert peak**dimension <= upper_product
        checked += 1
    return checked


def mixed_radix_checks():
    trials = 0
    rows = [(2,3,4,5),(3,3,6,7),(2,4,4,5,6)]
    for radices in rows:
        places = [1]
        for m in radices:
            places.append(places[-1]*(2*m-1))
        assert sum((m-1)*step for m,step in zip(radices,places)) == (places[-1]-1)//2
        columns = []
        for i,m in enumerate(radices):
            columns.append(Counter(((i+1)*x*x-(m-1)*x, (i%3)*x)
                                   for x in range(m)))
        density = 1
        joint = {(0,0):1}
        for m,col in zip(radices,columns):
            density *= m
            joint = convolution(joint,col)
        for small in (0,1):
            v = len(radices)-small
            even = 2*(v//2)
            bound = Fraction(1)
            for m,col in zip(radices[small:],columns[small:]):
                half = {(0,0):1}
                for _ in range(even//2):
                    half = convolution(half,col)
                bound *= Fraction(sum(n*n for n in half.values()),m**even)
            assert Fraction(max(joint.values()),density)**v <= bound
            trials += 1
    return trials


def centered_peak(m, dimension):
    b = m if m % 2 else m-1
    base = Counter((x*x-b*x)//2 for x in range(m))
    offset = min(base)
    weights = [(x-offset,n) for x,n in base.items()]
    span = max(i for i,_ in weights)
    law = [1]
    for _ in range(dimension):
        next_law = [0]*(len(law)+span)
        for x,n in weights:
            for i,v in enumerate(law):
                next_law[x+i] += n*v
        law = next_law
    assert sum(law) == m**dimension
    ratio = (max(law)/sum(law))*m*m*sqrt(dimension)/(2*sqrt(180/(2*pi)))
    return ratio


def norm_points(m, coefficients):
    a,b,c,e,f = coefficients
    assert a>0 and 4*a*c-b*b>0
    delta = 4*a*c-b*b
    by_level = {}
    for x,y in product(range(m),repeat=2):
        level = a*x*x+b*x*y+c*y*y+e*x+f*y
        z = delta*y+2*a*f-b*e
        v = 2*a*x+b*y+e
        rhs = (2*a*f-b*e)**2-delta*(-4*a*level-e*e)
        assert z*z+delta*v*v == rhs
        by_level.setdefault(level,set()).add((z,v))
    assert sum(map(len,by_level.values())) == m*m
    return max(map(len,by_level.values()))


def norm_residue_checks():
    counts = groups = 0
    for d0 in (1,2,3,5,6,7,10,13,15):
        for target in range(1,501):
            residues = {}
            for y in range(-isqrt(target//d0),isqrt(target//d0)+1):
                rest = target-d0*y*y
                for z in {isqrt(rest),-isqrt(rest)}:
                    if z*z != rest:
                        continue
                    h = gcd(z,y)
                    n = target//(h*h)
                    x0,y0 = z//h,y//h
                    assert gcd(n,y0)==1
                    residue = x0*pow(y0,-1,n)%n if n!=1 else 0
                    assert (residue*residue+d0)%n == 0
                    residues.setdefault((h,residue),[]).append((x0,y0))
                    counts += 1
            for (h,_), points in residues.items():
                n = target//(h*h)
                assert len(points) <= (4 if d0==1 else 2)
                for (x,y),(u,v) in combinations(points,2):
                    det = x*v-u*y
                    assert det % n == 0 and d0*det**2 <= n*n
                groups += 1
    for m in (9,15,24):
        for co in [(1,0,1,0,0),(2,3,7,-1,8),(5,-19,20,13,-9),(23,17,4,-18,-7)]:
            assert norm_points(m,co)>=1
    return counts,groups


def main():
    elliptic, residue_groups = norm_residue_checks()
    ratios = {f"m={m},d={d}": centered_peak(m,d)
              for m,d in [(8,12),(12,16),(20,24),(32,32),(40,40)]}
    # These are finite diagnostics for the limiting constant, not a limiting argument.
    assert all(0.99 < r < 1.04 for r in ratios.values())
    print(json.dumps({"projection_cases":moment_checks(),"holder_cases":holder_checks(),
                      "mixed_radix_cases":mixed_radix_checks(),
                      "integer_ellipse_representations":elliptic,
                      "primitive_residue_groups":residue_groups,
                      "centered_shell_peak_over_asymptotic":ratios},indent=2))


if __name__ == "__main__":
    main()
