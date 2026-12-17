"""Exact finite tests for the torus obstruction and triangle construction.
Run from the private directory using python3 -B certificates/torus_transfer.py.
Only Python's standard library is used. The examples do not test asymptotic
constants emerging from the probabilistic thinning argument.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import prod, gcd
import json

stats = Counter()

def apfree_tags(k):
    # All base-three integers with only digits 0 and 1, plus one.
    def val(n):
        u = 1
        p = 1
        while n:
            if n % 2: u += p
            n //= 2
            p *= 3
        return u
    return [val(n) for n in range(k)]

def greedy(values):
    # Deliberately different coloring for the small finite ranges.
    groups = []
    colors = {}
    for z in sorted(set(values)):
        for c, group in enumerate(groups):
            if all(2*y-z not in group for y in group): break
        else:
            c = len(groups)
            groups.append(set())
        groups[c].add(z)
        colors[z] = c
    return colors

def grid(primes, lift):
    M = prod(primes)
    keep = {}
    # In the lifted model both sheets of the same subset of [0,1) are
    # admitted. In the single-sheet model we use a larger subset of [0,2).
    # The translated quadratic plus hinge has common curvature on each box.
    for x in range(M):
        t = [F(4*(x%p),p) for p in primes]
        u = [v%2 for v in t] if lift else t
        bound = 1 if lift else 2
        if any(v>=bound or F(2,5)*bound<v<F(3,5)*bound for v in u): continue
        V = sum(2*v*v+max(0, (v-F(bound,2))*F(19,7)) for v in u)
        keep[x] = V
    H = {x: v//F(1, 15*max(primes)**2) for x,v in keep.items()}
    theta = F(1, 15*max(primes)**2)
    radius = F(1,5)
    assert 16*theta < radius**2
    inv2 = pow(2,-1,M)
    for x,z in combinations(keep,2):
        y = (x+z)*inv2%M
        if y not in keep: continue
        dist = sum(F(4*min((x-z)%p,(z-x)%p),p)**2 for p in primes)
        defect = keep[x]+keep[z]-2*keep[y]
        assert defect >= dist
        if dist < radius**2:
            stats['close_midpoints'] += 1
            assert defect == dist
        di = H[x]+H[z]-2*H[y]
        assert di>0 and abs(di*theta-defect)<2*theta
        stats['modular_midpoints'] += 1
        if lift and any(abs((4*(x%p)+4*(z%p)-8*(y%p))//p) == 4 for p in primes):
            stats['centers_across_lifts'] += 1
    stats['grid_points'] += len(keep)
    return M,keep,H,theta,radius

def graph(primes,lift):
    M,V,H,theta,radius = grid(primes,lift)
    shifts = {1,2,3,5,11,16,21,M//3,M//2}
    edges = [(x,(x+h)%M,h) for h in sorted(shifts) for x in V if (x+h)%M in V]
    # Choose several shifts with many repeated increments as well.
    scores = []
    for h in range(1, M//2+1):
        if h in shifts: continue
        start = [x for x in V if (x+h)%M in V]
        buckets = Counter(H[(x+h)%M]-H[x] for x in start)
        if buckets: scores.append((max(buckets.values()),len(start),h))
    for _,__,h in sorted(scores,reverse=True)[:2]:
        edges.extend((x,(x+h)%M,h) for x in V if (x+h)%M in V)
    colors = greedy(H[y]-H[x] for x,y,h in edges)
    ids = {}
    byshift = defaultdict(dict)
    for x,y,h in edges:
        w = H[y]-H[x]
        ident = h, (8*theta*w)//(radius**2), w%8, colors[w]
        byshift[h][x] = ids.setdefault(ident,len(ids))
    for h,xs in byshift.items():
        for x,z in combinations(xs,2):
            y = ((x+z)*pow(2,-1,M)) % M
            if y not in xs: continue
            stats['horizontal_candidates'] += 1
            w = [H[(a+h)%M]-H[a] for a in (x,y,z)]
            if H[x]+H[(z+h)%M] == H[y]+H[(y+h)%M] or H[z]+H[(x+h)%M] == H[y]+H[(y+h)%M]:
                stats['spurious_uncolored_heights'] += 1
                assert len({xs[x],xs[y],xs[z]})>1
            if xs[x]==xs[y]==xs[z]:
                stats['monochromatic_horizontal_triples'] += 1
                if abs(w[0]+w[2]-2*w[1]) < 4:
                    assert w[0]==w[1]==w[2]
    tags = apfree_tags(len(ids))
    return M,H,[(x,y,tags[byshift[h][x]]) for x,y,h in edges]

def arithmetic(M,H,edges,k,classic=False):
    l = k-1
    assert gcd(l,M)==1 and edges
    R = max(tag for _,_,tag in edges)
    labels, expected = set(),set()
    def code(i,j,u,v,h):
        if classic:
            assert l==2
            # A triangular linear map collapses the two header coordinates
            # to the six first-row integers of the independent 3-AP proof.
            code0 = (i+5*j) + 21*(u+(2*l*R+1)*(v+(2*l*M+1)*h))
        else:
            code0 = i+(2*l+1)*(j+(2*l+1)*(u+(2*l*R+1)*(v+(2*l*M+1)*h)))
        return code0+1
    for x in H: labels.add(code(0,0,0,l*x,l*H[x]))
    for x,y,u in edges:
        for row in (
            [code(i,0,i*u,l*x,l*H[x]) for i in range(k)],
            [code(0,i,i*u,l*y,l*H[y]) for i in range(k)],
            [code(l-i,i,l*u,(l-i)*x+i*y,(l-i)*H[x]+i*H[y]) for i in range(k)],
        ):
            row.sort()
            assert len({z-v for v,z in zip(row,row[1:])})==1
            expected.add(tuple(row))
            labels.update(row)
    assert len(labels)==len(H)+(3*k-4)*len(edges)
    assert len(expected)==3*len(edges)
    actual = set()
    # Exhaust endpoint pairs. This works regardless of label order in a row.
    for x,y in combinations(sorted(labels),2):
        if (y-x)%l: continue
        step = (y-x)//l
        if x+step not in labels: continue
        candidate = tuple(range(x,y+1,step))
        if all(z in labels for z in candidate):
            actual.add(candidate)
    assert actual==expected
    stats['label_pairs'] += len(labels)*(len(labels)-1)//2
    stats['integer_progressions'] += len(actual)
    stats['models'] += 1
    stats['labels'] += len(labels)
    stats['k'+str(k)+'_models'] += 1

def walks():
    for L in range(2,35):
        for r in sorted({1,max(1,L//5),L//2}):
            def q(t):
                return max(0,r+1-abs(t))
            def cyclic(t):
                return q(min(t%(2*L),(-t)%(2*L)))
            for x in range(L):
                # Independent construction by differences and folding a cycle.
                counts = Counter()
                for a in range(r+1):
                    for b in range(r+1):
                        z=(x+a-b)%(2*L)
                        counts[min(z,2*L-1-z)] += 1
                for y in range(L):
                    t=cyclic(y-x)+cyclic(y+x+1)
                    assert t==counts[y] and t<=2*q(y-x)
                    if r<=x<L-r: assert t==q(y-x)
                    stats['folded_entries'] += 1

def run():
    walks()
    for ps in [(43,),(79,),(257,),(7,23),(11,31),(17,37)]:
        for lift in (True,False):
            M,H,edges = graph(ps,lift)
            # Bound the exhaustive test size without truncating any model's
            # own induced progression relation.
            edges = edges[:180]
            for k in range(3,8):
                if gcd(M,k-1)==1: arithmetic(M,H,edges,k)
            arithmetic(M,H,edges,3,True)
    assert stats['spurious_uncolored_heights']>0
    assert stats['centers_across_lifts']>0
    print(json.dumps(stats,indent=2,sort_keys=True))
if __name__=='__main__': run()
