"""Numerical exploration of outer supports and one-step transfer.
No part of this search is evidence for the mathematical certificate.
"""
from pathlib import Path
import json,os,sys
import numpy as np
from scipy.spatial import HalfspaceIntersection

from functools import lru_cache
BASE=Path(os.environ['R'])/'output/erdos142_dec13/envelope'
old=[(i/1e6,np.asarray(t)/1e6) for i,t in json.loads((BASE/'planes.json').read_bytes())]
Drows=np.array([[0.,0.,0.],[-.436,0.,1.414]])
planes=np.unique(np.concatenate([t for i,t in old]+[Drows]),axis=0)
w=np.array([500,505,520,535,540,555,565,580,600,620,640,645,757,1000])/1e3
z=np.array([159,151,130,111,105,88,77,61,41,22,4,0,0,0])/1e3
t0=1.169*w-.324+z
V=lambda t:.564+1.414*t
D=lambda t:np.maximum(0,V(t)-1)
W=lambda r:np.minimum.reduce([(y-r+2*r*x)/(y+r) for y,x in zip(w,z)])
def vertices(ineq,x=None):
    A=np.asarray(ineq)
    if x is None:
        c=A[A[:,2]==0][:,[0,1,3]]
        u,v=np.triu_indices(len(c),1)
        z=np.cross(c[u],c[v])
        z=z[np.abs(z[:,2])>1.e-8]
        z/=z[:,2:]
        z=z[(z@c.T<=1.e-8).all(axis=1)]
        if not len(z):return np.empty((0,3))
        x=z.mean(axis=0)
        x[2]=1.9
        if np.max(A[:,:3]@x+A[:,3])>=-1.e-8:return np.empty((0,3))
    z=HalfspaceIntersection(A,np.asarray(x)).intersections
    z=z[(np.abs(z).max(axis=1)<1.e4)&(z@A[:,:3].T+A[:,3]<1e-6).all(axis=1)]
    return np.unique(z.round(11),axis=0)
def epigraph(rows,domain):
    # domain (a,b,c) means a+b*r+c*t<=0.
    H=[[b,c,-1,a] for a,b,c in rows]+[[b,c,0,a] for a,b,c in domain]+[[0,0,1,-2]]
    p=vertices(H)
    return p[p[:,2]<2.-1e-7]
base=[(0,-1,0),(-.5,1,0),(0,0,-1),(-.324,1.169,-1)]
full=[*base,(-.5,0,1)]
domain=[*base,(-.68,.30,1),(-.324,-1.169,1)]
beta=.436/1.414
gamma=(.676-beta)/1.169
@lru_cache(None)
def static():
    part=[]
    for a,b,c,d in zip(w,w[1:],t0,t0[1:]):
        m=(d-c)/(b-a)
        part.append(epigraph(planes,[(a,-1,0),(-b,1,0),(c-m*a,m,-1),(-1,0,1)]))
    # upper ceiling L<=D for t>=.5, plus modified-input compatibility interval
    for r,t in [(0,.5),(.5,.5),(0,1),(.5,1),(0,.44),((.44-.176)/1.169,.44)]:
        part.append(np.array([[r,t,D(t)]]))
    return np.unique(np.concatenate(part),axis=0)
def hull(rows):
    # Four types of extrema in v. On each region the graph is polyhedral.
    pts=[]
    for rule,new in enumerate([[(0,0,0)],[(0,0,0)],[(gamma,-1,0),(-1+beta,0,1)]]):
        split=[[(gamma,-1,0),(-gamma,1,0)],[(-1+beta,0,1),(1-beta,0,-1)],[]][rule]
        for mask in (split or [(0,0,0)]):
            p=epigraph(rows,[x for x in [*domain,*new,mask] if any(x)])
            if len(p)==0: continue
            r,t,e=p.T
            v=[.676-1.169*r,1-t,np.full(len(p),beta)][rule]
            b=(v-.676)/1.169
            pts.append(np.c_[(r+b)*.5,(t+v)*.5,(e+D(v))*.5])
    return np.unique(np.concatenate(pts).round(10),axis=0)
