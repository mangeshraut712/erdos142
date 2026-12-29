from itertools import combinations
def order(d):
    if d==1: return [(0,)]
    out=[]
    for j,p in enumerate(order(d-1)):
        for i in (range(d) if j%2 else reversed(range(d))):
            out.append(p[:i]+(d-1,)+p[i:])
    return out
for d in range(3,7):
    P=order(d)[:-1]
    assert len(P)==len(set(P))
    X=[tuple(p.index(i) for i in range(d)) for p in P]
    assert all(sum((a-b)**2 for a,b in zip(x,y))==2 for x,y in zip(X,X[1:]))
    V=[4*sum(t*(4*d+1)**i for i,t in enumerate(x))+1+2*(j%2) for j,x in enumerate(X)]
    F=[(x+y)//2 for x,y in zip(V,V[1:])]
    U=set(V+F)
    m=len(F)//2
    assert len(U)==4*m+1
    edges={(x,(x+z)//2,z) for x,z in combinations(sorted(U),2) if (x+z)%2==0 and (x+z)//2 in U}
    assert edges=={(min(x,z),(x+z)//2,max(x,z)) for x,z in zip(V,V[1:])}
    print(d,len(U),len(edges),m)
