"""Exhaustive small checks of the integer realization in arithmetic_gap.tex.

The actual asymptotic graph is chosen probabilistically. These tests verify
the exact digit mechanism on full small hosts and on selected odd cycles.
All calculations use integer arithmetic, including the half-unit LP loads.
"""
from collections import Counter, defaultdict
from itertools import permutations, combinations, product
from math import factorial, prod
import json

if not __debug__:
    raise SystemExit("Assertions required")


def host(q,s,l):
    h = q*s
    words = sorted(set(permutations([i for i in range(q) for _ in range(s)])))
    assert len(words) == factorial(h)//factorial(s)**q
    neighbors = {x:[] for x in words}
    for x,y in combinations(words,2):
        if sum((a-b)**2 for a,b in zip(x,y)) == 2:
            neighbors[x].append(y)
            neighbors[y].append(x)
            # Recover the displacement using the independent integer tag.
            c = lambda v: sum((j+2*h*j*j)*a for j,a in enumerate(v,1))
            pairs = [(i,j) for i in range(1,h+1) for j in range(1,h+1)
                     if i-j+2*h*(i*i-j*j) == c(x)-c(y)]
            assert len(pairs) == 1
            ii,jj = pairs[0]
            assert tuple(a-b for a,b in zip(x,y)) == tuple(
                (i==ii)-(i==jj) for i in range(1,h+1))
    d = (q-1)*s*s
    assert all(len(v)==d for v in neighbors.values())
    cliques = defaultdict(set)
    for x in words:
        for i,a in enumerate(x):
            if a+1 < q:
                key = (a, tuple(None if j==i or v==a+1 else v for j,v in enumerate(x)))
                cliques[key].add(x)
    edges = Counter(tuple(sorted((x,y))) for clique in cliques.values()
                    for x,y in combinations(clique,2))
    assert all(len(clique)==s+1 for clique in cliques.values())
    assert set(edges.values())=={1}
    assert set(edges)=={(x,y) for x in words for y in neighbors[x] if x<y}
    vertices = list(product(range(3), product(words, repeat=l)))
    lookup = {v:i for i,v in enumerate(vertices)}
    graph = []
    for i,(color,x) in enumerate(vertices):
        for j in range(color+1,3):
            for y in product(*(neighbors[block] for block in x)):
                graph.append((i,lookup[(j,y)]))
    assert len(graph)==len(vertices)*d**l
    return vertices,graph,len(cliques)


def encode(vertices,q,s,l,tag=True,square=True,base_override=None):
    h = q*s
    C = (q-1)*h*(h+2*h**3)
    def triple(i,value):
        return [value if j==i else 0 for j in range(3)]
    def digits(v):
        i,blocks=v
        out = [(9,u) for u in triple(i,2)]
        if tag:
            for x in blocks:
                value = sum((j+2*h*j*j)*a for j,a in enumerate(x,1))
                assert 0 <= value <= C
                out += [(8*C*C+1,u) for u in triple(i,2*value)]
                if square:
                    out += [(8*C*C+1,u) for u in triple(i,2*value*value)]
        out += [((base_override or 2*q-1),u) for x in blocks for u in x]
        assert all(0<=u<b and b%2 for b,u in out)
        return out
    labels = []
    N = prod(b for b,u in digits(vertices[0]))
    for v in vertices:
        y = 0
        for b,u in reversed(digits(v)):
            y = y*b+u
        assert 0<=y<N
        labels.append(y+1)
    assert len(set(labels))==len(vertices)
    assert len({y%2 for y in labels})==1
    return labels,N


