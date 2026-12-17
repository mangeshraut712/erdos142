"""Exploratory finite LP. Numerical output alone has no proof status."""
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import numpy as np


def program(d=20,rad=9,columns=3,echo=False,rat=0,extra=(),sym=True):
    M=rad*d
    nr=M+1+d+1
    mask=[0,1,2,2,3,4,4,4,4,5,5,6,6,7,8,8,8]
    row=[];col=[];val=[];b=[];tags=[]
    def add(tag,L,B=0):
        for j,t in L:
            if t:
                row.append(len(b));col.append(j);val.append(float(t))
        b.append(B);tags.append(tag)
    def F(x):
        return (M+1)+x
    add('anchor',[(3*d,1)],1)
    add('rank0',[(0,1)])
    add('F0',[(F(0),1)])
    for i in range(1,M+1):
        add(('incr',i),[(i-1,1),(i,-1)])
        if 2*i<=M:
            add(('prev',i),[(i,123),(2*i,-104)])
        for j in range(1,min(i,M-i)+1):
            add(('sub',i,j),[(i+j,1),(i,-1),(j,-1)])
            if 2*i+j<=M:
                add(('two',i,j),[(2*i+j,-1),(i,1),(j,1)])
        for j in range(2,len(mask)):
            if mask[j]<=mask[j-1]: continue
            if (2*j-1)*i<=M:
                add(('dig',i,j),[((2*j-1)*i,-1),(i,mask[j])])
    for i in range(1,d+1):
        add(('cdf',i),[(F(i-1),1),(F(i),-1)])
        for j in range(i):
            for u in range(1,min(M,3*(i-j)*(len(mask)-1)//columns)+1):
                q=3*(i-j)
                t,v=divmod(u*columns,q)
                if t+1>=len(mask) or mask[t]==mask[t+1]:
                    if v:continue
                m=mask[t] if not v else mask[t]+v/q*(mask[t+1]-mask[t])
                # A radius B on the common column center error gives
                # image dilation t/(B/2), so rank index 6t/B.
                
                if u<=M:
                    add(('test',j,i,t,u),[(F(i),m),(F(j),-m),(u,-1)])
    if rat:
        from math import gcd
        for p in range(1,rat+1,2):
            for q in range(1,2*rat+6):
                if gcd(p,q)>1: continue
                w=(5*p+1)//2
                u,v=divmod(w,q)
                if u+1>=len(mask): continue
                mv=mask[u]+v/q*(mask[u+1]-mask[u])
                for i in range(1,d+1):
                    for j in range(i):
                        z=(3*(i-j)*p+q-1)//q
                        if z<=M:
                            add(('rat',p,q,j,i,z),[(F(i),mv),(F(j),-mv),(z,-1)])
    if sym:
        for i in range(1,d):
            add(('symm',i),[(F(i),1),(F(d-i),1),(F(d),-1)])
            add(('symm-',i),[(F(i),-1),(F(d-i),-1),(F(d),1)])
    for tag,L in extra:
        add(tag,L)
    c=np.zeros(nr);c[F(d)]=-1
    A=coo_matrix((val,(row,col)),shape=(len(b),nr)).tocsr()
    res=linprog(c,A_ub=A,b_ub=b,method='highs-ipm',options={'threads':1})
    print(d,rad,columns,res.message, -res.fun, len(b),flush=True)
    if echo:
        print('cdf',np.round(res.x[M+1:],3))
        print('r',np.round(res.x[:M+1],3))
        for i,v in enumerate(res.ineqlin.marginals):
            if v< -1e-8:
                print(tags[i],v)
    return res,A,b,tags


if __name__=='__main__':
    for d in (10,20,30,40,60):
        program(d,7,3)

