"""Exact checks for the probability path lemma, rounding and interval transfer.
Exhaustive inputs are deliberately small. The real variational proof is separate.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from collections import Counter
from math import prod
from pathlib import Path
import json


def conv(x, y):
    n = len(x)
    return tuple(sum(b * y[(i - j) % n] for j, b in enumerate(x)) for i in range(n))


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def norm(x):
    return dot(x, x)


def score(x):
    return conv(conv(x,x), (x[0],)+x[:0:-1])


def fourth(x):
    return norm(conv(x,x))


def derivative(h, i, j):
    n = len(h)
    f = lambda t: fourth(tuple(x+t*((k==j)-(k==i)) for k,x in enumerate(h)))
    # Exact centered four-point difference for degree at most four
    return (f(-2)-8*f(-1)+8*f(1)-f(2))/12


def levels(f, h, u, g, V, omega):
    n = len(f)
    base = sum(h)
    Qh = fourth(h)
    a = score(h)
    score_ok = all(a[y]*base >= Qh for y in range(n) if u[y])
    # An arbitrary split need not minimize the quartic. Even for those
    # splits the injective path and level estimates using actual site
    # scores are valid.
    cost = [sum(h[x]**2/omega[x][y] for x in range(n) if h[x])
            if u[y] else Q(0) for y in range(n)]
    assert sum(z*z*c/y for z,y,c in zip(u,f,cost) if z) <= V
    z = tuple((t/f[y] if t and t*cost[y]*base <= 4*V*f[y] else Q(0))
              for y,t in enumerate(u))
    assert dot(z,f)*4 >= 3*base
    r2 = tuple(x**2 for x in conv(h,h))
    g2 = tuple(x**2 for x in g)
    W = conv(r2, conv(g2,(g2[0],)+g2[:0:-1]))
    assert sum(W) == Qh*norm(g)**2
    L = [Q(0)]*n
    for y, yp in product(range(n), repeat=2):
        if z[y] and z[yp]:
            w = (y+yp)%n
            paths = sum(r2[(y+x)%n]*omega[x][yp] for x in range(n) if h[x])
            assert W[w] >= paths and paths*cost[yp] >= a[y]**2
            assert W[w]*4*V >= base*z[yp]*a[y]**2
            L[w] = max(L[w], min(z[y],z[yp]))
    mass, size, prev = Q(0), Q(0), Q(0)
    for level in sorted(set(z)-{0}):
        S = {x for x in range(n) if z[x] >= level}
        D = {(y+yp)%n for y,yp in product(S,repeat=2)}
        step = level-prev
        mass += step*sum(f[y] for y in S)
        size += step*len(D)
        prev = level
    assert size == sum(L) and mass == dot(z,f)
    if score_ok:
        assert size * Qh <= 4*base*V*norm(g)**2
    return int(score_ok)


def trial(wts,C):
    n = len(wts)
    f = tuple(Q(x,sum(wts)) for x in wts)
    assert sum(f) == 1
    r = conv(f,f)
    e = score(f)
    a = norm(r)
    assert a == dot(f,e)
    g = tuple(x/norm(f) for x in r)
    assert 0 < max(g) <= 1
    omega = [[sum(g[(x+v)%n]**2*g[(y+v)%n]**2 for v in range(n))
              for y in range(n)] for x in range(n)]
    caps = [tuple(f[x]*g[(x+c)%n] if 2*e[x] >= a else Q(0) for x in range(n))
            for c in range(n)]
    b = tuple(map(sum,caps))
    V = [sum(h[x]**2*h[y]**2/(f[y]*omega[x][y])
         for x,y in product(range(n),repeat=2) if h[x] and h[y]) for h in caps]
    assert sum(V) <= norm(f)
    target = a/norm(f)
    assert dot(f,b)*2 >= target
    assert sum(z**4 for z in b if z*4 >= target)*norm(f) >= (target/4)**4
    picks = [c for c in range(n) if 4*b[c]>=target and
             V[c]*target**4 <= (4*b[c])**4*norm(f)**2]
    assert picks
    for c in picks[:2]:
        h = tuple(x/2 for x in caps[c])
        assert fourth(h)*a**3 >= dot(h,e)**4
        C['splits'] += 1
        C['stationary_splits'] += levels(f,h,h,g,V[c],omega)
        for i,j in combinations(range(n),2):
            if h[i] and h[j]:
                assert derivative(h,i,j) == 4*(score(h)[j]-score(h)[i])
                C['one_sided_directions'] += 1
                break
    C['nonzero_mass_functions'] += 1


def prices(C):
    a = (169234,133798,102936,97026,157444)
    r = (4239,6219,9539,10505,4769)
    for x,y in zip(a,r):
        assert (x-1)**1000*y**613 < 10**7452 < x**1000*y**613
    C['integer_ceilings'] += len(a)
    assert dot(a, (10000,10000,20000,30000,1)) == 7999977444 < 8*10**9
    for M in range(100000,103000):
        t,u = 2*(212*M//1000),2*(311*M//1000)
        w = 2*M-t-u
        v = 2*(2*M-t)//3
        assert all(10000*x>=M*y for x,y in zip((t,u,w,v,w//2),r))
        C['rounding_samples'] += 1
    assert Q(1000,1613) < Q(62,100)


def recurrences(C):
    for n in (2,3,5,8,9):
        for f in (tuple([1]*n),tuple(1+(i*i+i)%5 for i in range(n)),
                  tuple(int(i==0 or i==n-2) for i in range(n))):
            f = tuple(Q(a,sum(f)) for a in f)
            q = conv(f,(f[0],)+f[:0:-1])
            power = [tuple(Q(i==0) for i in range(n))]
            for _ in range(12):
                power.append(conv(power[-1],q))
            for i,j,l in product(range(1,4),repeat=3):
                t,u,w = power[i],power[j],power[l]
                G = 1/w[0]
                T = power[i+j+l][0]
                g = tuple(x*G for x in w)
                U = {x for x in range(n) if 2*power[j+l][x]>=T}
                b = tuple(sum(t[x]*g[(x+c)%n] for x in U) for c in range(n))
                assert dot(t, power[j+l]) == T
                assert 2*dot(b,u)>=G*T
                assert sum(a**4 for a in b if 4*a>=G*T)*norm(u) >= (G*T/4)**4
                C['unequal_averages'] += 1


def main():
    C=Counter()
    prices(C)
    recurrences(C)
    for n in range(2,6):
        for w in product(range(3), repeat=n):
            if sum(w):
                trial(w,C)
    print(json.dumps(dict(C),indent=2,sort_keys=True))


if __name__=='__main__':
    main()
