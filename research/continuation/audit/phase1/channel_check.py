#!/usr/bin/env python3
"""Rational checks of the finite identities in CHANNEL.tex."""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
import json

def mean(xs):
    return sum(xs,F(0))/len(xs)

def norm(xs):
    return [F(x)/sum(xs) for x in xs]

def scale(xs):
    return [x/mean(xs) for x in xs]

def observation(n,s,seed):
    G = range(n)
    Z = range(s)
    # Arbitrary joint law of observations and shifts.
    joint = [[F(1+((a+1)**2+(z+seed)*(a+2))%7) for a in G] for z in Z]
    den = sum(map(sum,joint))
    joint = [[x/den for x in row] for row in joint]
    p = list(map(sum,joint))
    nu = list(map(norm,joint))

    def K(v):
        return [sum(joint[z][a]*v[z][(x-a)%n] for z in Z for a in G) for x in G]
    def adj(f):
        return [[sum(nu[z][a]*f[(y+a)%n] for a in G) for y in G] for z in Z]
    def ave(v):
        return sum(p[z]*mean(v[z]) for z in Z)

    v = [[F((y*z+seed+z+3*y)%5) for y in G] for z in Z]
    f = [F(1+(x*seed+x*x)%9) for x in G]
    adjf = adj(f)
    assert mean(K(v))==ave(v)
    assert sum(x*y for x,y in zip(K(v),f))/n==ave(
        [[adjf[z][y]*v[z][y] for y in G] for z in Z])
    rho = [sum(joint[z][a]*nu[z][(a-t)%n] for a in G for z in Z) for t in G]
    assert sum(rho)==1 and all(rho[t]==rho[-t] for t in G)
    assert K(adjf)==[sum(rho[t]*f[(x-t)%n] for t in G) for x in G]

    # Construct a stationary objective at order r=2 by solving the Euler
    # condition backwards. Scaling v by the square root of ave(v^2)
    # cancels from every tested ratio.
    v = adjf
    u = K(v)
    v2 = [[x*x for x in row] for row in v]
    mass = ave(v2)
    raw = [x/y for x,y in zip(f,u)]
    phi = scale(raw)
    lam = mean([x*y*y for x,y in zip(phi,u)])/mass
    assert lam*mean(raw)==1
    assert adj([x*y for x,y in zip(phi,u)])==[[lam*x for x in row] for row in v]
    psi = [x*y*y/(mass*lam) for x,y in zip(phi,u)]
    assert mean(psi)==1
    local = adj(psi)
    localphi = adj(phi)
    for z in Z:
        for y in G:
            assert v2[z][y]/mass <= local[z][y]*localphi[z][y]/lam
    assert all(y*y <= x for x,y in zip(K(v2),u))

    # One latent reading reveals a exactly. The exact A identity and
    # gain formula are checked directly on the expanded representation.
    Xroot = [F(1+(x+seed)**2%4) for x in G]
    X = [x*x for x in Xroot]
    vnew = [[[v[z][y]*Xroot[(a+y)%n] for y in G] for a in G] for z in Z]
    A = sum(joint[z][a]*mean([x*x for x in vnew[z][a]]) for z in Z for a in G)/mass
    assert A==mean([x*y for x,y in zip(K(v2),X)])/mass
    unew = [sum(joint[z][a]*vnew[z][a][(x-a)%n] for z in Z for a in G) for x in G]
    assert unew==[x*y for x,y in zip(u,Xroot)]
    newlam = mean([x*y*y for x,y in zip(phi,unew)])/(mass*A)
    assert newlam==lam*mean([x*y for x,y in zip(psi,X)])/A

    # Conditional lift and cancellation in the expected maximum.
    P = norm([(t+1)**2 for t in G])
    cap = max(x/y for x,y in zip(P,rho))
    avg_max = 0
    mix = F(0)
    convQ = lambda C: mean([sum(C[t]*psi[(x-t)%n] for t in G)**2 for x in G])
    for z in Z:
        for b in G:
            row = [joint[z][a]*nu[z][b]*P[(a-b)%n]/rho[(a-b)%n] for a in G]
            avg_max += max(row)
            mix += sum(row)*convQ(norm(row))
    assert avg_max<=cap*sum(max(row) for row in joint)
    assert convQ(P)<=mix
    return n*s

def mask_checks():
    ncases = 0
    for n in (3,5,7,9):
        G = range(n)
        for bits in range(1,1<<n):
            S = [x for x in G if bits>>x & 1]
            mids = {(x+y)%n for x,y in product(S,S) if x!=y}
            valid = [h for h in G if h not in mids]
            if not valid:
                continue
            V = norm([1+(a+bits)**2%4 for a in G])
            diff = [sum(V[x]*V[(x+h)%n] for x in G) for h in G]
            psi = scale([F((x in S)*(1+(x*x+bits)%5)) for x in G])
            f = [x-1 for x in psi]
            X = [mean([f[x]*f[(h-x)%n] for x in G]) for h in G]
            Z = [mean([f[x]*f[(x+h)%n] for x in G]) for h in G]
            for h in valid:
                assert X[h]+1 == psi[(h*(n+1)//2)%n]**2/n
            for l in (1,2,3,4,5,6):
                assert abs(sum(p*x**l for p,x in zip(diff,X))) <= sum(p*z**l for p,z in zip(diff,Z))
                ncases += 1
    return ncases

def constants():
    ncases = 0
    for c,b in product((F(0),F(1,10000),F(1,10**8)),
                       (F(4,100),F(1),F(10),F(10000))):
        for a in (F(-100),F(-1),F(0),F(32,10000)+F(505,1000)*b):
            assert -F(1,10000)-F(11,10000)+b-(1-c)*a-F(1,10000)>=F(14,1000)
            ncases+=1
    assert F(107,100)**32<F(99,100)*32
    assert F(999,1000)**2 > F(997,1000)
    # Algebraic exponential enclosures for the logarithms of the loss factors.
    assert 1/F(999,1000)<=1+F(11,10000)
    assert 1/F(9999,10000)<=1+F(11,100000)
    assert 1+F(1,1000)>1/F(1999,2000)
    assert F(14,1000)-F(1,10000)>=F(13,1000)
    return ncases

def clipping():
    count=0
    for n,u,v in product((1,2,10,44),(F(0),F(1,15),F(3,4),F(4)),
                          (F(0),F(1,100),F(1),F(4))):
        t = F(9999,10000)
        assert t*v*u**n <= u**(n+1)+(t*v)**(n+1)
        count+=1
    return count

if __name__=='__main__':
    models = [observation(n,s,seed) for n,s,seed in product((3,5,7),range(1,5),range(5))]
    print(json.dumps(dict(status='passed',joint_models=len(models),
                           latent_coordinates=sum(models),centered_moment_pairs=mask_checks(),
                           score_cases=constants(),truncation_cases=clipping()),indent=2))

