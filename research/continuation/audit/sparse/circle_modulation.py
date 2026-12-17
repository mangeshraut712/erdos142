#!/usr/bin/env python3
from itertools import combinations
from fractions import Fraction
from math import sqrt


def count(n, B):
    S = {(q+j*n) for q in B for j in (-1,0,1)}
    return sum((2*j-i-1 in S)+2*(2*j-i in S)+(2*j-i+1 in S) for i in B for j in B)


def scan(n, min_fraction=.30, max_fraction=.70):
    best = 8
    for m in range(1,n):
        if not min_fraction <= m/n <= max_fraction:
            continue
        c,B=min((count(n, (0,)+q), (0,)+q) for q in combinations(range(1,n),m-1))
        R=Fraction(c*n,4*m**3)
        a=1-sqrt(1-m/n)
        cost=max(8*R,4*(2-a))
        if cost < best:
            best=cost
            print(n,m,B,R,round(float(R),6),round(a,6),round(float(cost),6),flush=True)


if __name__=="__main__":
    for n in range(4,19):
        scan(n)

