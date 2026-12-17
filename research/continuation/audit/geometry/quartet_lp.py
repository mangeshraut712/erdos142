"""Relaxed search for a sumset obstruction at a dyadic scale."""
from math import ceil
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import lil_matrix

def kneser(m,i,j):
    return min((ceil(i/h)+ceil(j/h)-1)*h for h in [1<<k for k in range(m.bit_length())])

def run(m,s,kind='weak',bmin=None):
    w=6*m
    b,d,a,x,y,z=np.arange(w).reshape(6,m)
    c=np.zeros(w); c[a]=1;c[b]=-2 if kind=='weak' else -1
    obj=s*m-m/2 if kind=='weak' else s*m
    lower=np.zeros(w); upper=np.ones(w)
    upper[b]=1-s; upper[d]=min(1,2*s)
    lower[d[0]]=s
    integrality=np.zeros(w)
    integrality[np.r_[x,y,z]]=1
    R=[];L=[];H=[]
    def add(p,lo=-np.inf,hi=np.inf):
        R.append(p);L.append(lo);H.append(hi)
    for group in (b,d,a,x,y,z):
        for i,j in zip(group,group[1:]):
            add({i:1,j:-1},lo=0)
    for i in range(m):
        add({b[i]:1,x[i]:s-1},hi=0)
        add({d[i]:1,y[i]:-min(1,2*s)},hi=0)
        add({a[i]:1,z[i]:-1},lo=0)
    add({i:1 for i in d},lo=s*m/2,hi=s*m/2)
    add({i:1 for i in b},lo=m*(bmin if bmin else (1-s)/2),hi=m/2)
    lower[x[m//2]]=1
    if m>2:lower[y[m//4]]=1
    for i in range(m):
        for j in range(m):
            k=kneser(m,i+1,j+1)-1
            add({b[i]:1,d[j]:1,x[i]:1,y[j]:1,a[k]:-1,z[k]:-1},hi=2)
    mat=lil_matrix((len(R),w))
    for i,r in enumerate(R):
        for j,z0 in r.items():mat[i,j]=z0
    out=milp(c,integrality=integrality,bounds=Bounds(lower,upper),
             constraints=LinearConstraint(mat.tocsr(),np.array(L),np.array(H)),
             options={'threads':1,'time_limit':10,'mip_rel_gap':1e-8})
    if out.x is not None:
        print('m',m,'s',s,'gap',(out.fun-obj)/m,'status',out.status,flush=True)
        if out.fun-obj<-1e-6: 
            for j in (b,d,a):print(np.round(out.x[j],5))
    else:print('m',m,'s',s,'status',out.status)
if __name__=='__main__':
    import sys
    for m in map(int,sys.argv[1:]):
        for s in (.1,.2,.25,.275,.3,1/3,.375,.4,.45):
            run(m,s)
