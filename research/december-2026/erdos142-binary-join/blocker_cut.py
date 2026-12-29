from itertools import product,combinations
# Three triangles meeting cyclically at single vertices.
rows=[(0,1,3),(1,2,4),(2,0,5)]
edges=[p for row in rows for p in combinations(row,2)]
deg=[sum(i in e for e in edges) for i in range(6)]
checks=extra=0
for h in product((0,1),repeat=9):
    dist=9
    for X in product((0,1),repeat=6):
        bad=sum((X[u]^X[v])!=z for (u,v),z in zip(edges,h))
        dist=min(dist,bad)
        if any(X[u]+X[v]<z for (u,v),z in zip(edges,h)):continue
        waste=sum((4-d)*x for d,x in zip(deg,X))
        waste+=2*sum(X[u]*X[v]*(1-z) for (u,v),z in zip(edges,h))
        assert 4*sum(X)-sum(h)==bad+waste
        checks+=1
    local=sum(sum(h[i:i+3])%2 for i in (0,3,6))
    assert dist>=local
    if not local and dist:extra+=1
print(checks,'feasible deletion checks;',extra,'locally even patterns with positive cut discrepancy')
