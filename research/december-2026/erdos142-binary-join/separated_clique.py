from itertools import combinations
for s in range(2,7):
    m=2*s
    edges=list(combinations(range(1,2*m,2),2))
    q=2**127-1
    A=set()
    intended=set()
    for i,(u,v) in enumerate(edges):
        row=[10*3**i+j+q*c for j,c in enumerate((0,0,u,2*u+v))]
        A.update(row)
        intended.update([(u,*row[:3]),(v,*row[1:])])
    assert len({x%q for x in A})==len(A)
    residues={x%q:x for x in A}
    found=set()
    for x,z in combinations(sorted(A),2):
        y=residues.get((x+z)*((q+1)//2)%q)
        if y is not None:found.add(((x+z-2*y)//q,x,y,z))
    assert intended==found
    for mask in range(1<<m):
        S={2*i+1 for i in range(m) if mask>>i&1}
        bill=s*(m-len(S))+sum(bool(S.intersection(e)) for e in edges)
        assert bill==m*s+len(S)*(m-1-len(S))//2
    print(s,len(found),1<<m)
