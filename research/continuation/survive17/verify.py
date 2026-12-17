from itertools import product,combinations
from functools import lru_cache
assert __debug__
def C(m):
    return {sum(t*3**i for i,t in enumerate(ds)) for ds in product([0,1],repeat=m)}
q=251
X=C(5);Y={76*x%q for x in X}
assert len(X)==len(Y)==32
def conn(A,arcs):
    W={min(A)}
    while True:
        V=W|{z for x,z,h in arcs if x in W and z in A}
        if V==W:break
        W=V
    assert W==A and any(x==z and x in A for x,z,h in arcs)
for A,B,star in [(X,Y,36),(Y,X,1)]:
    assert star in A and all(x==y for x,y in product(A,repeat=2) if (2*y-x)%q in A)
    for r in range(q):
        arcs=[(x,z,(x+z-2*y-r)//q) for x,z,y in product(A,A,B) if (x+z-2*y-r)%q==0]
        conn(A,arcs);conn(A-{star},arcs)
        assert len({h%5 for x,z,h in arcs})>=2
        assert all(sum(x==i for x,z,h in arcs)>=2 for i in A)
    print('complete base certificate',star,q)
def checklow(j):
    S=C(j);p=3**(j-1);cnt=0
    for R in range(3*p,3*p+p//2+1):
        for b in range(R):
            # Full components of low incidence. No assumption on parity of R.
            V={(t,i) for t in [0,1] for i in S}
            adj={v:set() for v in V}
            for t,i in V:
                for y in S:
                    z=(2*y+(1-2*t)*b-i)%R
                    if z in S:
                        adj[t,i].add((1-t,y))
            assert all(adj.values())
            for v,N in list(adj.items()):
                for w in list(N):adj[w].add(v)
            while V:
                L={V.pop()};G=set()
                while L:
                    G|=L
                    L=set().union(*(adj[v] for v in L))&V
                    V-=L
                assert 2*sum(t for t,i in G)==len(G)
            cnt+=1
    return cnt
print('low shifts',sum(checklow(j) for j in range(1,5)))
for m in range(7):
    T=C(m);L=max(T)
    assert {2*w-v for w,v in product(T,repeat=2)}==set(range(-L,2*L+1))
    for h in range(-L-1,L+1):
        H={2*s+r for s in T for r in (h,h+1)}
        conn(T,[(x,z,0) for x,z in product(T,repeat=2) if x+z in H])
    W={5*t+r for t in T for r in range(3)}
    assert {a+b for a,b in product(W,repeat=2)}==set(range(2*max(W)+1))
    assert {2*a-b for a,b in product(W,repeat=2)}==set(range(-max(W),2*max(W)+1))
    assert sum(2*y-x in W for x,y in combinations(sorted(W),2))==len(T)
print('ternary and high layer checks through m=6')
steps=[[(0,1),(0,),(0,)],[(1,),(0,1),(0,)],[(1,),(1,),(0,1)]]
for r in range(3):
    for a,b in product(range(2),repeat=2):
        carries={t//3 for c,d in product(range(2),repeat=2)
                 for t in [2*c+r+d-a-b] if t%3==0}
        assert carries==set(steps[r][a+b])
print('all low digit carry table entries exact')
