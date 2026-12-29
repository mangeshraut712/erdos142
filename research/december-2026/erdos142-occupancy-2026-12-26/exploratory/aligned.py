from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
import numpy as np
from itertools import combinations,product
import sys
def search(m,R,P=5,time=12):
    V=[(i,x) for i in range(m) for x in range(R)]
    ix={a:i for i,a in enumerate(V)}
    T=set()
    for i,x in V:
      for j,y in V:
        for z in range(R):
          d=x+z-2*y
          if d%P:continue
          k=(2*j-i-d//P)%m
          if d!=0 or (i==j and x!=y):
            T.add(tuple(sorted(set((ix[i,x],ix[j,y],ix[k,z])))))
    I=[];J=[];b=[]
    for S in sorted(T,key=len):
        I.extend([len(b)]*len(S));J.extend(S);b.append(len(S)-1)
    low=np.zeros(len(V));low[ix[0,0]]=1
    A=coo_matrix((np.ones(len(I)),(I,J)),shape=(len(b),len(V))).tocsc()
    out=milp(-np.ones(len(V)),integrality=np.ones(len(V)),bounds=Bounds(low,1.0),constraints=LinearConstraint(A,-np.inf,np.array(b)),options={'time_limit':time})
    if out.x is not None:
      S=[p for p,i in ix.items() if out.x[i]>.5]
      actual=[[x for i,x in S if i==a] for a in range(m)]
      print(m,R,len(S),out.status,out.mip_dual_bound,actual,flush=True)
    else:print(m,out.message,flush=True)
for R in (5,9):
 for m in range(1,22):search(m,R)
