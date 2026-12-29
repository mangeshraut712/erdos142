from orient import maxima
from functools import lru_cache
cases=0
for n in range(5,29):
    R=list(map(frozenset,maxima(n)))
    if not all(0 in A for A in R): continue
    @lru_cache(None)
    def repair(A,t):
        S={x+t for x in A if x+t<n}
        B=min(R,key=lambda B:len(S-B))
        return B,{x for x in A if x+t<n and x+t not in B}
    for w in range(1,n//4+1):
        for A in R:
            W=[(x,y,y-2*x) for x in A for y in A if y<n-3*w and 1<=y-2*x<=3*w]
            if not W:continue
            deg=max(sum(v in (x,y) for x,y,t in W) for v in A)
            for T in range(1,w+1):
                B=A
                lost=set()
                full=single=peak=0
                for s in range(0,3*w,T):
                    for h in range(1,min(T,3*w-s)+1):
                        C,D=repair(B,h)
                        peak=max(peak,len(D))
                        single+=len(D)
                        assert all(x in lost or y in lost or x+s in D or y+s in D for x,y,t in W if t==s+h)
                    if s+T<3*w:
                        C,D=repair(B,T)
                        lost.update(x-s for x in D)
                        full+=len(D)
                        B=C
                assert len(W)<=deg*full+2*single
                assert len(W)<=(deg*((3*w-1)//T)+6*w)*peak
                cases+=1
print(cases,'translation and repair systems passed')
