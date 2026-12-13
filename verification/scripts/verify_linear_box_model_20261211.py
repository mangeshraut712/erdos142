#!/usr/bin/env python3
"""Exact prime-model checks for literal boxes of linear generators."""

from fractions import Fraction as Fr
from itertools import combinations, product
from math import floor, isqrt, prod


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def orthogonalize(basis):
    stars, sizes, coefficients = [], [], []
    for vector in basis:
        mu = [Fr(dot(vector,v),norm) for v,norm in zip(stars,sizes)]
        orth = [value-sum(t*v[j] for t,v in zip(mu,stars)) for j,value in enumerate(vector)]
        norm = dot(orth,orth)
        assert norm > 0
        coefficients.append(mu)
        stars.append(orth)
        sizes.append(norm)
    return stars, sizes, coefficients


def reduced_basis(generators, p):
    rank = len(generators)
    basis = [list(generators)] + [[p*int(i == j) for i in range(rank)] for j in range(1,rank)]
    # Integral prefix-volume product strictly decreases on every swap.
    while True:
        _, sizes, _ = orthogonalize(basis)
        potential = prod(prod(sizes[:i]) for i in range(1,rank))
        for i in range(1,rank):
            for j in reversed(range(i)):
                _, _, mu = orthogonalize(basis)
                n = round(mu[i][j])
                basis[i] = [x-n*y for x,y in zip(basis[i],basis[j])]
        stars, sizes, mu = orthogonalize(basis)
        assert all(abs(u) <= Fr(1,2) for row in mu for u in row)
        bad = next((i for i in range(rank-1) if sizes[i+1]+mu[i+1][i]**2*sizes[i] < sizes[i]), None)
        if bad is None:
            assert all(4*sizes[i+1] >= 3*sizes[i] for i in range(rank-1))
            return basis, stars, sizes, mu
        basis[bad], basis[bad+1] = basis[bad+1], basis[bad]
        _, after, _ = orthogonalize(basis)
        smaller = prod(prod(after[:i]) for i in range(1,rank))
        assert smaller.denominator == 1 and smaller < potential


def coordinates(v, stars, sizes, mu):
    coeff = [Fr(dot(v,b),norm) for b,norm in zip(stars,sizes)]
    for i in reversed(range(len(coeff))):
        coeff[i] -= sum(mu[j][i]*coeff[j] for j in range(i+1,len(coeff)))
    return coeff


def prime(q):
    return q > 1 and all(q % d for d in range(2,isqrt(q)+1))


def case(p, gen, L, starts):
    rank = len(gen)
    assert prime(p) and 12*L < p and gen[0] == 1
    basis, stars, sizes, mu = reduced_basis(gen,p)
    assert prod(sizes) == p**(2*(rank-1))
    lifts = {}
    centered = []
    for x in range(p):
        offsets = [(g*x-t) % p for g,t in zip(gen,starts)]
        if all(o < L for o in offsets):
            lifts[x] = [o+t for o,t in zip(offsets,starts)]
        v = [(g*x+p//2)%p-p//2 for g in gen]
        if all(abs(z) <= L for z in v):
            centered.append(v)
    anchor = next(iter(lifts.values()))
    grid = {}
    for x,z in lifts.items():
        dif = [v-v0 for v,v0 in zip(z,anchor)]
        coeff = coordinates(dif,stars,sizes,mu)
        assert all(n.denominator == 1 for n in coeff)
        grid[x] = list(map(int,coeff))
        assert [dot(coeff,col) for col in zip(*basis)] == dif

    for v in centered:
        coeff = coordinates(v,stars,sizes,mu)
        assert all(n.denominator == 1 and n*n*g2 <= (3**rank*rank*L)**2
                   for n,g2 in zip(coeff,sizes))
    small = [isqrt(floor(Fr(L*L, rank**2*4**rank*g2))) for g2 in sizes]
    assert prod(2*t+1 for t in small) <= len(centered)
    maxima = [max(map(abs,column)) for column in zip(*grid.values())]
    radices = [12*k+1 for k in maxima]
    weights = [prod(radices[:i]) for i in range(rank)]
    R = prod(radices)
    q = next(n for n in range(12*R+1,24*R) if prime(n))
    mapped = {x:dot(v,weights)%q for x,v in grid.items()}
    assert len(set(mapped.values())) == len(lifts)
    assert q <= 24*(12*6**rank*rank**2+1)**rank*len(centered)

    relations = [(1,-1), (3,-3,3,-3), (3,-2,-2,1)]
    relations.extend((j-k,k-i,i-j) for i,j,k in combinations(range(4),3))
    comparisons = 0
    for rel in relations:
        for points in product(lifts,repeat=len(rel)):
            original = dot(points,rel) % p == 0
            encoded = dot([mapped[x] for x in points],rel) % q == 0
            assert original == encoded
            comparisons += 1
    chars = (0, 1, q//3, q-1)
    for h in chars:
        theta = []
        for j in range(rank):
            unit = [int(i == j) for i in range(rank)]
            theta.append(Fr(h,q)*dot(weights,coordinates(unit,stars,sizes,mu)))
        for x,z in lifts.items():
            assert (dot(theta,z)-dot(theta,anchor)-Fr(h*mapped[x],q)).denominator == 1
    return comparisons, len(lifts)*len(chars), sum(k != 0 for k in maxima)


def main():
    instances = [
        (101,(1,),8,(99,)),
        (257,(1,1,-1),20,(250,249,244)),
        (1009,(1,31),74,(1001,991)),
        (10007,(1,37,347),800,(9988,9965,9981)),
        (10007,(1,31,347),800,(0,0,0)),
        (101,(1,7,21),1,(36,50,49)),
    ]
    data = [case(*args) for args in instances]
    dims = {d for _,_,d in data}
    assert dims == {0,1,2,3}
    print(f'{len(data)} exact linear models with zero to three active coordinates passed.')
    print(f'{sum(n for n,_,_ in data):,} relation comparisons, {sum(c for _,c,_ in data)} rational character comparisons.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    main()
