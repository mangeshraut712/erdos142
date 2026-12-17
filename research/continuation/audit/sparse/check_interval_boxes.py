"""Finite exact checks of the interval-to-cube comparison."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from math import gcd, prod, isqrt
import json


def convolution(a,b):
    z = Counter()
    for i,n in a.items():
        for j,m in b.items():
            z[i+j] += n*m
    return z


def power_sum(a,n):
    z = Counter({0:1})
    for _ in range(n):
        z = convolution(z,a)
    return z


def steps():
    stats = Counter()
    for h in range(2,7):
        for m in range(h,3*h+3):
            j = (m-1)//h
            counts = Counter({z:m-h*abs(z) for z in range(-j,j+1)})
            t = sum(counts.values())
            assert t*h == m*m + m%h*(h-m%h)
            stats["step_identities"] += 1
            ratio = Q(0)
            r = (3*m)//2
            dots = Counter()
            for u in product(counts,repeat=3):
                L = prod(counts[v] for v in u)
                if not any(u):
                    continue
                a = gcd(*u)
                ratio += Q(a*L,max(map(abs,u)))
                dist = Counter({0:1})
                for v in u:
                    dist = convolution(dist,Counter(x*v for x in range(-r,r+1)))
                # The finite factor (1+j/(2r+1))^2 replaces the exponential.
                z = max(map(abs,u))//a
                assert max(dist.values())*z <= (2*r+1+z)**2
                for val,n in dist.items():
                    dots[val] += n*L
                stats["direction_laws"] += 1
            assert ratio*m <= 53*h*t**3
            if m >= 2*h:
                mass = (t**3-m**3)*(2*r+1)**3
                assert sum(dots.values()) == mass
                assert max(dots.values())*m*(2*r+1) <= 200*h*mass
                stats["active_laws"] += 1
                if m <= 9:
                    for blocks in range(1,4):
                        active = power_sum(dots,blocks)
                        peak = max(active.values())
                        refined = 10*max(dots.values())*mass**(blocks-1)
                        assert peak**2*blocks <= refined**2
                        stats["active_convolutions"] += 1
            for d in range(2,6):
                for u in product(counts,repeat=d):
                    value = sum(v*(j+1)**i for i,v in enumerate(u))
                    assert bool(value) == any(u)
                    stats["reverse_steps"] += 1
    return stats


def chains():
    stats = Counter()
    for J in range(2,8):
        chains = [[()]]
        for n in range(1,6):
            new = []
            for c in chains:
                a,b = len(c),J
                for e in range(min(a,b)):
                    row = [c[i] + (e,) for i in range(a-e)]
                    col = [c[a-e-1] + (j,) for j in range(e+1,b)]
                    chain = row+col
                    assert sum(chain[0])+sum(chain[-1]) == n*(J-1)
                    for u,v in zip(chain,chain[1:]):
                        assert sum(v)-sum(u) == 1
                        assert all(x <= y for x,y in zip(u,v))
                    new.append(chain)
            chains = new
            sites = [v for c in chains for v in c]
            assert len(set(sites)) == len(sites) == J**n
            mass = Counter(map(sum,sites))
            assert max(mass.values()) == len(chains) == mass[n*(J-1)//2]
            assert len(chains)**2*n <= 25*J**(2*n-2)
            stats["chain_partitions"] += 1
            stats["symmetric_chains"] += len(chains)
    return stats


def exact_pullback():
    m,n,D,R,h = 3,8,3,1,2
    points = list(product(range(m),repeat=D))
    edges = []
    for x in points:
        for y in points:
            if x == y:
                continue
            u = tuple(b-a for a,b in zip(x,y))
            z = tuple(a + h*v for a,v in zip(x,u))
            if min(z) >= 0 and max(z) < m:
                edges.append((x,y,z))
    def dot(w,x):
        return sum(a*b for a,b in zip(w,x))
    starts = Counter()
    triples = Counter()
    step_law = Counter()
    for w in product(range(-R,R+1),repeat=D):
        coords = {v:dot(w,v) for v in points}
        for x,y,z in edges:
            step_law[coords[y]-coords[x]] += 1
        for b in range(-D*m*R,n+D*m*R):
            images = {v:b+x for v,x in coords.items()}
            for x in images.values():
                if x in range(n):
                    starts[x] += 1
            for x,y,z in edges:
                vals = images[x],images[y],images[z]
                if min(vals) >= 0 and max(vals) < n:
                    triples[vals] += 1
    assert len(starts) == n
    assert set(starts.values()) == {m**D*(2*R+1)**D}
    for mask in range(1,1<<n):
        a = {i for i in range(n) if mask>>i&1}
        got = sum(v for key,v in triples.items() if set(key) <= a)
        expected = sum(step_law[y-x] for x in a for y in a if 2*y-x in a)
        assert got == expected
    return {"small_pullback_subsets":2**n-1,
            "ordered_cube_edges":len(edges),
            "constant_step_images":step_law[0]}


if __name__ == "__main__":
    stats = steps()
    stats.update(chains())
    stats.update(exact_pullback())
    print(json.dumps(dict(stats),indent=2,sort_keys=True))

