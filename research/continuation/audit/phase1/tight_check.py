from itertools import product,permutations
from fractions import Fraction as F
from math import prod as mul
import json

def check():
    cases = 0
    for n in range(2,6):
        for X in product((0,1,2),repeat=n):
            for m in range(1,min(4,n)+1):
                common = max(0,sum(X)-(m-1)*max(X))
                lhs = sum(mul(X[i] for i in row) for row in permutations(range(n),m))
                assert lhs >= common**m
                cases += 1
    assert F(576,10**6) < F(1,1000)
    assert F(37,1000)-F(11,10000)-F(1,10**12) > F(35,1000)
    print(json.dumps(dict(status="passed",distinct_tests=cases),indent=2))

if __name__ == '__main__':
    check()
