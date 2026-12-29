from orient import maxima
def free_sets(n):
    sets=[frozenset()]
    for x in range(n):
        sets += [A|{x} for A in sets if all(x-2*d not in A or x-d not in A for d in range(1,x//2+1))]
    return sets
checks=0
for n in range(4,19):
    R=list(map(frozenset,maxima(n)))
    if not all(0 in A for A in R):continue
    g=len(R[0])
    free=free_sets(n)
    for A in R:
        shifts=[frozenset(x+h for x in A if x+h<n) for h in range(1,n)]
        for i,S in enumerate(shifts):
            assert all(2*len(S&V)<=g for V in shifts[:i])
            P=min(len(S-B) for B in R)
            if not P:continue
            d=g-len(S)
            Z=max(free,key=lambda B:P*len(B)-2*d*len(S-B))
            assert len(S)<=len(Z)<g and 2*len(S-Z)<=P
            assert all(P*(len(B)-len(Z))<=2*d*len(Z-B) for B in free)
            checks+=1
print(checks,'penalized maximizations passed')
