from itertools import combinations,product
from collections import defaultdict
def check(A,q,H):
    rows=defaultdict(set)
    for a,b in combinations(A,2):
        for c in A:
            h=abs(a+b-2*c)
            if h<=H and h%q==0 and (h//q)%2:
                for p in combinations(sorted((a,b,c)),2):
                    rows[p].add((a,b,c))
    assert all(len(v)<=3 for v in rows.values())
    seen=set()
    for (x,y),T in rows.items():
        if len(T)!=3: continue
        z,= [c for a,b,c in T if {a,b}=={x,y}]
        u,v=[next(a+b-x-y+center for a,b,c in T if c==center) for center in (x,y)]
        W=(min(u,v),max(u,v),z)
        if abs(u+v-2*z)>H: continue
        assert W not in seen and W in rows[W[:2]]
        seen.add(W)
        assert all(2*max(0,abs(a-b)-3*H)>=3*max(0,y-x-3*H) for a,b in combinations(W,2))
    return len(seen)
count=0
for a,b,c in product(range(-5,6,2),repeat=3):
    x,y=1000,2003
    A=[x,y,2*x-y+11*a,2*y-x+11*b,(x+y-11*c)//2]
    assert len({v%11 for v in A})==5
    count+=check(A,11,55)
print(count,'interior rows checked')
