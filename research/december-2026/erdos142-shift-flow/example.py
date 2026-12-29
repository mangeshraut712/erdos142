from check import aps,mixed,subsets,combinations,hit
from functools import lru_cache
def table(A,n,H,s):
    rows=[]
    for h in H:
        for T in mixed(A,3,h,n):
            rows.append(frozenset([('H',h)]+[('L',h,x) for x in T]+[('P',x,y) for x,y in combinations(sorted(set(T)),2)]))
    @lru_cache(None)
    def dp(F):
        if not F:return (0,[])
        opts=[]
        for i in min(F,key=len):
            v,p=dp(frozenset(e for e in F if i not in e))
            opts.append((v+(s if i[0]=="H" else 1),sorted(p+[i])))
        return min(opts)
    return dp(frozenset(rows))
for n in range(6,17):
    for g in range(n,0,-1):
        sets=[set(T) for T in combinations(range(n),g) if not aps(T,3)]
        if sets:break
    for q in [1,3]:
        H=[q,3*q,5*q]
        for s in (1,2):
            d={tuple(sorted(A)):table(A,n,H,s) for A in sets}
            for A in sets:
                if d[tuple(sorted(A))][0]!=s*len(H):continue
                V={x for x in A if x+4*q<n and x+4*q not in A}
                for S in subsets(V):
                    Y=tuple(sorted(A-S|{x+4*q for x in S}))
                    if Y in d and d[Y][0]<s*len(H):
                        print('unfiltered',n,q,s,sorted(A),sorted(S),Y,d[tuple(sorted(A))],d[Y])
                        assert n==12 and q==1 and s==2 and S=={7}
                        for Z in [A,set(Y)]:
                            assert all(hit([set(e) for e in mixed(Z,3,h,n)])==2 for h in H)
                        for h in [3,5]:
                            assert all(3 in T or {8,11}<=set(T) for T in mixed(set(Y),3,h,n))
                        quit()
raise AssertionError('no switch')
