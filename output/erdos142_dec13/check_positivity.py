"""Exact checks for positivity.tex. All arithmetic is integer or Fraction.
The order-two check uses an actual stationary law modulo symmetries.
The order-three numerical instance uses an independent full-support law.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product, permutations, combinations
from math import comb, lcm

assert __debug__
V = tuple(range(-2, 3))
rows2 = tuple(product(V, repeat=2))


@cache
def canonical(rows):
    # Signed row permutations and signed column permutations.
    def positive(col):
        return max(col, tuple(-x for x in col))
    def images():
        for a, b in (rows, rows[::-1]):
            for sign in (-1, 1):
                cols = sorted(positive((x, sign*y)) for x, y in zip(a, b))
                yield tuple(zip(*cols))
    return min(images())


@cache
def two_rows(s, first, second):
    # Either copy one of two rows of C or use any sparse row.
    add = (0,)*(2-s)
    rows = [first+add, second+add] + [x+add for x in product(V, repeat=s)]
    return Counter(canonical((x, y)) for x in rows for y in rows)


def transition(rows):
    a, b = rows
    out = Counter()
    for s in range(3):
        for labels in product(V, repeat=s):
            def picked(r):
                return tuple((0, r[0], r[1], -r[1], -r[0])[j] for j in labels)
            out.update(two_rows(s, picked(a), picked(b)))
    assert sum(out.values()) == sum(5**s*(2+5**s)**2 for s in range(3))
    return out


def stationary():
    # Full lumpability test, including noncanonical states.
    orbits = sorted(set(canonical(rows) for rows in product(rows2, repeat=2)))
    counts = {s: transition(s) for s in orbits}
    for rows in product(rows2, repeat=2):
        assert transition(rows) == counts[canonical(rows)]
    n = len(orbits)
    total = sum(counts[orbits[0]].values())
    eq = [[Q(counts[j][i] - total*(i == j)) for j in orbits]+[Q(0)]
          for i in orbits[:-1]] + [[Q(1)]*(n+1)]
    for j in range(n):
        k = next(k for k in range(j, n) if eq[k][j])
        eq[j], eq[k] = eq[k], eq[j]
        eq[j] = [z/eq[j][j] for z in eq[j]]
        for k in range(n):
            if k != j and eq[k][j]:
                eq[k] = [y-eq[k][j]*x for x,y in zip(eq[j], eq[k])]
    prob = dict(zip(orbits, (r[-1] for r in eq)))
    assert min(prob.values()) > 0 and sum(prob.values()) == 1
    for i in orbits:
        assert total*prob[i] == sum(prob[j]*counts[j][i] for j in orbits)
    print('Stationarity', n, 'orbits of 625 states with', total, 'operations')
    return prob


def mul(z,w):
    a,b = z
    x,y = w
    return a*x-b*y, a*y+b*x


@cache
def coeff(d, pos, neg):
    if (pos-neg) % 4:
        return Q(0)
    total = Q(0)
    imag = Q(0)
    for a,b in product(range(-d,d+1,2),repeat=2):
        z = (1,0)
        for _ in range(pos):
            z = mul(z,(a,b))
        for _ in range(neg):
            z = mul(z,(a,-b))
        total += z[0]
        imag += z[1]
    assert not imag
    return total / ((d+1)**2*(16*d*d)**(pos+neg))


@cache
def assignments(d, size):
    base = {n:sum((1+Q(j,4*d))**n for j in range(-d,d+1,2))/(d+1)
            for n in range(size+1)}
    terms = []
    for modes in product(range(-d,d+1),repeat=size):
        w = base[modes.count(0)]
        for a in range(1,d+1):
            w *= coeff(d,modes.count(a),modes.count(-a))
        if w:
            terms.append((modes,w))
    return terms


def is_free(S, mod):
    for a,b,c in permutations(S,3):
        v = a+c-2*b
        if not (v % mod if mod else v):
            return False
    return True


def positive_pivots(M):
    # Integer fraction-free elimination checks every leading principal minor.
    n = len(M)
    den = lcm(*(v.denominator for row in M for v in row))
    mat = [[int(v*den) for v in row] for row in M]
    last = 1
    for i in range(n):
        x = mat[i][i]
        assert x > 0
        for j in range(i+1,n):
            for k in range(j,n):
                val, rem = divmod(x*mat[j][k]-mat[i][k]*mat[i][j],last)
                assert rem == 0
                mat[k][j] = mat[j][k] = val
        last = x
    return n


def examine(d, values, mod, prob=None):
    uniform = tuple(product(V,repeat=d))

    @cache
    def chance(h, y):
        def ok(r):
            if sum(a*b for a,b in zip(r,h)):
                return False
            z = sum(a*b for a,b in zip(r,y))
            return z % mod == 0 if mod else z == 0
        if prob is not None:
            assert d == 2
            return sum(t for rows,t in prob.items() if all(ok(r) for r in rows))
        return Q(sum(ok(r) for r in uniform),len(uniform))**d

    p = Q(1,128)
    @cache
    def moment(S):
        if not is_free(S,mod):
            return Q(0)
        total = 0
        for modes,w in assignments(d,len(S)):
            h = [0]*d
            y = [0]*d
            for x,j in zip(sorted(S),modes):
                if j:
                    z = 1 if j > 0 else -1
                    h[abs(j)-1] += z
                    y[abs(j)-1] += z*x
            total += w*chance(tuple(h),tuple(y))
        assert Q(1,2)**len(S) <= total <= 2**len(S)
        return p**len(S)*total

    sites = tuple(values)
    assert moment(frozenset()) == 1
    assert all(moment(frozenset([i])) == p for i in sites)
    rows = [frozenset(S) for k in range(d+1) for S in combinations(sites,k)
            if is_free(S,mod)]
    count = positive_pivots([[moment(S|T) for S in rows] for T in rows])
    # Full inclusion-exclusion on all requests on a small subdomain.
    labels = sites[:2*d]
    a = [moment(frozenset(x for i,x in enumerate(labels) if mask>>i&1))
         for mask in range(1<<len(labels))]
    for i in range(len(labels)):
        for j in range(len(a)):
            if not (j>>i&1):
                a[j] -= a[j | (1<<i)]
    assert min(a) >= 0 and sum(a) == 1
    print('Degree', d, 'modulus', mod, 'sites', len(sites), 'positive pivots', count,
          'local atoms', len(a))
    return count

def equations(s, t):
    # For this check include all orientations, even proportional rows.
    n = s+t
    out = []
    for triple in combinations(range(n),3):
        if not triple[0] < s <= triple[2]:
            continue
        for mid in triple:
            out.append(tuple(-2 if i == mid else int(i in triple) for i in range(n)))
    return out


def extend(basis, v, p):
    u = list(v)
    for j,row in basis:
        mulj = u[j]
        if mulj:
            u = [(x-mulj*y)%p for x,y in zip(u,row)]
    j = next((i for i,x in enumerate(u) if x%p),None)
    if j is None:
        return None
    h = pow(u[j],-1,p)
    return basis+[(j,tuple(x*h%p for x in u))]


def sieve(s, t, p):
    forms = equations(s, t)
    n = s+t
    leaves = 0

    def search(basis, i):
        nonlocal leaves
        if i == len(forms):
            leaves += 1
            return p**(n-len(basis))
        new = extend(basis,forms[i],p)
        if new is None:
            return 0
        return search(basis,i+1)-search(new,i+1)

    count = search([],0)
    assert leaves <= sum(comb(len(forms),j) for j in range(n+1))
    triples = [f for f in combinations(range(n),3) if f[0] < s <= f[2]]
    # Translation symmetry permits fixing the first variable to zero.
    brute = 0
    for rest in product(range(p), repeat=n-1):
        a = (0,)+rest
        if all((a[i]+a[j]+a[k]-3*a[h])%p for i,j,k in triples for h in (i,j,k)):
            brute += p
    assert count == brute
    return leaves, count


def rigidity():
    total = 0
    fallback = 0
    for m in range(7,27):
        edges = [(i,i+h,i+2*h) for i in range(m) for h in range(1,m)
                 if i+2*h < m]
        masks = [sum(1<<x for x in edge) for edge in edges]
        for b in range((m-7)//6+1):
            for holes in combinations(range(m),b):
                occupied = (1<<m)-1-sum(1<<i for i in holes)
                adjacent = occupied & (occupied>>1)
                known = (adjacent & -adjacent)*3
                assert known.bit_count()==2
                while known != occupied:
                    old = known
                    for mask in masks:
                        if (known & mask).bit_count()==2 and occupied & mask == mask:
                            known |= mask
                    if old == known:
                        # A full rank minor modulo a prime also works over Q.
                        fallback += 1
                        basis = []
                        for (a,c,h), mask in zip(edges,masks):
                            if occupied & mask == mask:
                                row=[0]*m
                                row[a] = row[h] = 1
                                row[c] = -2
                                u = extend(basis,row,1009)
                                if u:
                                    basis = u
                        assert len(basis) == m-b-2
                        break
                total += 1
    print('Rigidity',total,'domains with',fallback,'rank checks after propagation')


def comparisons():
    for d in range(2,301):
        r = 100*d
        assert (d+1)*(2*d+1)**d*(d+(4*d+1)**2)**d <= r**(5*d)
        assert ((d+1)**(2*d+1) * (2**(4*d+1)*(10*d*d)**d)**2 <= r**(10*d))
        assert (2*d+1)**(2*d)*4**d <= r**(2*d)
        assert (2*d+1)*(24*d**3)**(2*d) <= r**(8*d)
        assert ((d+1)**2*8**d)**2*d <= r**(6*d)
    print('Powers and finite bounds checked at all orders 2 through 300')


def negative():
    # Deleting triple requests from product moments without a correction.
    # Pair {-5^i,5^i} intersects no other pair and a two-pair union is free.
    p = Q(1,16)
    v = p*(1-p)
    m = 15**3+1
    assert all(is_free((-5**i,-1,1,5**i),0) for i in range(1,65))
    witness = v - m*p**6/v**2
    assert witness == -Q(1,57600)
    print('Uncorrected four-site moments give negative square',str(witness))


if __name__ == '__main__':
    comparisons()
    negative()
    law=stationary()
    assert examine(2,range(12),0,law)==79
    assert examine(2,range(11),11,law)==67
    assert examine(3,range(8),0)==81
    assert examine(3,range(7),7)==43
    checked,solutions=0,0
    for p in (3,5,7,11):
        for s in range(1,4):
            for t in range(1,4):
                a,b = sieve(s,t,p)
                checked+=a
                solutions+=b
    print('Avoidance expansion',checked,'signed terminal systems over 36 tests,',
          solutions,'assignments satisfying all avoidances')
    rigidity()
