import numpy as np
from itertools import product
from scipy.optimize import linprog

def patterns(a,b):
 L=np.array([a,b])
 for ups in product((0,1),repeat=4):
    if ups[0]>ups[-1]:continue
    for n1 in range(-2,3):
      for n2 in range(-2,3):
        # indices y0,y1 in [0,a], y2=2y1−y0−n1,
        # y3=3y1−2y0−2n1−n2; n1,n2 are signed second deficits
        x,y,z,w=ups
        if (n1-z-x)%2 or (n2-w-y)%2:continue
        T=np.array([[1,0,0],[0,1,0],[-1,2,-n1],[-2,3,-2*n1-n2]])
        def corners():
            for i in range(4):
                for j in range(i):
                    A=T[[i,j]]
                    if np.linalg.det(A[:,:2])==0:continue
                    for h,k in product([0,1],repeat=2):
                        p=np.linalg.solve(A[:,:2],L[[ups[i],ups[j]]]*[h,k]-A[:,2])
                        v=T@np.r_[p,1.]
                        if min(v)>-1.e-9 and max(v-L[list(ups)])<1.e-9:yield v
        Z=np.unique(np.array(list(corners())).round(12),axis=0)
        if len(Z)<3:continue
        yield ups,(n1,n2),Z

def trial(a,b,show=False):
 s=np.r_[1,-1,-1,1]
 A=[]
 for up,(n1,n2),Z in patterns(a,b):
    if n1==n2==0:continue
    if show: print(''.join(map(str,up)),n1,n2,len(Z), (Z**2@s).min(),up@s)
    for v in Z:
        A.append([n1+n2,-(up@s),1,(v**2)@s])
 if not A:return 1,None
 A=np.array(A)
 r=linprog([0,0,-1],A_ub=A[:,:-1],b_ub=A[:,-1],bounds=[(-100,100)]*3)
 return r.x[2],r.x
if __name__=='__main__':
 for a in [1,.95,.9,.85,.8,.75,.7,.65,.6]:
    for b in [1.12-a+.001,1.15-a+.001]:
        print(a,b,trial(a,b))
 print(trial(.8,.33,True))
