from test import aps,graph,paths,solve,deque
assert __debug__
def distances(G,i):
    d={i:0}
    Q=deque([i])
    while Q:
        x=Q.popleft()
        for z in G[x]:
            if z not in d:
                d[z]=d[x]+1
                Q.append(z)
    return d

def run(s,g):
    G=[{(i+1)%s,(i-1)%s} for i in range(s)]
    A=set(range(s))
    H=[]
    for i in range(s):
        if i not in A:continue
        ds=distances(G,i)
        h=max(A,key=lambda z:(ds[z],z))
        if ds[h]<g-1:continue
        A.difference_update([i,h])
        H.append((i,h))
        G[i].add(h)
        G[h].add(i)
    assert len(A)<=1+3*(2**(g-2)-1)
    girth=s
    for i,h in H:
        G[i].remove(h)
        G[h].remove(i)
        girth=min(girth,distances(G,i)[h]+1)
        G[i].add(h)
        G[h].add(i)
    assert girth>=g
    O=40*16**s
    L=[tuple(O+20*16**i+j for j in [-1,0,1]) for i in range(s)]
    U=set().union(*L)
    pairs=[(T[2],L[(i+1)%s][0]) for i,T in enumerate(L)]
    pairs.extend((L[i][1],L[h][1]) for i,h in H)
    Y={2*x-z for x,z in pairs}
    assert len(Y)==s+len(H) and Y.isdisjoint(U) and min(U|Y)>0 and max(U|Y)<100*16**s
    assert set(aps(U|Y))==set(L)|{tuple(sorted([x,z,2*x-z])) for x,z in pairs}
    assert len({v for p in pairs for v in p})==2*len(pairs)
    assert not aps((U-{x for x,z in pairs})|Y)
    J=graph(L,Y)
    h=(g-1)//4
    if h:assert solve(J,L,Y,h)[0]==0
    shortest=min(max(paths(J,a,6*s).get(a^1,(6*s+1,))[0],paths(J,a^1,6*s).get(a,(6*s+1,))[0]) for a in J if a%2==0)
    assert girth<=2*shortest<=12*s
    print(s,g,girth,len(H),shortest)
for s,g in [(8,3),(24,5),(64,3),(64,7),(96,8),(128,9),(256,4)]:run(s,g)
