import numpy as np
from scipy.optimize import linprog
from new_profile import *
from analyze_regions import X
def fit(tt,ss,ym=.47,zm=.28):
    T,S=np.meshgrid(tt,ss)
    p=np.stack([np.ones_like(T),T/100,S/1000],axis=-1)
    target=X[100+T,S]
    r=linprog([1,ym,zm],A_ub=-p.reshape(-1,3),b_ub=-target.ravel(),bounds=(None,None))
    def rate(x):return x[0]+x[1]*ym+x[2]*zm
    print(tt.min(),tt.max(),ss.min(),ss.max(),r.x,'diff',rate([.263,-.075,1.59])-r.fun, 'max at',np.where((np.sum(p*r.x,axis=-1)-target)<1.e-6)[0][:12])
for l,h in [(120,450),(120,230),(230,350),(350,450),(120,180),(180,240),(240,300),(300,360),(360,450)]:
    for a,b in [(40,60),(40,51),(51,60)]:
        fit(np.arange(a,b+1),np.arange(l,h+1),ym=.47,zm=(l+h)/2000)
