from explore import C
def balance(m,R):
  c=C(m);L=max(c)
  for b in range(1,R//2+1):
    V=[(0,x) for x in c]+[(1,x) for x in c]
    edges={v:set() for v in V}
    for x in c:
        for y in c:
            if (2*y+b-x)%R in c or (2*x-b-y)%R in c:
                edges[0,x].add((1,y));edges[1,y].add((0,x))
    S=set(V)
    while S:
        T={S.pop()};U=set()
        while T:
            U|=T
            T=set().union(*(edges[v] for v in T))&S
            S-=T
        if 2*sum(i for i,x in U)!=len(U):return b
  return 0
for m in range(1,5):
 print(m,[(R,balance(m,R)) for R in range(3**m,3**m*3//2)])
