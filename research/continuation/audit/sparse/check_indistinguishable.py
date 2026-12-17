"""Finite parity, assignment and exact arithmetic checks for indistinguishable.tex.
The tiny host here has its hypotheses checked directly. It is too small for
the asymptotic constants. It tests the maps, not the size of the limit gap.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
import json


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length()-1
        x ^= low


def choose_mask(n,r):
    return (sum(1<<i for i in indices) for indices in combinations(range(n),r))


def small_masks(n,k):
    for i in range(k+1):
        yield from choose_mask(n,i)


def host():
    # Heawood graph from the order-seven cyclic difference set.
    ed = [(x,7+(x+i)%7) for x in range(7) for i in (0,1,3)]
    n = 14
    by_site = defaultdict(list)
    for e,(x,y) in enumerate(ed):
        by_site[x].append(e)
        by_site[y].append(e)
    U = {(x,e):i+1 for x in range(n) for i,e in enumerate(by_site[x])}
    assert all(len(by_site[x]) == 3 for x in range(n))
    rows = [(U[x,e]<<(2*x)) | (U[y,e]<<(2*y)) for e,(x,y) in enumerate(ed)]
    return n, ed, U, rows


def labels(T):
    coords = tuple(bits(T))
    for assignment in product(range(4),repeat=len(coords)):
        yield sum(val<<(2*x) for val,x in zip(assignment,coords))


def dot(A,x):
    return (A&x).bit_count()&1


def proper_map_checks(out):
    n,ed,U,rows = host()
    mask_n = (1<<n)-1
    both = [(1<<x)|(1<<y) for x,y in ed]
    # All right sides sum to one, while all rows sum to zero.
    s = 0
    for row in rows:
        s ^= row
    assert s == 0
    assert all(row for row in rows)
    incident = [[e for e,B in enumerate(both) if B>>x&1] for x in range(n)]
    for T in range(mask_n):
        # Reverse 2-degenerate order gives a translation solving all
        # equations whose endpoints are both in T.
        left = T
        path = []
        while left:
            for x in bits(left):
                local = [e for e in incident[x] if both[e]&~left == 0]
                if len(local) <= 2:
                    break
            else:
                raise AssertionError("proper induced graph has a cubic component")
            path.append((x,local))
            left ^= 1<<x
        z = 0
        for x,local in reversed(path):
            t = [z+(b<<(2*x)) for b in range(4)
                 if all(dot(rows[e],z+(b<<(2*x))) == (e==0) for e in local)]
            assert len(t) == 4>>len(local)
            z = t[0]
        for e,(x,y) in enumerate(ed):
            if both[e]&~T:
                continue
            assert dot(rows[e],z) == (e==0)
            X = z>>(2*x)&3
            Y = z>>(2*y)&3
            for i,j in product(range(4),repeat=2):
                r = dot(U[x,e],i)^dot(U[y,e],j)
                r1 = dot(U[x,e],i^X)^dot(U[y,e],j^Y)^(e==0)
                assert r == r1
                out["gauge_pairs"] += 1
        out["proper_subsets"] += 1
    # The two maxima of the compatibility graphs are n and n-1.


def character_checks(out):
    n,ed,U,rows = host()
    blocks = sum(1<<(2*i) for i in range(n))
    # Enumerate every combination of the 21 rows by a Gray code.
    # Their only dependence is the sum of all the rows, so the
    # representatives with at most ten edges are unique.
    R = {}
    Rs = defaultdict(list)
    r = 0
    for j in range(1<<len(rows)):
        if j:
            r ^= rows[(j&-j).bit_length()-1]
        F = j^(j>>1)
        if F.bit_count() > 10:
            continue
        supp = (r|(r>>1))&blocks
        size = supp.bit_count()
        if F:
            assert 4*size > F.bit_count()
        out["row_expansions"] += 1
        if size <= 4:
            assert r not in R
            R[r] = F
            T = sum(1<<(x//2) for x in bits(supp))
            Rs[T].append(r)
    assert R[0] == 0
    # Directly test linearity and the signed affine-character law
    # for every set of at most four blocks, including closure away
    # from the conservative asymptotic constants.
    local = {}
    for T in small_masks(n,4):
        rows_T = []
        S = T
        while True:
            rows_T.extend(Rs.get(S,[]))
            if not S:
                break
            S = (S-1)&T
        for a,b in product(rows_T,repeat=2):
            assert R[a^b] == R[a]^R[b]
            out["representative_sums"] += 1
        law = [x for x in labels(T) if all(dot(a,x)==R[a]&1 for a in rows_T)]
        assert len(law)*len(rows_T) == 4**T.bit_count()
        for x in bits(T):
            S = T^(1<<x)
            projected = Counter(y&~(3<<(2*x)) for y in law)
            assert set(projected) == set(local[S])
            assert len(set(projected.values())) == 1
            out["consistent_projections"] += 1
        local[T] = law
        out["local_laws"] += 1
    chars = [a for T in small_masks(n,2) for a in labels(T)
             if all(a>>(2*x)&3 for x in bits(T))]
    assert len(set(chars)) == len(chars) == 862
    # Construct and verify the claimed elementary Gram decomposition.
    gram = {}
    for a in chars:
        if a in gram:
            continue
        for b in chars:
            if a^b in R:
                assert b not in gram
                gram[b] = (a,(-1)**(R[a^b]&1))
    assert len(gram) == len(chars)
    for a,b in product(chars,repeat=2):
        l,u = gram[a]
        m,v = gram[b]
        expected = (-1)**(R[a^b]&1) if a^b in R else 0
        assert u*v*(l==m) == expected
        out["gram_entries"] += 1
    out["gram_rank"] = len({a for a,_ in gram.values()})


def free_label(i):
    return 1+sum(3**j for j in bits(i))


def paths(side):
    n,ed,U,rows = host()
    ordered = []
    for x in range(n):
        for b,c in product(range(4),repeat=2):
            if b != c:
                ordered.append((x,b,x,c))
    for e,(x,y) in enumerate(ed):
        for b,c in product(range(4),repeat=2):
            if dot(U[x,e],b)^dot(U[y,e],c) != (side&(e==0)):
                ordered.append((x,b,y,c))
                ordered.append((y,c,x,b))
    assert len(set(ordered)) == len(ordered) == 504
    return ordered


def arithmetic_check(k,side,out):
    n = 14
    h = k-1
    xy = [free_label(x) for x in range(n)]
    ordered = paths(side)
    tags = [(xy[y]-xy[x],b,c) for x,b,y,c in ordered]
    code = {p:free_label(i) for i,p in enumerate(sorted(set(tags)))}
    # Repeated shifts exercise the collision tests.
    assert len(code) < len(ordered)//2
    base = 2*h+3
    payload_base = 2*h*max(xy)+3
    tag_base = 2*h*max(code.values())+3
    def corner(x,i,j):
        return 1+h*(xy[x] + payload_base*(i + tag_base*base**j))
    sites = {corner(x,0,b) for x,b in product(range(n),range(4))}
    expected = set()
    for (x,b,y,c),tag in zip(ordered,tags):
        u = code[tag]
        ends = (corner(x,0,b),corner(x,u,4),corner(y,u,5),corner(y,0,c))
        assert ends[0] < ends[1] < ends[2] and ends[3] < ends[2]
        for a,z in zip(ends,ends[1:]):
            a,z = sorted((a,z))
            d,r = divmod(z-a,h)
            assert d and not r
            word = tuple(a+j*d for j in range(k))
            expected.add(word)
            sites.update(word)
    m = len(sites)
    assert m == 4*n+(3*k-4)*len(ordered)
    assert len(expected) == 3*len(ordered)
    total = Counter(x for word in expected for x in word)
    assert max(total.values()) == 18
    recovered = set()
    ordered_sites = sorted(sites)
    maximum = ordered_sites[-1]
    trials = 0
    for i,x in enumerate(ordered_sites):
        for y in ordered_sites[i+1:]:
            d = y-x
            if x+h*d > maximum:
                break
            trials += 1
            if x+2*d in sites:
                word = tuple(x+j*d for j in range(k))
                if all(y in sites for y in word):
                    recovered.add(word)
    assert recovered == expected
    out["tested_pairs"] += trials
    out["intended_progressions"] += len(expected)
    for i,word in enumerate(sorted(recovered)):
        assert word == tuple(sorted(word))
    return [k,side,len(ordered),len(code),m,maximum,(3*k-5)*len(ordered)+n-side]


def path_checks(out):
    for k in range(3,8):
        h = k-1
        cap = 3*k-4
        mask = [(1<<k)-1]
        mask += [mask[0]<<h,mask[0]<<(2*h)]
        for a,b in product(range(2),repeat=2):
            best = 0
            for m in range(1<<cap):
                T = a+(m<<1)+(b<<(3*h))
                if all(T&e != e for e in mask):
                    best = max(best,m.bit_count())
                out["path_masks"] += 1
            assert best == cap-1-a*b


if __name__ == "__main__":
    counts = Counter()
    proper_map_checks(counts)
    character_checks(counts)
    path_checks(counts)
    examples = [arithmetic_check(k,side,counts) for k in (3,4,5) for side in (0,1)]
    print(json.dumps({"counts":dict(counts),"samples":examples},sort_keys=True,indent=2))

