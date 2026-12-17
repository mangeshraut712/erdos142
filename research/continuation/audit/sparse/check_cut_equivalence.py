"""Small exact checks for the cut, routing and low-degree transformations.

The instances exercise mixed positions, stationary steps, repeated colors
and overlapping witnesses. They do not assert existence of large expanders.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from functools import lru_cache
from math import comb
from random import Random
import json


def bits(x):
    while x:
        f = x & -x
        yield f.bit_length()-1
        x ^= f


def free_code(x):
    return 1+sum(3**j for j in bits(x))


def carrier(k):
    h = k-1
    W = range(2*h+1)
    words = [tuple(x+a*d for a in range(k)) for d in (1,2)
             for x in W if x+h*d in W]
    links = []
    for i,j in product(range(k),repeat=2):
        if i == j:
            continue
        links.append((words[(i+j)%k],i,j))
        links.append((words[-1],i,j))
    for x in W:
        links.append(((x,)*k,0,h))
    rng = Random(221077+k)
    rng.shuffle(links)
    # Group up to three incidences into a graph vertex at each site.
    uses = Counter()
    vertices = defaultdict(list)
    assigned = []
    pairs = set()

    def available(x):
        ids = [v for v in vertices[x] if uses[v] < 3]
        rng.shuffle(ids)
        return ids+[(x,len(vertices[x]))]

    for w,i,j in links:
        x,y = w[i],w[j]
        left = next(iter(available(x)))
        if not uses[left]:
            vertices[x].append(left)
        right = next(v for v in available(y) if v != left and
                     (left,v) not in pairs and (v,left) not in pairs)
        if not uses[right]:
            vertices[y].append(right)
        pairs.add((left,right))
        assigned.append((w,i,j,left,right,uses[left],uses[right]))
        uses[left] += 1
        uses[right] += 1
    assert max(uses.values()) == 3
    assert len(assigned) == len(pairs)
    assert all((i,j) in {(i0,j0) for _,i0,j0,*_ in assigned}
               for i,j in product(range(k),repeat=2) if i != j)
    return assigned,sorted(uses)


def numerical(k,bundle,out):
    h = k-1
    assigned,vertices = carrier(k)
    offsets = [0,40,120]
    # The three copies of [0,2h] have no progression spanning copies.
    W = {z+x for z in offsets for x in range(2*h+1)}
    for x,y in combinations(sorted(W),2):
        if x+2*(y-x) in W:
            assert x//40 == y//40 == (x+2*(y-x))//40
    vi = {v:i for i,v in enumerate(vertices)}
    types = {(i,j) for _,i,j,*_ in assigned}
    ti = {t:i for i,t in enumerate(sorted(types))}
    base = 2*h+3
    tags = {link:free_code(i) for i,link in enumerate(sorted(assigned))}
    B = 2*h*h+3
    label_base = base**len(vi)
    type_base = base**len(ti)
    tag_base = 2*h*max(tags.values())+3
    def enc(y,w,v,typ,z,u,x):
        n = y*B+w
        n = n*label_base+(h-y)*base**vi[v]
        n = n*type_base+y*base**ti[typ]
        n = n*B+(h-y)*z*bundle
        n = n*tag_base+y*u
        return 1+n*(2*max(W)+3)+x
    S = set()
    expected = set()
    for shift in offsets:
        for v in vertices:
            bundleword = tuple(enc(0,0,v,(0,1),z,0,shift+v[0])
                               for z in range(k))
            S.update(bundleword)
            if bundle:
                expected.add(bundleword)
        for link in assigned:
            w,i,j,b,c,z,z1 = link
            typ = (i,j)
            u = tags[link]
            middle = tuple(enc(h,h*a,b,typ,0,u,shift+w[a])
                           for a in range(k))
            arms = [tuple(enc(y,y*a,v,typ,r,u,shift+w[a])
                          for y in range(k)) for a,v,r in ((i,b,z),(j,c,z1))]
            assert middle[i] == arms[0][-1] and middle[j] == arms[1][-1]
            for e in [middle]+arms:
                assert e[1] > e[0]
                assert all(e[a] == e[0]+a*(e[1]-e[0]) for a in range(k))
                expected.add(e)
                S.update(e)
    assert len(S) == len(offsets)*((k if bundle else 1)*len(vertices)
                                   +(3*k-4)*len(assigned))
    assert len(expected) == len(offsets)*(len(vertices)*bundle+3*len(assigned))
    degree = Counter(x for e in expected for x in e)
    assert max(degree.values()) == (2 if bundle else 3)
    # Enumerate candidate endpoints with integral step, irrespective of tags.
    buckets = defaultdict(list)
    for x in S:
        buckets[x%h].append(x)
    actual = set()
    for bucket in buckets.values():
        out["numerical_endpoint_pairs"] += comb(len(bucket),2)
        for x,y in combinations(sorted(bucket),2):
            step = (y-x)//h
            if x+step in S and all(x+i*step in S for i in range(2,h)):
                actual.add(tuple(x+i*step for i in range(k)))
    assert actual == expected
    out["recovered_progressions"] += len(actual)
    return [k,bundle,len(vertices),len(assigned),len(S),len(actual),max(S).bit_length()]


def tree_and_paths(out):
    # Depth two, one prefix slot bit and one suffix bit.
    tree = []
    for j in range(1,7):
        parent = (j-1)//2
        middle = 6+j
        tree.extend([(parent,middle),(middle,j)])
    masks = [(1<<a)|(1<<b) for a,b in tree]
    profile = {}
    for S in range(1<<13):
        if any(S&e == e for e in masks):
            continue
        leaves = S>>3&15
        profile[leaves] = max(profile.get(leaves,0),S.bit_count())
        if S.bit_count() > 6:
            assert S == 127
        out["tree_sets"] += 1
    assert profile[0] == 6 and profile[15] == 7
    # Verify permutation of suffixes and inserted nodes.
    for f,g in product(range(2),repeat=2):
        pi = list(range(13))
        for j in range(4):
            u = 3+j
            target = 3+(j^(g if j//2 else f))
            pi[u] = target
            pi[6+u] = 6+target
        assert sorted((pi[a],pi[b]) for a,b in tree) == sorted(tree)
        out["tree_permutations"] += 1
    # Any subset of the four port pairs can cause losses.
    for pairs in range(16):
        best = max(u+v-(A&B&pairs).bit_count()
                   for A,u in profile.items() for B,v in profile.items())
        assert best == 12+2-bool(pairs)
        out["combined_trees"] += 1
    for p in range(1,8):
        for a,b in product(range(2),repeat=2):
            best = 0
            for y in range(1<<(2*p)):
                x = a+(y<<1)+(b<<(2*p+1))
                if not (x&(x>>1)):
                    best = max(best,y.bit_count())
                out["path_masks"] += 1
            assert best == p-a*b


def components(adj,mask):
    while mask:
        A = mask&-mask
        left = A
        while left:
            f = left&-left
            left ^= f
            new = adj[f.bit_length()-1]&mask&~A
            A |= new
            left |= new
        yield A
        mask ^= A


def matching(out):
    for n in range(7):
        pairs = list(combinations(range(n),2))
        for F in range(1<<len(pairs)):
            adj = [0]*n
            for i in bits(F):
                x,y = pairs[i]
                adj[x] |= 1<<y
                adj[y] |= 1<<x
            @lru_cache(None)
            def nu(A):
                if not A:
                    return 0
                i = (A&-A).bit_length()-1
                R = A^(1<<i)
                return max([nu(R)]+[1+nu(R^(1<<j)) for j in bits(adj[i]&R)])
            opt = -n-1
            for X in range(1<<n):
                R = ((1<<n)-1)^X
                val = sum(c.bit_count()%2 for c in components(adj,R))-X.bit_count()
                if val > opt or (val == opt and X.bit_count() > winner.bit_count()):
                    opt,winner = val,X
                out["matching_cuts"] += 1
            assert n-2*nu((1<<n)-1) == opt
            for C in components(adj,((1<<n)-1)^winner):
                assert C.bit_count()%2
                for v in bits(C):
                    assert 2*nu(C^(1<<v)) == C.bit_count()-1
                    out["factor_critical"] += 1
            out["graphs"] += 1


def walk(out):
    # Exact integer verification of the local Rayleigh bound on path powers.
    for n in range(3,11):
        for support_limit in range(1,n):
            adj = [sum(1<<j for j in range(n) if abs(i-j)==1) for i in range(n)]
            d = 2
            # Expansion with epsilon=1/support_limit on any proper path set.
            for S in range(1,1<<n):
                A = S
                weights = [S>>i&1 for i in range(n)]
                for p in range(1,8):
                    for i in list(bits(A)):
                        A |= adj[i]
                    if A.bit_count() > support_limit:
                        break
                    weights = [(2*d-adj[i].bit_count())*weights[i]
                               +sum(weights[j] for j in bits(adj[i])) for i in range(n)]
                    den = 4*d*d*support_limit*support_limit
                    lhs = sum(weights[i] for i in bits(S))
                    assert lhs*(den**p) <= (den-1)**p*(2*d)**p*S.bit_count()
                    out["walk_powers"] += 1


if __name__ == "__main__":
    counts = Counter()
    tree_and_paths(counts)
    walk(counts)
    matching(counts)
    models = [numerical(k,b,counts) for k in (3,4,5,6) for b in (0,1)]
    print(json.dumps(dict(counts=dict(counts),models=models),indent=2,sort_keys=True))

