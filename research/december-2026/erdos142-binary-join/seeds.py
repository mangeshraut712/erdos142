from itertools import product
from fractions import Fraction
for d in range(3):
    mass=sum((Fraction(1,1+sum(b)) for b in product((0,1),repeat=d)),Fraction())/2**(3+d)
    assert mass>=Fraction(7,96)
    print(d,mass)
