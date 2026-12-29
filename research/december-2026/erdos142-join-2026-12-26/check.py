from collections import Counter
C=Counter()
witness={}
for k in range(3,7):
 for N in range(k,18):
    n=(N+1)//2
    l=(1<<n)-1
    edges=[sum(1<<(a+j*d) for j in range(k)) for a in range(N) for d in range(1,(N-1-a)//(k-1)+1)]
    crossing=[e for e in edges if e&l and e&~l]
    left=[e for e in edges if not e&~l]
    right=[e for e in edges if not e&l]
    A=[x for x in range(l+1) if all(x&e!=e for e in left)]
    B=[x<<n for x in range(1<<(N-n)) if all((x<<n)&e!=e for e in right)]
    u=max(map(int.bit_count,A)); v=max(map(int.bit_count,B))
    # Independent maximum-free-subset DP on the full interval.
    rank=[0]*(1<<N)
    for x in range(1<<N):
        e=next((f for f in edges if x&f==f),0)
        if e:
            rank[x]=max(rank[x^(1<<j)] for j in range(N) if (e>>j)&1)
        else: rank[x]=x.bit_count()
    r=rank[-1]
    best=restricted=2*N
    for x in A:
     for y in B:
        z=x|y
        todo=[f for f in crossing if f&z==f]
        # Enumerate all possible deletion choices from one uncovered edge.
        def cover(F,cap):
            if not F: return 0
            if cap==0: return 1
            e=F[0]
            return 1+min(cover([f for f in F if not f&bit],cap-1) for bit in (1<<j for j in range(N) if e>>j&1))
        loss=z.bit_count()-rank[z]
        if N<=12:
            assert cover(todo,k*N)==loss
            C['direct covers']+=1
        total=2*u-z.bit_count()+loss
        assert total>=2*u-r
        if todo:C['pairs with crossings']+=1
        if x.bit_count()==u and y.bit_count()==v:
            restricted=min(restricted,total)
        best=min(best,total)
        C['pairs']+=1
    assert best==2*u-r
    C['lengths']+=1
    if restricted>best:
        C['strict']+=1
        if k not in witness:
            z=next(x for x in range(1<<N) if x.bit_count()==rank[x]==r)
            witness[k]=(N,u,v,r,best,restricted,[j for j in range(N) if z>>j&1])
print(C,witness)
