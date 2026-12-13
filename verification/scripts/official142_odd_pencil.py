"""Exact checks for the rank-one four-class exclusion at D=2u+1."""
import json
from itertools import combinations
from math import comb, isqrt, prod


def graph_check(u):
    k = 4*u+1
    labels = list(range(k))
    primes = []
    for p in range(2*u+3, k+1):
        if any(p % j == 0 for j in range(2,isqrt(p)+1)):
            continue
        primes.append(p)
        assert 2*u+2 < p <= k < 2*p
        for i in range(k-p):
            a,b = labels[i],labels[i+p]
            labels = [a if x == b else x for x in labels]
    largest = max(labels.count(x) for x in set(labels))
    assert largest > u+1
    return {"primes":primes, "largest":largest}


def cubic_moments():
    signatures = {tuple(sum(x**j for x in triple)%13 for j in (1,2,3))
                  for triple in combinations(range(13),3)}
    assert len(signatures) == comb(13,3)
    return len(signatures)


def quadratic_cases():
    for x,y in combinations(range(2,7),2):
        assert (x-4)*(y-4) != -12
    factors = [t*(t-1)*(t-7)*(t-8) for t in range(2,7)]
    assert factors == [60,120,144,120,60]
    possible = []
    for z in range(2,7):
        values = {t:f*(t-z) for t,f in zip(range(2,7),factors) if t != z}
        if z == 2:
            assert list(values.values()) == [120,288,360,240]
        if z == 6:
            assert list(values.values()) == [-240,-360,-288,-120]
        fibers = [tuple(t for t in values if values[t] == v)
                  for v in sorted(set(values.values()))]
        if all(len(f) % 2 == 0 for f in fibers):
            possible.append(z)
            assert fibers == [(2,3),(5,6)]
            (x,y),(u,v) = [(sum(f),prod(f)) for f in fibers]
            assert (x-7)*v != (u-7)*y
    assert possible == [4]
    # Exhaust all labeled tied partitions independently and test the actual rows.
    tested = 0
    for exceptional in combinations(range(9),3):
        left = sorted(set(range(9)) - set(exceptional))
        for a in combinations(left,2):
            for b in combinations(sorted(set(left)-set(a)),2):
                c = tuple(sorted(set(left)-set(a)-set(b)))
                partition = [a,b,c,exceptional]
                if any((i in f) != (i+7 in f) for f in partition for i in (0,1)):
                    continue
                rows = [[sum((-1)**(x-i)*comb(6,x-i) for x in f if i <= x <= i+6)
                        for f in partition] for i in range(3)]
                assert any(r[i]*s[j] != r[j]*s[i] for r,s in combinations(rows,2)
                           for i,j in combinations(range(4),2))
                tested += 1
    assert tested == 240
    return {"z_after_pair_test":possible,"tied_partitions":tested}


def chebyshev_check(n):
    # Rolling integer coefficients in ascending powers of x.
    prev,cur = [1],[0,1]
    for u in range(2,n+1):
        poly = [0]+[2*a for a in cur]
        for j,a in enumerate(prev):
            poly[j] -= a
        assert poly[-1] == 2**(u-1)
        assert sum(poly) == 1 and sum((-1)**j*a for j,a in enumerate(poly)) == (-1)**u
        # (x^2-1)T''+xT'-u^2 T=0
        for j,a in enumerate(poly):
            assert (j*j-u*u)*a == ((j+2)*(j+1)*poly[j+2] if j+2 <= u else 0)
        prev,cur = cur,poly
    # The elementary tail inequality is increasing from u=17.
    assert 22*22 < 10*7*7
    assert 17**2-15*17-20 > 0 and 2*17-15 > 0
    return n


if __name__ == "__main__":
    graph = {u:graph_check(u) for u in range(4,17)}
    assert [row["largest"] for row in graph.values()] == [6,8,8,12,14,14,18,16,20,24,26,24,28]
    print(json.dumps({"graph":graph,"u3_signatures":cubic_moments(),
                      "u2_cases":quadratic_cases(),"chebyshev_through":chebyshev_check(128)},
                     sort_keys=True))
