from fractions import Fraction as Q
from itertools import combinations,product
from functools import lru_cache
from collections import Counter
counts=Counter()
def edges(A,k):
    S=set(A)
    return [frozenset(x+i*d for i in range(k)) for x,y in combinations(sorted(S),2)
        for d in [y-x] if all(x+i*d in S for i in range(2,k))]
def match(pairs):
    adj={}
    for x,y in pairs:adj.setdefault(x,set()).add(y)
    used={}
    def add(x,seen):
        for y in adj[x]-seen:
            if y in seen:continue
            seen.add(y)
            if y not in used or add(used[y],seen):
                used[y]=x
                return True
        return False
    return sum(add(x,set()) for x in adj)
def graphcost(rows):
    pins={next(iter(r)) for r in rows if len(r)==1}
    opts=[[(x,y) for x in r if x%2==0 for y in r if y%2] for r in rows if not r&pins]
    assert all(opts)
    return len(pins)+min(match(P) for P in product(*opts))
def exact(Y,A,k,N,h):
    y={2*x:x for x in Y}
    B={2*x+h for x in A if 2*x+h<N}
    E=edges(Y,k)
    rows={frozenset(y[x] for x in r if x in y) for r in edges(set(y)|B,k) if r&B and not r<=B}
    def rebate(T):
        return len(T)-sum(bool(T&e) for e in E)
    Z=[set(t) for i in range(len(Y)+1) for t in combinations(Y,i)]
    costs=[rebate(T) for T in Z if all(T&r for r in rows)]
    opt=min(costs)
    direct=min(len(T)-len(E) for T in Z if not edges({2*x for x in Y-T}|B,k))
    values=[graphcost([r for r in rows if not r&set(O)]) for O in product(*E)]
    assert opt==direct==min(values)
    counts['formulas']+=1
    counts['choices']+=len(values)
    if max(values)>opt:
        counts['variable']+=1
        if counts['variable']==1:
            print('choice example',k,N,h,sorted(Y),sorted(A),list(map(sorted,E)),sorted(map(sorted,rows)),values)
    return opt,len(A)-len(B)
for k in range(3,7):
    for n in range(k,10):
        N=2*n
        sets=[{x for x in range(n) if mask>>x&1} for mask in range(1<<n)]
        free=[A for A in sets if not edges(A,k)]
        g=max(map(len,free))
        maxima=[A for A in free if len(A)==g]
        for Y in sets:
            E=edges(Y,k)
            if not E or k*len(E)!=len(set().union(*E)) or len(Y)-len(E)<g-1:continue
            for A in (maxima[:1]+maxima[-1:]):
                for h in (1,3,5):
                    # Enumerate all projections for small families
                    if k>=6 and n>7:continue
                    exact(Y,A,k,N,h)
        for M in (2*n-1,2*n):
            if M>15:continue
            @lru_cache(None)
            def e(mask):
                if not mask:return ()
                z=mask.bit_length()-1
                a=mask^(1<<z)
                return e(a)+tuple(d for d in range(1,z//(k-1)+1) if all(a>>(z-i*d)&1 for i in range(1,k)))
            r=max(mask.bit_count() for mask in range(1<<M) if not e(mask))
            for mask in range(1<<M):
                if mask.bit_count()<r or not e(mask):continue
                V={x for x in range(M) if mask>>x&1}
                E=edges(V,k)
                if k*len(E)!=len(set().union(*E)):continue
                for test in (lambda x:x%2,lambda x:x>=n):
                    d=[g-sum(test(x)==j for x in V)+sum(all(test(x)==j for x in t) for t in E) for j in (0,1)]
                    c=sum(len({test(x) for x in t})==2 for t in E)
                    assert sum(d)==2*g-r+(r-len(V)+len(E))-c
                    counts['split']+=1
print(dict(counts))
# Exact uniform omission probabilities for the new-site test.
for k in range(3,6):
    for n in range(k,8):
        rows=[{x for x in range(n) if mask>>x&1} for mask in range(1<<n)]
        free=[A for A in rows if not edges(A,k)]
        g=max(map(len,free))
        maxima=[A for A in free if len(A)==g]
        for N in (2*n-1,2*n):
            allE=edges(range(N),k)
            entries=[]
            r=0
            for mask in range(1<<N):
                Y={i for i in range(N) if mask>>i&1}
                E=[t for t in allE if t<=Y]
                if not E:r=max(r,len(Y))
                if len(set().union(*E))==k*len(E) and any(all(x%2 for x in t) for t in E):
                    entries.append((Y,E))
            for Y,E in entries:
                if len(Y)<r:continue
                Y0={x//2 for x in Y if x%2==0}
                V={x for x in Y if x%2}
                O=[t for t in E if t<=V]
                cross=[t for t in E if t&V and not t<=V]
                V=V-{min(t&V) for t in cross}
                d0=g-len(Y0)+len(edges(Y0,k))
                d=r-len(Y)+len(E)
                for A in maxima:
                    X={2*x for x in A-Y0}
                    if not X:continue
                    s=len(X)-d0
                    a=Counter()
                    degree=Counter()
                    size=0
                    for om in product(*O):
                        size+=1
                        Z=V-set(om)
                        universe=Z|{2*x for x in A}
                        mixed=[t&X for t in allE if t<=universe]
                        assert all(mixed)
                        available=X-{next(iter(t)) for t in mixed if len(t)==1}
                        a.update(available)
                        pairs={tuple(sorted(t)[:2]) for t in mixed if len(t)>=2 and t<=available}
                        for pair in pairs:degree.update(pair)
                        assert len(universe-X)==r-s-d
                        counts['omission_graphs']+=1
                    val=sum(Q(v*v,size*(v+degree[x])) for x,v in a.items())
                    assert val<=s+d
                    counts['probability_bounds']+=1
                    counts['positive']+=val>0
print(dict(counts))
