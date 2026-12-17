"""Private exploration of continuum interval capacity constraints."""
from collections import Counter
from itertools import combinations
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
import numpy as np

class LP:
    def __init__(self,a,b,maxh=1):
        n=a+2*b
        self.a=a;self.b=b;self.n=n
        self.mh=mh=int(n*maxh)
        self.shape=a+mh+2
        self.x=[];self.y=[];self.z=[];self.costs=[];self.names=[]
        def add(*args,note=''):
            self.add(list(args),note)
        H=lambda i:a+1+i
        self.H=H
        for i in range(a):
            add((i,1),(i+1,-1))
            for j in range(i+1,a+1):
                add((j,1),(i,-1),(H(j-i),-1))
                add((a,2),(i,-1),(j,-1),(H(a+b-i-j),-1))
        for i in range(1,mh+1):
            add((H(i-1),1),(H(i),-1))
            for j in range(1,min(i,mh-i)+1):
                add((H(i+j),1),(H(i),-1),(H(j),-1))
                if 2*i+j<=mh:
                    add((H(i),1),(H(j),1),(H(2*i+j),-1))
            for u,r in [(3,2),(7,3),(9,4),(23,6),(27,8)]:
                if u*i<=mh:
                    add((H(i),r),(H(u*i),-1))
            j=7*i//11
            if j>0:add((H(j),1),(H(i),-.999998))
        self.bounds=[(0,.5)]*(a+1)+[(0,None)]*(mh+1)
        self.bounds[0]=(0,0);self.bounds[a]=(.5,.5)
        self.bounds[H(0)]=(0,0)
        for i in range(a,b+1): self.bounds[H(i)]=(.5,.5)
        for i in range(a+b,n+1): self.bounds[H(i)]=(1,1)
    def add(self,terms,note='',rhs=0):
        for i,w in terms:
            self.x.append(len(self.costs));self.y.append(i);self.z.append(w)
        self.costs.append(rhs)
        self.names.append(note)
    def solve(self,objective=None,verbose=True):
        M=coo_matrix((self.z,(self.x,self.y)),shape=(len(self.names),self.shape)).tocsr()
        c=np.zeros(self.shape)
        if objective:
            for i,w in objective:c[i]=w
        r=linprog(c,A_ub=M,b_ub=self.costs,bounds=self.bounds,method='highs')
        if verbose:
            print(self.a,self.b,round((self.a+self.b)/self.n,6),len(self.names),r.status,r.fun,flush=True)
            if r.success:
                print('masses',np.round(np.diff(r.x[:self.a+1]),5).tolist(),flush=True)
                print('ranks',np.round(r.x[self.H(0):self.H(self.a)],5).tolist(),flush=True)
        return r
    def stageA(self,trim,stretch=1):
        a,b=self.a,self.b
        for u in range(trim+1):
          for r in range(trim+1):
            for t in range(b//2-stretch,b//2+stretch+1):
                v=max(2*t-b-u,0)
                if v>trim: continue
                for x in range(max(a-r-t+1,u+1),a-r):
                    w=min((t+u-x)//2,x+t+r-a,a-r-x)
                    s=max(0,(2*a-b-t-r-v+1)//2,2*a-2*r-b-t-x)
                    if w<=0 or s>trim or a-s-v<=0:continue
                    self.add([(x+w,1),(x,-1),(u,-1),(a,-2),(a-r,1),(a-s,1),(v,-1)],('A',u,r,t,v,x,w,s))
    def stageB(self,trim,stretch=1):
        a,b=self.a,self.b
        for u in range(trim+1):
          for r in range(trim+1):
            for t in range(b//4-stretch,b//4+stretch+1):
                v=max(4*t-b-u,0)
                if v>trim:continue
                for x in range(max(a-r-t+1,u+1),a-r):
                    s=max(0,(2*a-b-2*t-r-v+1)//2,2*a-2*r-b-2*t-x)
                    if s>trim or a-s-v<=0:continue
                    for y in range(max(u+1,x-t,2*a-2*r-b-s-t),x):
                      for w in range(1,min((t+y-x)//2,x+t+r-a,a-r-x,(u+b+s+2*t)//2-x)+1):
                        z=min(y,(t+y+u)//2,t+2*y-x-w)
                        if z<=u:continue
                        self.add([(x+w,1),(x,-1),(z,1),(y,-1),(u,-1),(a,-2),(a-r,1),(a-s,1),(v,-1)],('B',u,r,t,v,x,w,s,y,z))

if __name__=='__main__':
    for m in [8,9,10,11,12,14,16,18,20,22,24]:
        L=LP(3*m+1,4*m)
        L.stageA(3,2)
        L.stageB(3,2)
        L.solve()

