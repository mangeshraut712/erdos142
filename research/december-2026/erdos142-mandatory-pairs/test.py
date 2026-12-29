from itertools import combinations,combinations_with_replacement
def tau(F):
    if not F:return 0
    if not all(F):return 1000
    return 1+min(tau([e for e in F if x not in e]) for x in min(F,key=len))
def inspect(A,h,P):
    F=set()
    for x,z in combinations_with_replacement(A,2):
        for y in A:
            e=frozenset((x,y,z))
            if abs(x+z-2*y)==h and not any(p<=e for p in P):F.add(e)
    L={x for x in A if x+h in A and frozenset((x,x+h)) not in P}
    R={x+h for x in L}
    assert not L&R
    U=A-L-R
    lo=len(L)+tau([e for e in F if e<=U])
    hi=len(L)+min(tau([e&U for e in F if not e&B]) for B in (L,R))
    v=tau(list(F))
    assert lo<=v<=hi<1000
    return int(lo<v),int(v<hi),hi-v
cases=below=above=gap=0
for n in range(1,16):
    best=[]
    for t in range(1,n+1):
        sets=[set(a) for a in combinations(range(n),t) if all(x+z!=2*y for x,y,z in combinations(a,3))]
        if not sets:break
        best=sets
    for A in best:
        for h in range(1,n+1,2):
            for P in [[]]+[[frozenset(p)] for p in combinations(A,2)]:
                b,a,g=inspect(A,h,P)
                below+=b;above+=a;gap=max(gap,g);cases+=1
print(cases,below,above,gap)
