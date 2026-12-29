from verify import *
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
import time
def bound(F,I,X,i,x,j,kind):
    L=resources(I);R=resources(X)
    A=sorted(set().union(*L)); B=sorted(set().union(*R));Common=sorted(set(A)&set(B))
    assert all(r[0]=='L' for r in Common)
    # Exact covers for both sides, with binary indicators for simultaneous selections.
    size=len(A)+len(B)+len(Common)
    M=[];lb=[];ub=[]
    def row(ids,lo,hi):
        w=[0]*size
        for a,z in ids:w[a]=z
        M.append(w);lb.append(lo);ub.append(hi)
    for S in L:row([(A.index(t),1) for t in S],1,np.inf)
    for S in R:row([(len(A)+B.index(t),1) for t in S],1,np.inf)
    for z,t in enumerate(Common):
        c=len(A)+len(B)+z
        for a in [A.index(t),len(A)+B.index(t)]:row([(c,1),(a,-1)],-np.inf,0)
    if kind&1:row([(a,1) for a in range(len(A))],i,i)
    if kind&2:row([(len(A)+a,1) for a in range(len(B))],x,x)
    costs=[1]*(len(A)+len(B))+[-1]*len(Common)
    ans=milp(np.array(costs),integrality=np.ones(size),bounds=Bounds(0,1),
             constraints=LinearConstraint(np.array(M),lb,ub),options={'mip_rel_gap':0.0})
    assert ans.success
    v=np.rint(ans.x)
    assert np.all(np.array(M)@v>=lb) and np.all(np.array(M)@v<=ub)
    val=round(ans.fun)
    assert j<=val<=i+x
    return val
for path in ['triple.log','four.log']:
    cases,b=completed(path)
    for k,n,q,mask,ni,nx,prices in cases:
        i,x,j,*l=prices
        if i+x<=j:continue
        A=[a for a in range(n) if mask>>a&1]
        I,X,F,*_=families(A,n,k,q)
        v=bound(F,I,X,i,x,j,3)
        a=b1=j
        if v>j:
            a=bound(F,I,X,i,x,j,1)
            b1=bound(F,I,X,i,x,j,2)
        print(k,n,q,mask,i,x,j,v,a,b1,flush=True)
