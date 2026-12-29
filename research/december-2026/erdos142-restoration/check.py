from itertools import combinations,product,permutations
from collections import Counter
stats=Counter()
def subsets(S):
    return [set(t) for i in range(len(S)+1) for t in combinations(sorted(S),i)]
def edges(n,k):
    return [{x+i*d for i in range(k)} for d in range(1,n) for x in range(n-(k-1)*d)]
def free(S,E):return not any(e<=S for e in E)
def test(A,C,B,E,r):
    # Work entirely in target coordinates.
    K=A&C; W=C-A; X=A-C; base=K|B; allsites=base|W|X
    F=[e for e in E if e<=allsites]
    ordinary=[e for e in F if not e&B]
    mixed=[e for e in F if e&B]
    assert all(e&X and e&W for e in ordinary)
    assert all(e&X for e in mixed)
    if len(X)>4 or len(F)>7:return
    direct=max(len(base|S) for S in subsets(X|W) if free(base|S,F))
    opts=[list(product(sorted(e&X),sorted(e&W))) for e in ordinary]
    opts+=[[(x,x) for x in sorted(e&X)]+list(product(sorted(e&X),sorted(e&W)))+
           list(combinations(sorted(e&X),2)) for e in mixed]
    best=0
    supplies=ordinary+mixed
    for P in product(*opts):
        for M in permutations(sorted(X),len(W)):
            m=dict(zip(sorted(W),M))
            if not all((m[w],w) in P[:len(ordinary)] for w in W):continue
            R=X-set(M)
            def safe(Z,D,L):
                T=R-Z
                live=[(x,y) for (x,y),e in zip(P,supplies) if not e&D]
                for _ in range(L):
                    T=T|({m[w] for x,w in live if w in W and x in T}-Z)
                return not any(x in T and y in T for x,y in live)
            kappa=min(len(Z) for Z in subsets(X) if safe(Z,set(),len(W)))
            optimum=max(len(base|S) for S in subsets(X|W) if all(not(x in S and y in S) for x,y in P))
            assert optimum==len(base|X)-kappa
            best=max(best,optimum)
            stats['matched_projections']+=1
            if W and R:stats['nonempty_both']+=1
            if kappa and safe(set(),set(),0):stats['needs_paths']+=1
            for L in range(len(W)+1):
                tau=min(len(Z) for Z in subsets(X) if safe(Z,set(),L))
                assert tau<=kappa<=tau+len(W)//(L+1)
                stats['layers']+=1
                need=len(base|X)-r-len(W)//(L+1)
                if need>0:
                    for j in range(need):
                        for ds in combinations(sorted(allsites),j):
                            assert not safe(set(),set(ds),L)
                            stats['physical_checks']+=1
                            if ds: stats['nonempty_deletions']+=1
    assert best==direct
    stats['unions']+=1
for k in (3,4):
    for n in range(k,7):
        Asets=subsets(range(0,2*n,2))
        E=edges(2*n,k)
        rows=[A for A in Asets if free(A,E)]
        g=max(map(len,rows))
        r=max(len(S) for S in subsets(range(2*n)) if free(S,E))
        for A in rows:
            if len(A)!=g: continue
            for C in rows:
                if not g-2<=len(C)<g:continue
                for B in [set(x+1 for x in T) for T in rows if len(T)==g]:
                    if free(C|B,E):test(A,C,B,E,r)
print(stats)
