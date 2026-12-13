"""Exact checks for the radial deletion argument and its numerical parameters."""
from fractions import Fraction
from itertools import product
from math import prod


def radial_value(point, slope):
    return sum(x*(x-slope) for x in point)


def check_radial_range():
    cases = 0
    for k, a, b, c in product(range(3, 13), range(1, 8), range(-30, 31), (-7, 0)):
        values = [a*j*j+b*j+c for j in range(k)]
        middle = (values[(k-1)//2]+values[k//2])/Fraction(2)
        gap = (values[0]+values[-1])/Fraction(2)-middle
        assert gap == ((k-1)**2//4)*a
        assert max(values)-min(values) >= gap
        cases += 1
    return cases


def check_deleted_layers():
    cases = 0
    nontrivial = 0
    # Finite direction cutoffs are specified independently of the limiting
    # choice floor(2d/25); use examples where deletion changes the layer.
    for m, dim, k, cap in [(6, 2, 3, 2), (9, 2, 4, 2), (6, 3, 4, 3), (7, 2, 5, 2)]:
        points = list(product(range(m), repeat=dim))
        slope = m if m % 2 else m-1
        width = ((k-1)**2//4)*cap
        directions = [v for v in product(range(-cap,cap+1),repeat=dim)
                      if 0 < sum(i*i for i in v) <= cap]
        marked = set()
        for v in directions:
            sq = sum(j*j for j in v)
            bad = {x for x in points if abs(2*sum(t*u for t,u in zip(x,v))-slope*sum(v)+sq)<width}
            assert len(bad) <= (width+1)*m**(dim-1)
            marked.update(bad)
        digits = {sum(v*(2*m-1)**i for i,v in enumerate(x)):x for x in points}
        raw_levels = {a:radial_value(x,slope) for a,x in digits.items()}
        assert max(digits)==((2*m-1)**dim-1)//2
        for offset in range(width):
            used = {}
            for a,x in digits.items():
                used.setdefault((raw_levels[a]-offset)//width, set()).add(a)
            for layer in used.values():
                for a in layer:
                    for second in layer:
                        if second<=a: continue
                        step=second-a
                        row=[a+j*step for j in range(k)]
                        if all(y in layer for y in row):
                            assert digits[a] in marked
                            nontrivial += 1
            cases += 1
    assert nontrivial > 0
    return cases, nontrivial


def check_constants():
    assert 33**10 < 2*31**10
    assert Fraction(1,5)-Fraction(1,2)+Fraction(1,3)==Fraction(1,30)
    assert Fraction(1,30)-Fraction(1,6)**2==Fraction(1,180)
    for d in (13, 25, 36, 75, 126):
        cap=2*d//25
        # Enumerate generating-function coefficients for all directions norm² ≤ cap.
        counts=[1]+[0]*cap
        for _ in range(d):
            counts=[sum(n*(1 if j==0 else 2) for j in range(cap+1)
                        if j*j<=s for n in [counts[s-j*j]]) for s in range(cap+1)]
        assert sum(counts)*31**d <= 32**cap * 33**d


if __name__ == '__main__':
    check_constants()
    print('Passed', check_radial_range(), 'quadratic range identities and', check_deleted_layers(),
          '(finite layer placements, progressions removed).')