def check_model(vertices,graph,q,s,l,required=True,**opts):
    labels,N = encode(vertices,q,s,l,**opts)
    mids = [(labels[x]+labels[y])//2 for x,y in graph]
    sites = labels+mids
    if len(set(sites)) != len(sites):
        assert not required
        return {"kind":"collision","duplicated":len(sites)-len(set(sites))}
    membership = set(sites)
    prescribed = {tuple(sorted((labels[x],labels[y],mid))) for (x,y),mid in zip(graph,mids)}
    assert len(prescribed)==len(graph)
    actual = set()
    for x,z in combinations(sorted(sites),2):
        if (x+z)%2==0 and (x+z)//2 in membership:
            actual.add((x,(x+z)//2,z))
    assert prescribed <= actual
    if prescribed != actual:
        assert not required
        return {"kind":"extra_APs","extra":len(actual-prescribed)}
    counts = Counter(x for a in actual for x in a)
    assert all(counts[x]==1 for x in mids)
    return dict(kind="exact",vertices=len(vertices), edges=len(graph), sites=len(sites),
                ambient_digits=len(str(N)), pairs=len(sites)*(len(sites)-1)//2,
                largest_degree=max(counts.values()), midpoint_degrees=sorted({counts[x] for x in mids}))


def cycle_test(vertices,graph,q,s,l,size):
    neighbors = [[] for _ in vertices]
    for i,j in graph:
        neighbors[i].append(j)
        neighbors[j].append(i)
    def extend(path):
        if len(path)==size:
            return path if path[0] in neighbors[path[-1]] else None
        for v in neighbors[path[-1]]:
            if v in path:
                continue
            cycle = extend(path+[v])
            if cycle:
                return cycle
    cycle = extend([0])
    assert cycle and size%2
    small_vertices = [vertices[i] for i in cycle]
    edges = [(i,(i+1)%size) for i in range(size)]
    labels,N = encode(small_vertices,q,s,l)
    mids = [(labels[i]+labels[j])//2 for i,j in edges]
    finite = check_model(small_vertices,edges,q,s,l)
    masks = [(1<<i)|(1<<j)|(1<<(size+a)) for a,(i,j) in enumerate(edges)]
    # alpha(S) is obtained independently by trying all one-vertex deletions.
    alpha = [0]*(1<<(2*size))
    endpoint_mask=(1<<size)-1
    proper = 0
    for S in range(1,len(alpha)):
        if all((e & S) != e for e in masks):
            alpha[S]=S.bit_count()
        else:
            alpha[S]=max(alpha[S ^ (1<<i)] for i in range(2*size) if S>>i&1)
        if S+1<len(alpha):
            # Include only the actual centers of S when computing the LP load.
            assert (S & endpoint_mask).bit_count()+2*(S>>size).bit_count() <= 2*alpha[S]
            proper+=1
    assert alpha[-1]==size+size//2
    # Summing the edge inequalities and the singleton bounds on centers
    # gives 2 P_{2s-1} <= 3s. The checked assignment supplies equality.
    assert 3*size-2*alpha[-1]==1
    finite.update(alpha=alpha[-1],twice_rank=3*size,proper_nonempty_tests=proper)
    if size==3:
        finite.update(labels=labels,centers=mids,N=N)
    return finite


def main():
    output={"hosts":[],"odd_cycles":[],"ablations":{}}
    for q,s,l in [(2,2,1),(2,2,2),(3,2,1)]:
        vertices,graph,c = host(q,s,l)
        result = check_model(vertices,graph,q,s,l)
        result.update(q=q,s=s,l=l,cliques=c)
        output["hosts"].append(result)
        if (q,s,l)==(2,2,1):
            for size in (3,5,7,9):
                output["odd_cycles"].append(cycle_test(vertices,graph,q,s,l,size))
        if (q,s,l)==(2,2,2):
            a=check_model(vertices,graph,q,s,l,required=False,tag=False)
            assert a["kind"]=="collision"
            output["ablations"]["no_tags"]=a
        if (q,s,l)==(3,2,1):
            a=check_model(vertices,graph,q,s,l,required=False,base_override=3)
            output["ablations"]["base_3_instead_of_5"]=a
            output["ablations"]["first_tag_only"]=check_model(
                vertices,graph,q,s,l,required=False,square=False)
    print(json.dumps(output,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
