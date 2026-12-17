"""Exact hard-core derivative and degree comparison on small intervals."""
from collections import Counter, defaultdict
from math import comb
from check_large_k import bits, subsets
import json


def check(n,k,r,s,count):
    W = (1<<n)-1
    h = k-1
    Q = comb(k,2)
    # Activity z=r/s. Bernoulli probability w=r/(r+s).
    H = [sum(1<<(x+i*d) for i in range(k))
         for d in range(1,n) for x in range(n-h*d)]
    counts = Counter()
    m = 0
    Z = Zd = occ = energy = 0
    leaves = 0
    for W0 in subsets(W):
        degrees = Counter()
        for e in H:
            if e&W0 == e:
                for v in bits(e):
                    degrees[v] += 1
        a = W0.bit_count()
        if max(degrees.values(),default=0)*r**h <= (r+s)**h:
            m = max(m,a)
        if degrees:
            continue
        X = W0
        wt = r**a*s**(n-a)
        Z += wt
        Zd += a*wt
        U = W
        for e in H:
            diff = e&~X
            if diff.bit_count() == 1:
                U &= ~diff
        assert X&U == X
        occ += wt*U.bit_count()
        energy += wt*sum(e&U == e for e in H)
        counts[a] += 1
        leaves += 1
    assert Z == sum(c*r**a*s**(n-a) for a,c in counts.items())
    assert occ*r == Zd*(r+s)
    assert energy*r**h <= Q*(r+s)**h*(n*Z-occ)
    assert Z**k >= (r+s)**((k-1)*m)*s**(n*k-(k-1)*m)
    count["independent_inputs"] += leaves
    count["derivative_identities"] += 1
    count["energy_bounds"] += 1
    count["bernoulli_pressure_bounds"] += 1


if __name__ == "__main__":
    count = Counter()
    for n in range(1,11):
        for k in range(3,8):
            for r,s in [(1,7),(1,2),(4,5),(1,1),(5,4),(2,1),(7,1)]:
                check(n,k,r,s,count)
    print(json.dumps(dict(count),sort_keys=True,indent=2))

