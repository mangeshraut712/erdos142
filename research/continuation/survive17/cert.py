from itertools import product
from explore import C
q=251
X=set(C(5))
Y={76*x%q for x in X}
def check(A,B,q):
    assert all(x==y for x in A for y in A if (2*y-x)%q in A)
    vals=[]
    for r in range(q):
        arcs=[(x,z,y,(x+z-2*y-r)//q) for x,y in product(A,B) for z in [(2*y+r-x)%q] if z in A]
        adj={x:set() for x in A}
        for x,z,y,h in arcs:adj[x].add(z)
        V={min(A)};l=0
        while True:
            W=V|set().union(*(adj[x] for x in V))
            if V==W:break
            l+=1;V=W
        vals.append((min(map(len,adj.values())),len(V),len({h%5 for x,z,y,h in arcs}),sum(x==z for x,z,_,_ in arcs),len(arcs),l))
    print('min/max',[(min(t),max(t)) for t in zip(*vals)])
check(X,Y,q);check(Y,X,q)
