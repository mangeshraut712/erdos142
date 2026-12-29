"""Exact primal certificates for a fixed allocation over optimizer families."""
from itertools import combinations,product
from collections import Counter,defaultdict
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
def H(d):return sum((F(1,i) for i in range(1,d+1)),F())
def ranksets(n,k):
    aps=[set(x+i*d for i in range(k)) for d in range(1,n) for x in range(n-(k-1)*d)]
    for r in range(n,0,-1):
        opts=[set(a) for a in combinations(range(n),r) if not any(e<=set(a) for e in aps)]
        if opts:return opts
def supports(Y,k,h):
    src={2*x+j:x for x in Y for j in (0,h)}
    return {frozenset(src[x+i*(y-x)] for i in range(k)) for x,y in combinations(sorted(src),2)
          if (y-x)%2 and all(x+i*(y-x) in src for i in range(k))}
def tau(rows,A):
    return next(r for r in range(len(A)+1) if any(all(set(T)&W for W in rows) for T in combinations(A,r)))
for k,n in [(3,16),(4,12),(5,13),(6,14)]:
    opts=ranksets(n,k)
    certificates=allocations=shared=nonempty=0
    for q in [5,7,11,13,17]:
        if q<k: continue
        for shift in range(min(q,5)):
            pool=set(range(shift,min(n,shift+q)))
            # choose representatives in a second way to include long spans
            for alt in [False,True,2,3]:
                A={x+q if alt and x%2 and x+q<n else x for x in pool}
                if alt in (2,3):
                    A={x+((n-1-x)//q)*q if (x+alt)%3 else x for x in pool}
                assert len(A)==len({x%q for x in A})
                cases={(i,h):supports(Y&A,k,h) for i,Y in enumerate(opts) for h in (q,3*q,5*q)}
                d=Counter()
                for (i,h),rows in cases.items():
                    d|=Counter((e,h) for W in rows for e in combinations(sorted(W),2))
                if not d:continue
                allocations+=1
                cost=Counter()
                for (e,h),v in d.items():cost[e]+=H(v)
                shared+=sum(sum((e,h) in d for h in (q,3*q,5*q))>1 for e in cost)
                B=max(cost.values())
                a=k//2+int(k%4!=0)
                loads=Counter()
                for (i,h),rows in cases.items():
                    certificates+=1
                    if not rows:continue
                    nonempty+=1
                    rows=sorted(rows,key=sorted)
                    caps={ (v,):F(1) for v in A }
                    caps.update({e:H(d[e,h])/B for e in cost if (e,h) in d})
                    mat=[[int(set(e)<=W) for W in rows] for e in caps]
                    lp=linprog(-np.ones(len(rows)),A_ub=mat,b_ub=list(map(float,caps.values())),method="highs")
                    assert lp.success
                    w=[F(float(z)).limit_denominator(10**6) for z in lp.x]
                    assert min(w)>=0 and sum(w)*(a+B)>=tau(rows,A)
                    for e,ind in zip(caps,mat):
                        z=sum(u*v for u,v in zip(ind,w))
                        assert z<=caps[e]
                        if len(e)==2:loads[e,h]=max(loads[e,h],z)
                for e in cost:
                    assert sum(loads[e,h] for h in (q,3*q,5*q))<=1
    print(k,n,len(opts),allocations,certificates,nonempty,shared)
