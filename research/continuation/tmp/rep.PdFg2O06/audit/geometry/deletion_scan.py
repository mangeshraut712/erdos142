# Exploratory only, final certificate uses exact integration and integer inequalities.
import lower
import numpy as np
from pathlib import Path
T=np.load('replay/state.npz')
X=T['X']*1.e-9
def val(t,s):
    v=t*100+100
    j=v.astype(int)
    u=s*1000
    k=u.astype(int)
    a=v-j
    b=u-k
    return (1-a)*((1-b)*X[j,k]+b*X[j,k+1])+a*((1-b)*X[j+1,k]+b*X[j+1,k+1])
N=512
points=(.5+np.arange(N))/N
s,w,t=np.meshgrid(points,points[:1],points[:1])
scale=.560674
def integrator():
    knots=[(.500,.156,.132),(.567,.074,.163),(.643,0,.167),(.757,0,0)]
    sums=np.zeros(6)
    for (a,b,c),(u,v,h) in zip(knots,knots[1:]):
        r=a+(u-a)*points
        y=b+(v-b)*points
        z=c+(h-c)*points
        t0=1.169*r-.324+y
        t=t0[None,:]+points[:,None]*z/1.568
        L=1.414*t-.436
        cap=z*(1-points[:,None])
        E=np.maximum.reduce([(p+k*r+m*t)/1.e6-L for g,forms in lower.KNOTS for p,k,m in forms]).clip(0)
        assert np.max(E-cap)<1.e-12
        out=np.zeros(6)
        for i,W in enumerate((cap,E)):
            A=.263-.075*t+1.59*(L+W*.5)
            B=(val(t,L)+4*val(t,L+W*.5)+val(t,L+W))/6
            out[3*i:3*i+3]=[np.mean(z*W*A),np.mean(z*W*B),np.mean(z*W)]
        sums+=out*(u-a)/1.568/(16*scale)*1.e9
        print(a,out*(u-a)/1.568/(16*scale)*1.e9,flush=True)
    print('totals',sums,flush=True)
integrator()
