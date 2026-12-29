"""Check limited-independence moment transfer and its exact cutoff.
Uniform even-parity bits on n coordinates are (n-1)-wise independent.
The centered sum is doubled to keep the computation integral.
"""
from math import comb
import itertools
total=0;negative=0
for n in range(4,17,2):
    subsets=[x for x in range(1<<n) if x.bit_count()%2==0]
    for k in range(1,n+1):
        mask=(1<<k)-1
        sizes=[2*(x&mask).bit_count()-k for x in subsets]
        for r in range(2,n+1,2):
            lhs=2*sum(t**r for t in sizes)
            rhs=(1<<(n-k))*sum(comb(k,i)*(2*i-k)**r for i in range(k+1))
            if k==r==n:
                assert lhs!=rhs
                negative+=1
            else:
                assert lhs==rhs
                total+=1
print('parity moments',total,'cutoff failures',negative)
# Check the factor in the exact dyadic step over squares,
# using fixed-point powers of two to avoid logarithm rounding.
tests=0
for a,k in itertools.product(range(1,6),range(3,8)):
    q=2*a+4
    for j in range(1,12):
        X=1<<j
        for R in (1,X,X*X):
            assert 2*(2*X+R)*(j+2) <= (1<<q)*(X+R)*(j+1)
            for i in range(1,k+1):
                assert sum(X**(q*z) for z in range(1,i))<=k*X**(q*(i-1))
                tests+=1
print('dyadic terms',tests)

