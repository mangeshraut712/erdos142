from itertools import combinations,product
from collections import Counter,defaultdict
def check(A):
    R=[Counter(x-y for x,y in product(A,repeat=2)),Counter(x+y for x,y in product(A,repeat=2)),Counter(x-3*y for x,y in product(A,repeat=2))]
    E=sum(v*v for v in R[0].values())
    assert all(sum(v*v for v in r.values())<=E for r in R)
    W=[]
    for D in range(1,max(A)+1,2):
        for x,y in product(A,repeat=2):
            w=(x,y,x+D,y+D)
            if len(set(w))!=4 or not set(w)<=A:continue
            t=y-x
            S=x+y+D
            H=D-2*t
            assert H==S+x-3*y
            W.append((w,(D,t,S),H))
    for i,j in combinations(range(4),2):
        seen=defaultdict(set)
        k=next(p for p,V in enumerate([{(0,2),(1,3)},{(0,1),(2,3)},{(0,3),(1,2)}]) if (i,j) in V)
        for w,v,H in W:
            seen[w[i],w[j]].add(H)
            assert len(seen[w[i],w[j]])<=R[int(k==2)][v[k]]
    for k in range(3):
        N=Counter((v[k],H) for w,v,H in W)
        for (value,H),n in N.items():
            assert n<=[R[0][(value-H)//2],R[0][2*value+H],R[2][H-value]][k]
    return len(W)
print(sum(check(set(A)) for n in range(4,11) for A in combinations(range(10),n)),'ordered rows')
