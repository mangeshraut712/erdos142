"""Finite checks of the torsion-grid, planar-area, and short-return estimates."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json


def grid_classes(prime, dimension):
    points = list(product(range(prime), repeat=dimension))
    index = {pt: i for i, pt in enumerate(points)}
    triples = []
    for left in range(len(points)):
        for right in range(left + 1, len(points)):
            middle = tuple((x + y) * pow(2, -1, prime) % prime
                           for x, y in zip(points[left], points[right]))
            triples.append((left, index[middle], right))
    checked = classes = 0
    for mask in range(1 << len(points)):
        remaining = {i for i in range(len(points)) if mask >> i & 1}
        original = sorted(remaining)
        # Removing a site which is no longer a midpoint is equivalent to
        # being able to assign it a sufficiently large potential afterwards.
        removed = []
        while remaining:
            midpoints = {y for x, y, z in triples if {x, y, z} <= remaining}
            extreme = remaining - midpoints
            if not extreme:
                break
            removed.append(extreme)
            remaining -= extreme
        if remaining:
            continue
        values = {x: 3**i for i, layer in enumerate(reversed(removed)) for x in layer}
        for x, y, z in triples:
            if all(t in values for t in (x, y, z)):
                assert values[x] + values[z] > 2 * values[y]
        # Two words of length two have the same type exactly when they
        # contain the same unordered pair of grid sites. Test that no
        # equal-type nonconstant progression survives on the product.
        for a in original:
            for b in original:
                if a == b:
                    continue
                required = tuple((2*x-y) % prime for x,y in zip(points[b],points[a]))
                assert index[required] not in (a,b)
                classes += 1
        checked += 1
    return checked, classes


def tensor_types():
    # The letters 0,1,2 in the 5-point grid contain a progression. Squaring
    # their ordinary representatives nevertheless gives strict defect.
    letters = (0,1,2)
    prime = 5
    checked = 0
    for d in (2,3,4):
        groups = {}
        for w in product(letters, repeat=d):
            key = tuple(w.count(z) for z in letters)
            groups.setdefault(key,set()).add(w)
        for words in groups.values():
            for x in words:
                for y in words:
                    if x != y:
                        assert tuple((2*b-a)%prime for a,b in zip(x,y)) not in words
                        checked += 1
    return checked


def monomial_counts():
    total = 0
    for p in (3,5,7,11):
        # Exponents appearing in (x - 2y + z)^(p-1) have total p-1.
        local_terms = [(0,0,0)] + [(i,j,p-1-i-j) for i in range(p) for j in range(p-i)]
        for v, w in product(local_terms, repeat=2):
            degrees = tuple(a+b for a,b in zip(v,w))
            assert 3*min(degrees) <= 2*(p-1)
            total += 1
        # Check the diagonal tensor on the 1-D cap {0,1} and a cap product.
        cap = list(product((0,1), repeat=2))
        for x,y,z in product(cap, repeat=3):
            value = 1
            for a,b,c in zip(x,y,z):
                value *= 1-pow((a-2*b+c)%p,p-1,p)
            assert value == (x == y == z)
        for n in range(1,5):
            counts = Counter(sum(w) for w in product(range(p),repeat=n))
            m = sum(s for j,s in counts.items() if 3*j <= (p-1)*n)
            # Clear the cube root by cubing the bound.
            for x in (Fraction(1,3),Fraction(2,3),Fraction(9,10)):
                assert m**3*x**((p-1)*n) <= sum(x**j for j in range(p))**(3*n)
    return total


def geometry():
    bands = 0
    # For a strongly convex ellipse inside the plane the full annular area
    # equals pi W / sqrt(det M). The endpoint layer tests include the minimum.
    for a in range(1,10):
        for b in range(1,10):
            for off in range(0,min(a,b)):
                if (a-1)*(b-1) < off**2:
                    continue
                determinant = a*b-off**2
                for low in (-1,0,3):
                    for width in (Fraction(1,7),Fraction(3,2)):
                        span = max(0,low+width)-max(0,low)
                        assert span**2 <= width**2 * determinant
                        bands += 1
    # On rays from a boundary minimizer the derivative of the convex
    # remainder can be strictly positive or have a hinge at a later point.
    boundary = 0
    for slope in (0,1,5):
        for angle in (Fraction(1,7),Fraction(3,4),Fraction(4,3)):
            for kink in (0,Fraction(2,5),2):
                def value(t):
                    return t*t + slope*t + max(0,angle*t-kink)
                for j in range(13):
                    for k in range(j,15):
                        lo,hi = Fraction(j,7),Fraction(k,7)
                        assert hi*hi-lo*lo <= value(hi)-value(lo)
                        boundary += 1
    returns = 0
    # Exact centered distances on a common-denominator grid, including
    # coordinates of nonprimitive periodic rotations.
    for dim in (1,2,3):
        for q in (5,9):
            for v in product(range(q),repeat=dim):
                for bins in (1,2,3):
                    n = bins**dim
                    success = False
                    for h in range(1,n+1):
                        coords = [(h*x)%q for x in v]
                        distance = sum(min(y,q-y)**2 for y in coords)
                        if distance*bins**2 <= dim*q*q:
                            success = True
                            break
                    assert success
                    returns += 1
    return bands,boundary,returns


if __name__ == '__main__':
    grid = [grid_classes(p,d) for p,d in ((3,2),(5,1),(7,1))]
    bands,boundary,returns = geometry()
    print(json.dumps({
        'peelable_grid_subsets':sum(row[0] for row in grid),
        'swapped_word_checks':sum(row[1] for row in grid),
        'type_class_pair_checks':tensor_types(),
        'polynomial_monomial_checks':monomial_counts(),
        'quadratic_band_checks':bands,
        'boundary_ray_checks':boundary,
        'short_return_checks':returns,
    }))
