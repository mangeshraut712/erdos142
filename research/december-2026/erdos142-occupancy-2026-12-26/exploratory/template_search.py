from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
import numpy as np
from itertools import combinations,product
def optimize(m,R,cut,maxTime=40):
    P=[(i,x) for i in range(m) for x in range(-R,R+1)]
    ix={a:i for i,a in enumerate(P)}
    T=set()
    for i,x in P:
      for j,y in P:
        k=(2*j-i)%m
        for z in range(-R,R+1):
          if abs(x+z-2*y)>4 or (x!=y and x+z==2*y and (i-x-j+y)%m==0):
            T.add(tuple(sorted(set((ix[i,x],ix[j,y],ix[k,z])))))
    I=[];J=[];b=[]
    for S in sorted(T,key=len):
        I.extend([len(b)]*len(S));J.extend(S);b.append(len(S)-1)
    # search a witness with at least one full column, normalized to offsets 0,1,2
    low=np.zeros(len(P))
    for x in range(3): low[ix[0,x]]=1
    A=coo_matrix((np.ones(len(I)),(I,J)),shape=(len(b),len(P))).tocsc()
    out=milp(-np.ones(len(P)),integrality=np.ones(len(P)),bounds=Bounds(low,1.0),constraints=LinearConstraint(A,-np.inf,np.array(b)),options={'time_limit':maxTime})
    if out.x is not None:
      S=[p for p,i in ix.items() if out.x[i]>.5]
      actual=[[x for i,x in S if (i-x)%m==a] for a in range(m)]
      print(m,R,len(S),out.status,out.mip_dual_bound,actual,flush=True)
      if len(S)>2*m:print('WIN',S,flush=True)
    else:print(m,out.message,flush=True)
if __name__=='__main__':
 for m in range(2,17):optimize(m,4,0,15)
