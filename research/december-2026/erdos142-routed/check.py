from itertools import combinations,product,permutations
from collections import Counter
stats=Counter()
def subsets(S):
    return [set(t) for i in range(len(S)+1) for t in combinations(sorted(S),i)]
def edges(n,k):
    return [{x+i*d for i in range(k)} for d in range(1,n) for x in range(n-(k-1)*d)]
def free(S,E):return not any(e<=S for e in E)
def test(A,C,B,E,r):
    K=A&C; W=C-A; X=A-C; base=K|B; allsites=base|W|X
    F=[e for e in E if e<=allsites]
    projected=[e for e in F if e&W]
    terminal=[e for e in F if not e&W]
    if len(X)>4 or len(F)>7:return
    opts=[list(product(sorted(e&X),sorted(e&W))) for e in projected]
    for P in product(*opts):
        roots=[X-set(M) for M in permutations(sorted(X),len(W))
               if all((x,w) in P for x,w in zip(M,sorted(W)))]
        assert roots
        delta=len(A)+len(B)-r
        ranks={frozenset(S):max(len(S&R) for R in roots) for S in subsets(X)}
        for Z,rho in ranks.items():
            assert rho==min(len(Z|{x for x,w in P if w in U})-len(U) for U in subsets(W))
            for paid in subsets(base):
                if all(e&(paid|Z) for e in terminal):
                    assert delta<=len(paid)+rho
                    stats['covers']+=1
        for selected in subsets(range(len(terminal))):
            used=set()
            ok=True
            for i in sorted(selected):
                e=terminal[i]
                Z=frozenset(used&X)
                if e&used or any(ranks[Z|{x}]==ranks[Z] for x in e&X):
                    ok=False
                    break
                used.update(e)
            if not ok:continue
            for t in product(*(terminal[i]&X for i in selected)):
                assert any(set(t)<=R for R in roots)
                stats['representatives']+=1
            Z=frozenset(used&X)
            if not any(not e&used and all(ranks[Z|{x}]>ranks[Z] for x in e&X) for e in terminal):
                assert len(used)>=delta
                stats['maximal']+=1
        stats['projections']+=1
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
hist=Counter()
for bits in product(range(2),repeat=16):
    def possible(i,d):
        return all(bits[j+6]!=bits[j+2*d+6] for j in [i,i+d])
    if not possible(0,1):continue
    degree=2+5
    for i,j in combinations(range(4),2):
        d=j-i
        left=i>0 and d==1
        right=j<3 and d==1
        singles=int(not left and possible(i-2*d,d))+int(not right and possible(i,d))
        middle=int(not left and not right and possible(i-d,d))
        degree+=max(singles,middle)
    hist[degree]+=1
assert max(hist)<=11
print('parity relaxation',sorted(hist.items()))
