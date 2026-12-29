from cases import allsets, weighted, data, shapes
from math import lcm
from decimal import Decimal as D,getcontext
getcontext().prec=48
for k in (3,):
    T=max(data(k))
    for n,m,e,B,(a,b,c,d) in allsets(k):
        for t,E,G in weighted(k,n,B,T,True):
            assert len(E)==e
            for v in sorted(set((a,b,c,d))):
                H=lcm(v.denominator,*(w.denominator for w in G.values()))
                goal=D(k-1).ln()*e*H
                assert D('1e-25')<goal-int(goal)<1-D('1e-25')
                cost=int(v*H)
                W=[(x,int(w*H)) for L in (E,G) for x,w in L.items()]
                assert sum(w for x,w in W)+n*cost < 1<<62
                print(k,n,t,B,e,cost,H,len(W),int(goal)+1+e*H,*(i for pair in W for i in pair))
    shapes.cache_clear()
