"""Exact interval scale inequalities and circle rectification checks."""
from collections import Counter
from itertools import product
from math import gcd, lcm
import json


def prime_list(n):
    return [i for i in range(2,n+1) if not any(i%j == 0 for j in range(2,i))]


def factor_list(q):
    for p in prime_list(q):
        x = p
        while x <= q:
            yield p
            x *= p


def chain(q,J):
    # Build the multipliers with all dependencies. Each initial item 1
    # is carried over from a previous prime, or is the root of the chain.
    ell = 0
    while 3**ell < J:
        ell += 1
    assert ell and 3**ell == J
    L = 1
    records = []
    for p in factor_list(q):
        made = {1}
        def add(x,y):
            assert x in made and y in made
            if x+y not in made:
                records.append((L,p,x+y,(x,y)))
                made.add(x+y)
        def triple(x):
            assert x in made
            if 3*x not in made:
                records.append((L,p,3*x,(x,x,x)))
                made.add(3*x)
        for x in range(2,min(p,J-1)+1):
            add(x-1,1)
        if p >= J:
            digits = []
            y = p
            while y:
                digits.append(y%J)
                y //= J
            x = digits.pop()
            for digit in reversed(digits):
                for _ in range(ell):
                    triple(x)
                    x *= 3
                if digit:
                    add(x,digit)
                    x += digit
            assert x == p
        assert records[-1][2] == p and max(made) == p
        L *= p
    assert L == lcm(*range(1,q+1))
    assert L <= 4**q
    assert 3**sum(len(a) == 3 for _,_,_,a in records) <= L
    return L,records


def inverse_checks():
    out = Counter()
    for q,J in product(range(2,121),(3,9,27)):
        M,records = chain(q,J)
        for t in range(1,q+1):
            denom = {1:t}
            for L,p,x,parents in records:
                assert sum(parents) == x
                assert all(1 <= y < p for y in parents)
                assert all(denom[L*y] == denom[L] for y in parents)
                actual = t//gcd(t,L*x)
                if x < p:
                    assert actual == denom[L]
                denom[L*x] = actual
                out["chain_steps"] += 1
            assert denom[M] == 1
        out["chains"] += 1
    return out


def rotate(a,h,P):
    h %= P
    return (a >> h) | ((a & ((1<<h)-1)) << (P-h))


def surviving(a,h,P,k):
    z = a
    for j in range(1,k):
        z &= rotate(a,j*h,P)
        if not z:
            break
    return z


def circle_checks():
    out = Counter()
    for P in range(7,68):
        for k,q in [(12,2),(14,3),(21,4),(27,6),(40,8)]:
            K = k-3*q
            assert K > 3
            for h in range(P):
                for t in range(1,q+1):
                    e,a = divmod(h*t,P)
                    if 2*a > P:
                        e += 1
                        a = P-a
                    if not a or gcd(e,t)>1:
                        continue
                    # Choose the smallest permissible omission. Any
                    # larger omission just reduces the surviving set.
                    starts = surviving((1<<(P-a))-1,h,P,k)
                    if starts:
                        assert K*a <= P
                        out["precision_cases"] += 1
    examples = []
    for k,q,P,J in [(34,3,419,3),(64,5,7879,3),(97,6,11701,9),
                    (179,9,887,3),(211,11,1009,9),(317,13,1559,3),
                    (401,16,1987,9),(503,17,2503,3)]:
        K = k-3*q
        M,rec = chain(q,J)
        assert gcd(M,P) == 1
        masks = [(1,1,q+1)] + [(L*x,len(par),K) for L,_,x,par in rec]
        S = sum(1<<x for x in range(P)
                if all((m*x%P)*b < (b-a)*P for m,a,b in masks))
        assert S.bit_count() >= P - sum((a*P+b-1)//b for _,a,b in masks)
        f = sum(1<<(M*x%P) for x in range(P) if S>>x&1)
        assert f.bit_count() == S.bit_count()
        prog = 0
        for h in range(1,P):
            inds = surviving(f,h,P,k)
            out["circle_steps"] += 1
            while inds:
                x = (inds & -inds).bit_length()-1
                inds &= inds-1
                assert x+(k-1)*h < P or x-(k-1)*(P-h) >= 0
                prog += 1
        if q <= 6:
            assert prog
        # Every chain also gets an independent positive-step test at
        # sufficiently fine resolution. On coarser grids admissibility
        # can itself force the absence of all nonconstant progressions.
        fine = 4*M*k+1
        for x in range(50):
            z = [x+i for i in range(k)]
            assert all((m*t%fine)*b < (b-a)*fine
                       for m,a,b in masks for t in z)
            assert all(M*t < fine for t in z)
            out["fine_grid_progressions"] += 1
        out["rectified_progressions"] += prog
        examples.append([k,q,P,J,M,S.bit_count(),prog])
    return out,examples


def interval_checks():
    out = Counter()
    for P in range(2,39):
        units = [u for u in range(1,P) if gcd(u,P) == 1]
        M = (P+1)//2
        for h in range(2,6):
            for d in range(1,P):
                a = gcd(d,P)
                phi = sum(gcd(i,P//a)==1 for i in range(1,P//a+1))
                assert a*phi >= len(units)
                steps = Counter((u*d)%P for u in units)
                assert len(steps) == phi and len(set(steps.values())) == 1
                by_max = Counter()
                for u in units:
                    for v in range(P):
                        z = tuple((v+j*u*d)%P for j in range(h+1))
                        if max(z) < M:
                            assert all(x-2*y+w == 0 for x,y,w in zip(z,z[1:],z[2:]))
                        by_max[max(z)] += 1
                assert sum(by_max.values()) == P*len(units)
                out["affine_maps"] += P*len(units)
                vals = 0
                for m in range(1,M+1):
                    vals += by_max[m-1]
                    assert vals == sum(n*max(0,m-h*min(s,P-s)) for s,n in steps.items())
                    assert vals*h <= m*m
                    out["survival_bounds"] += 1
    for q in range(2,36):
        for h in range(2,9):
            s = (q+1)//2
            deg = Counter()
            edges = 0
            for d in range(1,q):
                for x in range(q-h*d):
                    for y in range(x,x+h*d+1,d):
                        deg[y] += 1
                    if x+h*d < s:
                        edges += 1
            assert max(deg.values(),default=0) <= q-1
            assert 4*h*edges <= q*s
            out["fiber_bounds"] += 1
    return out


if __name__ == "__main__":
    counts = inverse_checks()
    more,samples = circle_checks()
    counts.update(more)
    counts.update(interval_checks())
    print(json.dumps({"counts":dict(counts),"samples":samples},sort_keys=True,indent=2))

