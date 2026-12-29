from itertools import product
from fractions import Fraction

# Weight the first admission by averaging the three equally likely coin outcomes.
for n in range(1,13):
    kept=[0]*n
    opt=0
    for bits in product(range(2), repeat=n+2):
        for coin in range(3):
            last=False
            for i in range(n):
                last=not last and all(bits[i:i+3]) and (i>0 or coin<2)
                kept[i]+=last
        # Unrestricted earliest feasible rule maximizes cardinality on a path.
        last=False
        for i in range(n):
            last=not last and all(bits[i:i+3])
            opt+=last
    assert all(Fraction(x,3*2**(n+2))==Fraction(1,12) for x in kept)
    assert Fraction(opt,2**(n+2))==Fraction(n,12)+Fraction(1,36)*(1-Fraction(-1,2)**n)
print("12 path lengths; 78 exact vertex marginals; 12 expected maxima")
