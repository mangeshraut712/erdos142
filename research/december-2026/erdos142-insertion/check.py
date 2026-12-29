from itertools import combinations, product
from collections import Counter
c=Counter()
def subsets(S):
    return (set(t) for i in range(len(S)+1) for t in combinations(S,i))
def verify(Y,L,B,a,b,t,d=None):
    def hits(F):
        options=[(set(),)+tuple({x} for x in E) for E in L]
        for choice in product(*options):
            O=set().union(*choice)
            if all(O&e for e in F):yield len(O)
    c['tests']+=1
    m=min(hits(B),default=None)
    if m is not None:
        assert a*m>=b*t and (d is None or t<=d)
        c['feasible']+=1
        return
    F=B.copy()
    for e in B:
        if not any(True for _ in hits([f for f in F if f!=e])):F.remove(e)
    active=[E for E in L if any(E&e for e in F)]
    if active:c['active cores']+=1
    for E in active:
        assert len(E&set.union(*F))>=2
    for S in subsets(range(len(active))):
        if S:assert sum(any(active[i]&e for i in S) for e in F)>len(S)
    assert len(F)>len(active)
for k in (3,4):
    for n in range(k,13):
        edges=[{i+j*d for j in range(k)} for d in range(1,n) for i in range(n-d*(k-1))]
        data=[(Y,[e for e in edges if e<=Y]) for Y in subsets(range(n))]
        r=max(len(Y) for Y,L in data if not L)
        for a,b in ((1,4),(1,3),(2,5)):
            def score(pair):return b*len(pair[0])-(b-a)*len(pair[1])
            best=max(map(score,data))
            for Y,L in data:
                if score((Y,L))!=best:continue
                c['winners']+=1
                for t in (1,2):
                    for T in combinations(set(range(n))-Y,t):
                        B=[e for e in edges if e<=Y.union(T) and not e<=Y]
                        verify(Y,L,B,a,b,t,r-len(Y)+len(L))
print(c)
# Separate finite check of a feasible equality in the omission test.
# Each old triple lies in a separate digit block. No optimality assumed.
L=[{5**i,2*5**i,3*5**i} for i in range(3)]
Y=set.union(*L)
B=[{0,x,2*x} for x in Y if 2*x in Y]
assert len(B)==3
verify(Y,L,B,1,3,1)
print('including synthetic',c)
for k in (3,4):
    for n in range(k,11):
        E=[{i+j*d for j in range(k)} for d in range(1,n) for i in range(n-d*(k-1))]
        D=[(Y,[e for e in E if e<=Y]) for Y in subsets(range(n))]
        r=max(len(Y) for Y,L in D if not L)
        rows=[A for A,L in D if not L and all(x%2==0 for x in A)]
        g=max(map(len,rows))
        top=max(5*len(Y)-3*len(L) for Y,L in D)
        for Y,L in D:
            if 5*len(Y)-3*len(L)!=top:continue
            d=r-len(Y)+len(L)
            Y0={x for x in Y if x%2==0}
            d0=g-len(Y0)+sum(e<=Y0 for e in L)
            for A in rows:
                if len(A)!=g:continue
                X=A-Y
                B=[e for e in E if e<=Y|X and e&X]
                if len(B)>10:continue
                opts=[set(t) for t in product(*L)]
                def feasible(S):return any(all(B[i]&O for i in S) for O in opts)
                cores=[]
                for S in subsets(range(len(B))):
                    if any(F<=S for F in cores):continue
                    if not feasible(S):cores.append(S)
                unions=[set().union(*(B[i] for i in F)) for F in cores]
                mixed=[U for U in unions if any(x%2 for x in U)]
                for family,lb in ((unions,len(X)-d),(mixed,d0-d)):
                    tau=next(len(T) for T in subsets(Y|X) if all(T&U for U in family))
                    assert tau>=lb
                supports=[U&X for U in unions]
                minimal=[S for S in subsets(X) if S in supports and not any(T<S for T in supports)]
                u=len(X)-sum(len(S)==1 for S in minimal)
                if u>=2*d and u:
                    assert 4*d*sum(len(S)>1 for S in minimal)>=u*u
                c['rows']+=1
                if d0>d:c['positive mixed bound']+=1
print('row tests',c)
