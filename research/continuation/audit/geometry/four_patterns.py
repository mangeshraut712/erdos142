import numpy as np
from itertools import product,combinations
def poly(u,p,q,a=3.,b=2.):
    # centered arcs half lengths 3,2. n carries in units of 9
    A=np.array([[1.,0,0],[0,1,0],[-1,2,9*p],[-2,3,9*(2*p+q)]])
    w=np.where(u,b,a)
    pts=[]
    for i,j in combinations(range(4),2):
        B=A[[i,j]]
        for r,s in product((-1,1),repeat=2):
            d=np.linalg.solve(B[:,:2],[r*w[i],s*w[j]]-B[:,2])
            x=A@np.r_[d,1.]
            if np.max(abs(x)-w)<1.e-8:pts.append(x)
    return np.unique(np.array(pts).round(8),axis=0)
def possibilities(u):
    x,y,z,w=u
    return list(product((-1,1) if x!=z else [0],(-1,1) if y!=w else [0]))
def defect(u):
    return u[0]+u[3]-u[1]-u[2]
def mode(d):return ''.join(map(str,d))
if __name__=='__main__':
 for u in product((0,1),repeat=4):
    for p,q in possibilities(u):
       if p<0 or p==0 and q<=0:continue
       x=poly(u,p,q)
       if len(x)==0:
          if len(poly(u,p*.8,q*.8))==0:continue
       print(mode(u),defect(u),(p,q),len(x),x.tolist())
