"""Search minimal sharing on the efficient cost frontier. Not a proof input."""
from verify import *
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
def frontier(F,G,k,n,q,mask,base,opt):
    fi,gi=map(resources,(F,G))
    a,b=[sorted(set().union(*r)) for r in (fi,gi)]
    t=sorted(set(a)&set(b))
    N=len(a)+len(b)+len(t)
    if not t:return
    m=[];l=[];u=[]
    def add(terms,lo,hi):
        row=[0]*N
        for j,c in terms:row[j]=c
        m.append(row);l.append(lo);u.append(hi)
    for ff in fi:add([(a.index(r),1) for r in ff],1,np.inf)
    for gg in gi:add([(len(a)+b.index(r),1) for r in gg],1,np.inf)
    for y,r in enumerate(t):
        i=a.index(r);j=len(a)+b.index(r);z=len(a)+len(b)+y
        add([(z,1),(i,-1)],-np.inf,0)
        add([(z,1),(j,-1)],-np.inf,0)
        add([(z,1),(i,-1),(j,-1)],-1,np.inf)
    add([(i,1 if i<len(a)+len(b) else -1) for i in range(N)],0,base-1)
    c=np.array([0]*(len(a)+len(b))+[1]*len(t))
    p=0;vs=[]
    for d in range(base-1,opt-1,-1):
        u[-1]=d
        sol=milp(c,integrality=np.ones(N),bounds=Bounds(0,1),constraints=LinearConstraint(np.array(m),l,u),options={'mip_rel_gap':0.0})
        assert sol.success
        w=np.rint(sol.x)
        assert np.all(np.array(m)@w>=l) and np.all(np.array(m)@w<=u)
        v=int(w@c)
        assert abs(sol.fun-v)<1e-6 and v>=p+1
        p=v;vs.append(v)
    print(k,n,q,mask,len(t),base,opt,*vs,flush=True)
for path in ['triple.log','four.log']:
    data,b=completed(path)
    for k,n,q,mask,ni,nx,prices in data:
        i,x,opt=prices[:3]
        if opt>=i+x:continue
        A=[j for j in range(n) if mask>>j&1]
        F,G,*_=families(A,n,k,q)
        frontier(F,G,k,n,q,mask,i+x,opt)
