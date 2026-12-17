"""Exploratory grid test for 4-term endpoint sum convexity modulo N."""
import numpy as np
from scipy.optimize import linprog
from itertools import product,combinations
from functools import lru_cache
s=np.r_[1,-1,-1,1]
@lru_cache(None)
def shapes():
 out=[]
 for a,b in product([-1,0,1],repeat=2):
    T=np.array([[1,0,0],[0,1,0],[-1,2,-a],[-2,3,-2*a-b]])
    Z=[]
    for i,j in combinations(range(4),2):
        A=T[[i,j]]
        for g,h in product([0,1],repeat=2):
            p=np.linalg.solve(A[:,:2],[g,h]-A[:,2])
            v=T@np.r_[p,1.]
            if min(v)>-1.e-10 and max(v)<1+1.e-10:Z.append(v)
    Z=np.unique(np.array(Z).round(12),axis=0)
    # Nonempty half-open cells iff no coordinate constantly 1
    if len(Z) and np.max(Z.mean(axis=0))<1-1.e-7:out.append((a,b,Z))
 return out
@lru_cache(None)
def constraints(N,shrink=.0,extra=0,mirror=0):
 rows={}
 for j,k in product(range(N),repeat=2):
   for a,b,Z in shapes():
       m=(2*k-j+a)%N
       n=(2*m-k+b)%N
       labels=[j,k,m,n]
       key=sum(1<<u for u in set(labels))
       vals=rows.setdefault(key,[])
       if extra>0:
           pts=Z.tolist()
           for x,y in combinations(Z,2):
               for t in np.arange(1,extra+1)/(extra+1):pts.append(t*x+(1-t)*y)
           Z=np.array(pts)
       for x in Z:
           if shrink:
               if min(x)<shrink or max(x)>1-shrink:continue
           # D of local quadratic = x²s. target ≥0.01*distance², d≈0 pays itself.
           diff=(k-j+x[1]-x[0])
           goal=.01*((2*diff+N/2)%N-N/2)**2
           v=np.bincount(labels,-s,minlength=N)
           w=np.bincount(labels,-s*x,minlength=N)
           top=s@(x**2)-goal
           if mirror:
               h=np.bincount(labels,-s*(x**2),minlength=N)
               row=np.r_[v,w,h,top]
           else:row=np.r_[v,w,top]
           if max(abs(row[:-1]))<1.e-8 and top>=-1.e-8:continue
           vals.append(row)
 return {q:np.array(r) for q,r in rows.items() if r}
@lru_cache(None)
def rows_n(N,extra=0,mirror=0):
 d=constraints(N,0.,extra,mirror)
 return [(q,array) for q,array in d.items()]
def solve(N,S,extra=0,mirror=0):
 w=sum(1<<u for u in S)
 A=np.concatenate([arr for q,arr in rows_n(N,extra,mirror) if w&q==q])
 bds=[(-1.e5,1.e5)]*(2*N)+[(0,1.e5)]*(mirror*N)
 r=linprog(np.zeros(len(bds)),A_ub=A[:,:-1],b_ub=A[:,-1],bounds=bds)
 return r
def necklace(N,S):
 m=min(S)
 if m:return False
 return all(S<=tuple(sorted(((x-i)*z)%N for x in S)) for i in S for z in (1,-1))
def run(N,size,extra=0,mirror=0):
 count=0
 poss=[]
 for S in combinations(range(N),size):
    if not necklace(N,S):continue
    count+=1
    r=solve(N,S,extra,mirror)
    if r.success:
        poss.append(S)
        if len(poss)>=5:break
 print(N,size,'tried',count,'found',poss,flush=True)
 return poss
if __name__=='__main__':
 for N in range(5,18):
    if run(N,int(.560679*N)+1,0,1):break
