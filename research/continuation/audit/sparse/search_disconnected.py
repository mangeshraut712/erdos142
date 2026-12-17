"""Exploratory rectification search on unions of cells."""
from search_width import constraints
from itertools import combinations, product
from functools import lru_cache

@lru_cache(None)
def ordinary_steps(k):
    out=[(0,)*k]
    for p,_ in constraints(k,1):out.append(tuple(p))
    return out

def edges(k,M,L):
    # A low word is affine after adding p_i L. Its index sequence is
    # affine with an integer step plus one of the bounded cell patterns.
    out=set()
    for p,ii in constraints(k,M):
        for d in range(-L,L+1):
            for b in ordinary_steps(k):
                offs=[d*j+b[j]-L*p[j] for j in range(k)]
                left=-min(offs);right=L-max(offs)
                for x in range(left,right):
                    out.add(tuple(sorted(set(L*ii[j]+x+offs[j] for j in range(k)))))
    return out

def solve(k,M,L,timeout=1000,target=0.5):
    import z3 as z
    n=M*L
    X=[z.Bool('x%d'%i) for i in range(n)]
    H=edges(k,M,L)
    sets=set()
    for e in sorted(H,key=lambda e:(len(e),e)):
        if not any(t in sets for l in range(1,len(e)) for t in combinations(e,l)):
            sets.add(e)
    S=z.Solver();S.set(timeout=timeout)
    S.add([z.Or([z.Not(X[t]) for t in e]) for e in sets])
    # rotating all cells by a whole multiple of L preserves admissibility
    S.add([z.Sum([z.If(v,1,0) for v in X[:L]])>=z.Sum([z.If(v,1,0) for v in X[i*L:i*L+L]]) for i in range(1,M)])
    S.add(z.PbGe([(v,1) for v in X],int(target*n)+1))
    s=S.check()
    if s!=z.sat:return s,len(sets)
    A=[i for i,v in enumerate(X) if z.is_true(S.model()[v])]
    assert all(not set(e)<=set(A) for e in H)
    return 'sat',len(sets),A

