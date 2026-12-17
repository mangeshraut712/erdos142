import numpy as np
from scipy.optimize import linprog
from new_profile import *
from analyze_regions import X, Q, D
r=np.linspace(.5,.757,400)
kn=np.array(KNOTS)/1000
t0=1.169*r-.324+np.interp(r,*kn.T)
t=t0+np.linspace(0,.12,160)[:,None]
e=np.maximum.reduce([(a+b*r+c*t)*1.e-6 for a,b,c in planes])
w=np.maximum(e-D(t),0)
t,w=t[w>0],w[w>0]
x=t[None,:]
s=D(t)+w*np.arange(.5,9)/9 if False else D(t)+w*np.arange(.5,9)[:,None]/9
def fit(deg):
    def mat(x,z):
        return np.stack([(x+0*z)**i*z**(j-i) for j in range(deg+1) for i in range(j+1)],axis=-1)
    tt,ss=np.meshgrid(np.arange(40,61),np.arange(120,451))
    a=mat(tt/100,ss/1000)
    pop=mat(x,s)
    c=(pop*w[None,:,None]).mean(axis=(0,1))/np.mean(w)
    b=X[tt+100,ss]
    ans=linprog(c,A_ub=-a.reshape(-1,len(c)),b_ub=-b.ravel(),bounds=(None,None),method='highs')
    fit=np.round(ans.x,6);fit[0]+=0.00010
    print('deg',deg,'desired',c[:3],'coef',fit)
    print('min slack',np.min(np.sum(a*fit,axis=-1)-b),'expected',fit@c,'actual',np.mean(Q(t,D(t)+w)-Q(t,D(t)))/np.mean(w))
    print('bound cost',fit@c*np.sum(w)*.257*.12/(399*159)*1.e9/(16*.560678))
for deg in (1,2,3,4):fit(deg)
