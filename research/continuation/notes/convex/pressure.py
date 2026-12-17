"""Prune high endpoints only close to the floor and to the projected low cut.
Numerical search only.
"""
import search as s, numpy as np
from search import V,D,beta,old
from itertools import product
import sys
def ls(p,rows,delta,kappa,H=.44,slack=6.e-6):
    f=np.array([[r,t,V(t)-p] for r,t in [(0,0),(.324/1.169,0),(.5,.2605),(.5,.5),(0,.5)]])
    w=s.static()
    a=s.hull(rows)
    pts=np.r_[w,f]
    ineq=[[1,r,t,-e+slack] for r,t,e in pts]
    ineq+=[[1,r,t,-e+slack-delta*.5] for r,t,e in a]
    ineq+=[[0,-1,0,0],[0,0,1,-1.414],[0,1,0,-10],[0,0,-1,-20],[-1,0,0,-10]]
    more=[]
    for left in (True,False):
        extra=[[0,-1,0,1.169*kappa]] if left else [[0,0,1,kappa]]
        z=s.vertices(ineq+extra,[-3.,.9,-.8])
        more.append(z)
    return np.vstack(more)
def extend(p,delta,kappa=.21,n=3,verbose=False):
    original=s.prune(s.combine(p),s.domain)
    sol=original
    for i in range(n):
        planes=ls(p,sol,delta,kappa)
        sol=s.prune(np.r_[original,planes],s.domain)
        if verbose:print(p,i,len(planes),len(sol),flush=True)
    return s.prune(np.r_[original,planes],s.full)
def test(delta=.012,kappa=.21,n=2,G=100,verbose=False,res=1):
    r,t=s.mesh(G)
    base=[(p,s.calc(np.r_[s.Drows,g],r,t)) for p,g in old]
    new=[]
    for i,(p,g) in enumerate(old):
        for j in (range(res) if i+1<len(old) else [0]):
            f=base[i][1]
            q=p
            if j:
                q=p+(old[i+1][0]-p)*j/res
                f=(1-j/res)*f+(j/res)*base[i+1][1]
            more=extend(q,delta,kappa,n,verbose and G<50)
            new.append((q,np.maximum(f,s.calc(more,r,t))))
            if verbose:print('height',q,len(more),(new[-1][1]-f).mean(),flush=True)
    fun=s.prim
    scale=1.e9/(64*.56068*4*G*G)
    gainQ=scale*(fun(t,s.height(new,r,t))-fun(t,s.height(base,r,t))).sum()
    gainP=scale*2*((fun(t,new[0][1])-fun(t,base[0][1]))*(t>=1.169*r-.324+s.W(r))).sum()
    # H has one w, one t, two s lifts. Extra charge at Z uses exactly X/mu in low projection.
    v=np.arange(.0915,.88,.001)
    d=(np.arange(100)+.5)/(100/delta)
    lo=D(v)[:,None]
    cost=1.e9/(32*.56068)*np.mean((fun(v[:,None],lo+d)-fun(v[:,None],lo)))*(.88-.0915)*delta/(kappa*1.169)
    print('test',delta,kappa,n,G,res,'benefit',round(gainQ,2),round(gainP,2),'cost',round(cost,2),'net',round(gainP+gainQ-cost,2),flush=True)
    return gainP+gainQ-cost
if __name__=='__main__':
    for delta,kappa in product([.01,.02,.04],[.15,.21,.28]):
        test(delta,kappa,2,100,delta==.01 and kappa==.15,1)
