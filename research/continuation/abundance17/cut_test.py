from itertools import combinations,product
assert __debug__
def subsets(s):
    for j in range(len(s)+1):
        for t in combinations(s,j):yield frozenset(t)
def match(E):
    for j in range(len(E),-1,-1):
        if any(len(set().union(*t))==2*j for t in combinations(E,j)):return j
def check(n):
    N=frozenset(range(n))
    E=[frozenset((x,x+d,x+2*d)) for d in range(1,n//2+1) for x in range(n-2*d)]
    counts=[0,0]
    for U in subsets(N):
        if not U or len(U)%3:continue
        L=[e for e in E if e<=U]
        if 3*len(L)!=len(U) or set().union(*L)!=U:continue
        for i in range(3):
            I=frozenset(range(i,n,3))
            W=I-U
            V=U-I
            whole=[e for e in L if not e&I]
            forbidden=V-set().union(*whole)
            D=[frozenset(t) for t in product(*whole)]
            witness=[(x,e-{x}) for e in E for x in e&W if e-{x}<=V]
            cost={}
            for X in subsets(W):
                edges={e for x,e in witness if x in X}
                c=min(len(C)-sum(bool(l&C) for l in whole) for C in subsets(V) if all(C&e for e in edges))
                after=min(match([e for e in edges if not d&e]) for d in D)
                sat=min(len(R) for R in subsets(V) if any(all(len(l&T)<=1 for l in whole)
                     and all(R&e or T&e for e in edges) for T in subsets(V-R-forbidden)))
                assert c==after==sat
                cost[X]=c
                counts[int(c>0)]+=1
            for a,b in [(1,2),(2,3),(2,1)]:
                left=min(b*len(S)+a*len({x for x,e in witness if not e&(d|S)}) for d in D for S in subsets(V-d))
                assert left==min(b*c+a*len(W-X) for X,c in cost.items())
    print(n,'zero and positive cost cases',*counts)
for n in [3,6,9,12]:check(n)
