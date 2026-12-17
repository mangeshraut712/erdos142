"""Geometric high endpoints. Exploratory cut generation only."""
import json,sys
import numpy as np
import search as s
from search import V,D,beta,old
from scipy.spatial import HalfspaceIntersection,QhullError
def hull(rows,profile,kappa):
    # (r,t,b,v,g), g >= E(r,t)+D(v)+H(b,v)
    base=[[b,c,0,0,0,a] for a,b,c in s.domain]+[[-1,0,-1,0,0,0],[0,1,0,1,0,-1],[0,0,1.169,-1,0,.676],[0,0,0,0,1,-3]]
    pts=[]
    for (l,m),(u,n) in zip(profile,profile[1:]):
        assert not l<beta<u and u>l>=.0915 and u<=1
        k=(n-m)/(u-l)
        v=(l+u)*.5
        r=(max(0,(.676-v)/1.169)+min(.5,(1.324-v)/1.169))*.5
        t=(max(0,1.169*r-.324)+min(.68-.3*r,1-v))*.5
        b=(-r+(v-.676)/1.169)*.5
        x=np.array([r,t,b,v,2.99])
        aa,bb=(-.436,1.414) if v>beta else (0,0)
        lows=[[0,0,0,0,0,0]]
        if max(m,n)>0:lows.append([0,0,1.169*kappa,k-kappa,0,m-k*l+.676*kappa])
        planes=np.array([[B,C,0,bb,-1,A+aa] for A,B,C in rows])
        epi=np.concatenate([planes+cm for cm in lows])
        H=np.vstack((base,epi,[[0,0,0,-1,0,l],[0,0,0,1,0,-u]]))
        assert (H[:,:5]@x+H[:,5]).max()<-1.e-8,(x,H[:,:5]@x+H[:,5])
        try:z=HalfspaceIntersection(H,x).intersections
        except QhullError:z=HalfspaceIntersection(H,x,qhull_options="QJ1e-10 Q12").intersections
        z=z[(np.abs(z).max(axis=1)<1.e4)&(z@H[:,:5].T+H[:,5]<1e-6).all(axis=1)&(z[:,4]<3.-1e-7)]
        z=np.unique(z.round(11),axis=0)
        r,t,b,v,g=z.T
        pts.append(np.c_[(r+b)/2,(t+v)/2,g/2])
    return np.unique(np.concatenate(pts).round(9),axis=0)
def feasible(rows,p,profile,kappa,slack=1e-5,rm=None):
    a=s.static()
    f=np.array([[r,t,V(t)-p] for r,t in [(0,0),(.324/1.169,0),(.5,.2605),(.5,.5),(0,.5)]])
    pts=np.r_[a if rm is None else rm,hull(rows,profile,kappa),f]
    ineq=[[1,r,t,-e+slack] for r,t,e in pts]
    ineq+=[[0,-1,0,0],[0,0,1,-1.414],[0,1,0,-10],[0,0,-1,-20],[-1,0,0,-10]]
    return s.vertices(ineq,[-2.,.01,-.7])
def simple(rows,r,t,eps=5e-6,cap=15):
    y=np.maximum(0,D(t))
    remaining=list(rows)
    out=s.Drows.copy().tolist()
    while len(out)<cap:
        z=np.array(remaining)
        if not len(z):break
        f=np.maximum(0.,z[:,0,None]+z[:,1,None]*r+z[:,2,None]*t-y)
        costs=f.mean(axis=1)
        i=costs.argmax()
        if costs[i]<eps:break
        y+=f[i]
        out.append(remaining.pop(i))
    return np.array(out)
def extend(p,profile,kappa=.21,n=2,cap=20,report=False,rm=None,rows=None):
    r,t=s.mesh(55)
    if rows is None:rows=s.prune(s.combine(p),s.domain)
    sol=original=rows
    for i in range(n):
        planes=feasible(sol,p,profile,kappa,rm=rm)
        candidates=s.prune(np.r_[original,planes],s.domain)
        sol=simple(candidates,r,t,eps=1.e-7,cap=cap)
        if report: print('stage',i,len(candidates),len(sol),flush=True)
    return sol
def stdprof(A,left=.05,right=.4,start=.0915):
    pts=[(.0915,max(0,A-(beta-.0915)*left)),(beta,A)]
    if pts[0][1]==0:pts.insert(1,(beta-A/left,0.))
    pts+=[(beta+A/right,0.),(1.,0.)]
    return pts
def cost(profile,kappa):
    v0=np.linspace(0.,1.,50,endpoint=False)+.01
    w=v0[:,None]
    eta=v0[None,:]
    cost=0.
    for (a,b),(c,d) in zip(profile,profile[1:]):
        if b==d==0.:continue
        v=a+w*(c-a)
        h=b+w*(d-b)
        lo=D(v)
        q=np.minimum(h,kappa*(v-.0915))
        high=lo+h-q*eta
        cost+=(c-a)*np.mean((s.prim(v,high)-s.prim(v,lo))*q/(kappa*1.169))
    return cost*1.e9/(32*.56068)
def test(profile,kappa=.21,n=2,G=100,cap=16,res=1,report=False,rm=None):
    r,t=s.mesh(G)
    base=[(p,s.calc(np.r_[s.Drows,g],r,t)) for p,g in old]
    new=[]
    results=[]
    for i,(p,g) in enumerate(old):
        for j in (range(res) if i+1<len(old) else [0]):
            f=base[i][1]
            q=p
            if j:
                q=p+(old[i+1][0]-p)*j/res
                f=(1-j/res)*f+(j/res)*base[i+1][1]
            more=extend(q,profile,kappa,n,cap,report=report and G<50,rm=rm)
            new.append((q,np.maximum(f,s.calc(more,r,t))))
            results.append((q,more))
            if report:print('height',q,len(more),(new[-1][1]-f).mean(),flush=True)
    fun=s.prim
    scale=1.e9/(64*.56068*4*G*G)
    gainQ=scale*(fun(t,s.height(new,r,t))-fun(t,s.height(base,r,t))).sum()
    gainP=scale*2*((fun(t,new[0][1])-fun(t,base[0][1]))*(t>=1.169*r-.324+s.W(r))).sum()
    charge=cost(profile,kappa)
    print(np.round(profile,4)[:,1][:3],kappa,'gains',round(gainQ,2),round(gainP,2),'cost',round(charge,2),'net',round(gainP+gainQ-charge,2),flush=True)
    return results
if __name__=='__main__':
    for A in (0.,.01,.02,.035):
        for k in (.2,.36):
            if A==0:
                if k>.21:continue
                p=[(.0915,0.),(beta,0.),(1.,0.)]
            else:p=stdprof(A)
            test(p,k,report=A==.01 and k==.2)
