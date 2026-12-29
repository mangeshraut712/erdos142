from row_switch import rows
from quarter import free
from itertools import combinations
def score(n):
    g=rows(n,3)[0].bit_count()
    R=rows(2*n,3)
    def loss(S,par):
        K={x for x in S if x%2==par}
        B=S-K
        U=set(range(1-par,n,2))
        for j in range(min(g-len(K),len(U)),len(B)-1,-1):
            if any(free(K|set(Y)) and free(B|set(Y)) for Y in combinations(U,j)):
                return g-len(K)-j
        raise ValueError()
    ans=[100]*4
    for z in R:
        A={i for i in range(n) if z>>(4*i)&1}
        B={i for i in range(n) if z>>(4*i+2)&1}
        x=[loss(A,p) for p in range(2)]
        y=[loss(B,p) for p in range(2)]
        ans=[min(ans[2*p+q],x[p]+y[q]) for p in range(2) for q in range(2)]
    print(n,2*g-R[0].bit_count(),ans,flush=True)
for n in range(6,19):score(n)