def feasible(rows,p,slack=5e-6,mode=0):
    a=static().copy()
    if mode==1: a=a[a[:,0]<=.5]
    if mode==2: a=a[a[:,0]<=.5][:-2]
    f=np.array([[r,t,V(t)-p] for r,t in [(0,0),(.324/1.169,0),(.5,.2605),(.5,.5),(0,.5)]])
    if rows is None: pts=np.r_[a,f]
    else:pts=np.r_[a,hull(rows),f]
    ineq=[[1,r,t,-e+slack] for r,t,e in pts]
    ineq+=[[0,-1,0,0],[0,0,1,-1.414],[0,1,0,-10],[0,0,-1,-20],[-1,0,0,-10]]
    return vertices(ineq,[-2.,.01,-.7])
def combine(p):
    for i,(q,v) in enumerate(old):
        if abs(q-p)<1e-8:return np.r_[Drows,v]
        if q>p:
            r,u=old[i-1]
            a=(p-r)/(q-r)
            return (a*np.r_[Drows,v][None,:,:]+(1-a)*np.r_[Drows,u][:,None,:]).reshape(-1,3)
    assert False
def prune(rows,dom):
    ep=epigraph(rows,dom)
    hit=np.abs(np.c_[np.ones(len(ep)),ep[:,:2]]@rows.T-ep[:,2:])<1e-8
    return rows[np.where(hit.sum(axis=0)>=3)]
def extend(p,rounds=1,mode=0,report=False):
    init=prune(combine(p),domain)
    best=init
    if rounds==0:return feasible(None,p,mode=mode)
    for i in range(rounds):
        more=feasible(best,p,mode=mode)
        expanded=prune(np.r_[init,more],domain)
        if report:print('p',p,i,'rows',len(init),len(best),len(more),len(expanded),flush=True)
        best=expanded
    return prune(np.r_[init,more],full)
def mesh(n=140):
    r,t=np.meshgrid((np.arange(n)+.5)*.5/n,(np.arange(n)+.5)*.5/n)
    ok=t>=1.169*r-.324
    return r[ok],t[ok]
def calc(rows,r,t):
    return np.max(rows[:,0,None]+rows[:,1,None]*r+rows[:,2,None]*t,axis=0)
def prim(t,s):
    return (.27869-.075628*t+.0017*t**2)*s+(.702062-.0253685*t)*s**2+.132061*s**3
def height(steps,r,t):
    # interpolated witness by one segment at a time
    z=D(t)
    for (p,f),(q,g) in zip(steps,steps[1:]):
        d=2*(q-p)
        f0=np.where(f+2*p>=V(t),f,0)
        g0=np.where(g+2*q>=V(t),g,0)
        z=np.maximum(z,np.maximum(f0,g0))
        good=(f>g)&(f+2*p<V(t))&(g+2*q>V(t))
        v=d-f+g
        rhs=d*f-(f-g)*(V(t)-2*p)
        z=np.maximum(z,np.where(good,rhs/np.where(good,v,1),0))
    return z
def trial(n=140,res=1,rounds=1,mode=0):
    r,t=mesh(n)
    steps=[(p,calc(np.r_[Drows,rows],r,t)) for p,rows in old]
    upgrade=[]
    gain=0
    for i,(p,rows) in enumerate(old):
        J=range(res) if i+1<len(old) else [0]
        for j in J:
            a=j/res
            q=(1-a)*p+a*old[i+1][0] if i+1<len(old) else p
            x=steps[i][1]
            if j:x=x*(1-a)+a*steps[i+1][1]
            cand=extend(q,rounds=rounds,mode=mode)
            z=np.maximum(x,calc(cand,r,t))
            upgrade.append((q,z))
            print('p',round(q,7),'max delta',np.max(z-x),'mean',np.mean(z-x),'planes',len(cand),flush=True)
    scale=1.e9/(64*.56068*4*n*n)
    true=height(steps,r,t)
    increased=height(upgrade,r,t)
    plus=(t>=1.169*r-.324+W(r))
    bonus=scale*((prim(t,increased)-prim(t,true)).sum()+2*((prim(t,upgrade[0][1])-prim(t,steps[0][1]))*plus).sum())
    print('initial',scale*(prim(t,true)-prim(t,D(t))+2*plus*(prim(t,steps[0][1])-prim(t,D(t)))).sum(),'gain',bonus, 'max new height',increased.max(),flush=True)
if __name__=='__main__':trial(*map(int,sys.argv[1:]))
