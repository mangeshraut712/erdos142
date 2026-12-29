"""Check short-pair cycles by enumerating all modular midpoint relations."""
from itertools import combinations
for r in range(5,42,2):
    q=(3**r-1)//2
    A={0:0}
    pairs=[]
    for i in range(r):
        p=(-3**i,3**i)
        pairs.append(set(p))
        A.update({v:None for v in p})
    rows=[(x,z,y) for x,y in combinations(A,2) for z in A if (x+y-2*z)%q==0]
    assert len(rows)==3*r
    def defect(row):
        x,z,y=row
        return A[x]+A[y]-2*A[z]
    done=set()
    for v in list(A)[1:]:
        new=[row for row in rows if v in row and all(A[u]!=None for u in row if u!=v)]
        for j in range(16*r):
            A[v]=v+q*(2*j+(v>0))
            hs={abs(defect(row)) for row in new}
            if len(hs)==len(new) and not hs.intersection(done):
                done.update(hs)
                break
        else:
            raise AssertionError
    H=(192*r+3)*q
    assert len(done)==3*r and max(done)*3<=H
    assert all(h%q==0 and (h//q)%2==1 for h in done)
    assert all(sum(p<=set(row) for p in pairs)==1 for row in rows)
    assert max(sum({a,b}<=set(row) for row in rows) for a,b in combinations(A,2))==3
    for i,p in enumerate(pairs):
        leaves=set().union(*(set(row)-p for row in rows if p<=set(row)))
        assert leaves==pairs[(i+1)%r]|{0} and any(set(row)==leaves for row in rows)
        assert abs(sum(A[u] for u in leaves)-3*A[0]) in done
        assert abs(A[min(p)]-A[max(p)])<=H
    if r==5: seed=A.copy()
    print(r,q,len(rows),max(done)//q)
# Fixed five-pair gadget, with a variable central site.
q=121
V=[0]+[s*3**i for i in range(5) for s in (-1,1)]
# Use smaller lifts from the greedy algorithm instead for moderate test sizes.
rows=[(x,z,y) for x,y in combinations(V,2) for z in V if (x+y-2*z)%q==0]
C=max((seed[x]+seed[-x])//q for x in V if x)
m=5000
largest=0
for t in range(1,2*m,2):
    for lam in range(1,200,2):
        if lam%11==0: continue
        A={x:lam*seed[x] for x in V}
        A[0]=q*((lam*C-t)//2)
        heights={abs(defect(row))//q for row in rows}
        if len(heights)==15 and t in heights and max(heights)<2*m:
            assert all(h%2 for h in heights)
            largest=max(largest,lam)
            break
    else: raise AssertionError
print("all targets",m,"largest multiplier",largest)
