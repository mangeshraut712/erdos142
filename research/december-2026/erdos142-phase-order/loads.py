"""Exact normalized exchanges with adaptive masks and both defect signs."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from random import Random
rng=Random(142)
for t in (1,3,5):
    A=list(range(300))
    Q=range(11,58,2)
    J=len(Q)
    blocks=defaultdict(list)
    for q in Q:
        order=rng.sample(A,len(A))
        used=set()
        for y in order:
            if y in used:continue
            sign=1 if len(used)%2 else -1
            for x in order:
                z=sign*t*q+2*y-x
                if 0<=z<len(A) and len({x,y,z})==3 and not used.intersection((x,y,z)):
                    blocks[2*y-z].append((q,x,y,z))
                    used.update((x,y,z))
                    break
    for threshold in (2,4,7):
        B=Counter()
        M=Counter()
        rows=Counter()
        L=Counter()
        X=Counter()
        for a,group in blocks.items():
            if len(group)<threshold:continue
            for q,x,y,z in group:
                B[q,a]+=1
                X[q,x]+=1
                M[a,y]+=1
                M[a,z]+=1
                for _,_,u,v in group:
                    assert abs(x+v-2*u)==t*q
                    rows[q,x,u,v]+=F(1,len(group))
                    L[q,u]+=F(1,len(group))
                    L[q,v]+=F(1,len(group))
        L.update(X)
        col=Counter()
        for (q,u),w in L.items():col[u]+=w
        assert max(col.values(),default=0)<=J
        assert max(B.values(),default=0)<=2
        variance=sum(w*w for w in L.values())-sum(w*w for w in col.values())/J
        centered=Counter()
        for (a,u),w in M.items():
            for q in Q:
                centered[q,u]+=w*(F(B[q,a],len(blocks[a]))-F(1,J))
        for u in A:
            mean=F(sum(X[q,u] for q in Q),J)
            for q in Q: centered[q,u]+=X[q,u]-mean
        assert variance==sum(w*w for w in centered.values())
        kept=0
        S=0
        total=sum(B.values())
        for q in Q:
            for cap in (6,):
                C=set(sorted(A,key=lambda u:-L[q,u])[:cap])
                S+=len(C)
                kept+=sum(w for (p,x,y,z),w in rows.items() if q==p and C.isdisjoint((x,y,z)))
        assert max(0,total-kept-S)**2<=S*variance
        print(t,threshold,total,round(float(variance),3),round(float(kept),3))
