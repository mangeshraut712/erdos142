"""Exact dual LP with shortest-path separation. All weights are rational."""
from fractions import Fraction as Q
from math import log
from program import arcs,sites,covers

def packing(C,R):
    m,n=len(C),len(R)
    if not n:return [Q(0)]*m,[]
    # Maximize sum of dual demands under pair capacities C.
    T=[list(map(Q,[r[i] for r in R]+[int(j==i) for j in range(m)]+[C[i]])) for i in range(m)]
    T.append(list(map(Q,[-1]*n+[0]*(m+1))))
    basis=[n+i for i in range(m)]
    while True:
        j=next((j for j,v in enumerate(T[-1][:-1]) if v<0),None)
        if j==None:break
        i=min((i for i in range(m) if T[i][j]>0),key=lambda i:(T[i][-1]/T[i][j],basis[i]))
        basis[i]=j
        T[i]=[v/T[i][j] for v in T[i]]
        for h in range(m+1):
            if h!=i and T[h][j]:
                T[h]=[a-T[h][j]*b for a,b in zip(T[h],T[i])]
    z=T[-1][n:n+m]
    u=[Q(0)]*n
    for i,j in enumerate(basis):
        if j<n:u[j]=T[i][-1]
    assert min(z+u)>=0
    assert all(sum(a*b for a,b in zip(r,z))>=1 for r in R)
    assert all(sum(r[i]*v for r,v in zip(R,u))<=C[i] for i in range(m))
    assert sum(u)==sum(a*b for a,b in zip(z,C))==T[-1][-1]
    return z,u

def matrix(n,A,active):
    inf=10**6
    d=[[0 if i==j else inf for j in range(n)] for i in range(n)]
    walk=[[[] for j in range(n)] for i in range(n)]
    for x,y,t,g in A:
        if x in active and y in active:
            assert t>=0
            d[x][y]=t;walk[x][y]=[g] if x%2 else []
    for c in active:
        for x in active:
            if d[x][c]==inf:continue
            for y in active:
                if d[x][c]+d[c][y]<d[x][y]:
                    d[x][y]=d[x][c]+d[c][y]
                    walk[x][y]=walk[x][c]+walk[c][y]
    return d,walk

def separate(K,F,w):
    n=2*K.bit_count()
    J=[g for g in F if w[g]]
    R=[];C=[Q(w[g],2) for g in J]
    while True:
        z,u=packing(C,R)
        p=dict(zip(J,z))
        A=list(arcs(K,F,w,p))
        d,r=matrix(n,A,range(n))
        add=[]
        for i in range(0,n,2):
            if d[i][i+1]+d[i+1][i]>=1:continue
            walk=r[i][i+1]+r[i+1][i]
            row=tuple(walk.count(g) for g in J)
            assert sum(a*b for a,b in zip(row,z))<1
            assert row not in R and any(row)
            if row not in add:add.append(row)
        if not add:return p,sum(u,Q(0)),len(R)
        R.extend(add)

def regions(K,F,w,p,Z,balanced=True):
    V=list(sites(K));m=len(V);n=2*m
    A=list(arcs(K,F,w,p))
    active=set(range(n));out=0;budget=Q(0);mass=Q(0)
    while active:
        d,_=matrix(n,A,sorted(active))
        a=next(x for x in sorted(active) if d[x][x^1]>=Q(1,2))
        pts={Q(0),Q(1,4)}
        links=[]
        for x,y,t,g in A:
            if x not in active or y not in active:continue
            if d[a][x]<Q(1,4):pts.add(d[a][x])
            if d[a][x]+t<Q(1,4):pts.add(d[a][x]+t)
            if x&1:links.append((x,y,t,g))
        pts=sorted(pts)
        opts=[]
        for i in range(len(pts)-1):
            theta=(pts[i]+pts[i+1])/2
            U={x for x in active if d[a][x]<theta}
            assert U and not U.intersection({x^1 for x in U})
            crossing={g for x,y,t,g in links if x in U and y not in U}
            assert all(x%2==1 and t>0 for x,y,t,g in A if x in U and y in active-U)
            charge=sum((Q(w[g],2) for g in crossing),Q(0))
            volume=Z/m+sum((Q(w[g],2)*min(t,max(0,pts[i+1]-d[a][x])) for x,y,t,g in links),Q(0))
            if not Z:assert charge==0
            opts.append((charge/volume if volume else 0,U,charge,volume))
        ratio,U,c,v=min(opts,key=lambda t:t[0])
        # The ball is constant right up to this breakpoint. Charge its limiting volume.
        assert ratio<=4*log(1+2*m)+1e-10
        budget+=c;mass+=v
        for x in U:
            if x%2:out|=1<<V[x//2]
            active.remove(x);active.remove(x^1)
    assert mass<=3*Z and covers(out,F)
    paid=sum((Q(w[g],2) for g in F if g&out==g),Q(0))
    if balanced:assert paid==out.bit_count()-Q(m,2)
    assert paid<=budget<=12*log(1+2*m)*Z+1e-8
    return out
