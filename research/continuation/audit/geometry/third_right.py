"""Numerical search of convex supports for an additional fourth-coordinate lift.
Only certified rows will be used in a proof.
"""
import numpy as np
from scipy.spatial import HalfspaceIntersection
from new_profile import KNOTS
from analyze_regions import Q
def verts(g,forbid=.375,shift=.5):
    corners=[(0,0),(.324/1.169,0),(.5,.2605),(.5,.5),(0,.5)]
    V=lambda t,s:.492+1.497*s-.08*t
    D=lambda t:max(1.414*t-.436,0.)
    c=.436/1.414
    # Require R<=0 at these minimal s-support vertices.
    zero=[]
    # forbidden r>=.5 and t>=.5
    zpts=[(.5,.4),(.724/1.169,.4),(1,.845),(1,1),(.5,1)]
    G=lambda w,t:.166481+.370778*w-.161750*t
    for a,b in zip(zpts,zpts[1:]+[zpts[0]]):
        r,t=a
        zero.append((r,t,max(D(t),G(r,t))))
        da=D(t)-G(r,t)
        db=D(b[1])-G(*b)
        if da*db<0:
            k=da/(da-db)
            u,v=r+k*(b[0]-r),t+k*(b[1]-t)
            zero.append((u,v,D(v)))
    zero.extend([(r,t,D(t)) for r,t in [(0,.5),(.5,.5),(0,1),(.5,1),
                (0,.44),((.44-.176)/1.169,.44)]])
    # forbidden q_y<=.5
    zero.extend([(r,t,.564-shift+1.414*t) for r,t in corners])
    # forbidden sigma>=.375
    zero.extend([(r,t,forbid) for r,t in corners])
    # high companion
    zero.extend([(r,t,D(t)) for r,t in [(-.5,1),(-.5,.676-1.169*.5),
                        (-.5,c),((c-.676)/1.169,c),(.324/1.169,1)]])
    bound=[(r,t,D(t)) for r,t in corners+[(0,c),(.5,c)]]
    # coordinates A,B,C,neg D
    rows=[(1,r,t,s,0) for r,t,s in zero]+[(1,r,t,s,g-V(t,s)) for r,t,s in bound]
    rows.extend([(0,0,0,1,0),(0,-1,0,0,0),(0,0,0,-1,-25),
                  (0,1,0,0,-15),(0,0,-1,0,-10),(0,0,1,0,-10),(-1,0,0,0,-5)])
    H=np.array(rows)
    E=HalfspaceIntersection(H,np.array([-1.,.01,-.01,-1.])).intersections
    E=E[np.all(E@H[:,:4].T+H[:,4]<=1.e-6,axis=1)]
    return np.unique(E.round(8),axis=0)
def score(N=42,steps=11,verbose=False):
    w,t,s=np.meshgrid((np.arange(N)+.5)*(.5/N),(np.arange(N)+.5)*(.5/N),(np.arange(N)+.5)*(.375/N))
    mask=(t>=1.169*w-.324)&(s>=1.414*t-.436)
    w,t,s=w[mask],t[mask],s[mask]
    x=np.c_[np.ones(len(w)),w,t,s]
    V=.492+1.497*s-.080*t
    g0=np.linspace(0,.5,steps)
    table=[]
    for g in g0:
        E=verts(g)
        A=x@E.T
        ids=np.where(A.max(axis=1)>0,A.argmax(axis=1),-1)
        act,nums=np.unique(ids[ids>=0],return_counts=True)
        if verbose: print('g',g,'rows',len(E),'active',len(act),'peaks',round(A.max(),5))
        keep=[]
        for j in np.argsort(-nums):
            if verbose: print(nums[j],E[act[j]])
            keep.append(E[act[j]])
        table.append(np.maximum(A.max(axis=1),0))
    hi=np.zeros_like(w)
    for g,h,A,B in zip(g0,g0[1:],table,table[1:]):
        l=(B-A)/(h-g)
        z=A+l*np.clip((V-A-2*g)/np.maximum(1.e-9,l+2),0,h-g)
        hi=np.maximum(hi,np.where(B+2*h>=V,np.maximum(z,B),0))
    hd=.25*.375/(N**3)
    print(N,steps,'volume',np.sum(hi)*hd,'mass',np.sum(Q(s,hi))*hd*1.e9/(256*.560678**2),flush=True)
if __name__=='__main__':
   score(34,6,True)
   score(55,21)
