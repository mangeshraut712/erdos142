import numpy as np, os, lower
T=np.load('replay/state.npz')
X,Z,R=[T[k]*1e-9 for k in ('X','Z','R')]
lam=.560674
def P(X):
 x=np.c_[X[:,:1001],X[:,1002:]]
 y=np.c_[X[:,:1000],X[:,1001:-1]]
 z=np.c_[X[:,1:1001],X[:,1002:]]
 pre=np.c_[np.zeros(len(X)),(y+z).cumsum(axis=1)*.0005]
 def F(t,s):
    j=np.minimum(199,(100+100*t).astype(int))
    a=100+100*t-j
    b=1000*np.clip(s,0,3)
    k=np.minimum(2999,b.astype(int))
    c=b-k
    def fun(j):
      return pre[j,k]+.0005*c*((2-c)*y[j,k]+c*z[j,k])
    return (1-a)*fun(j)+a*fun(j+1)
 return F
Q=P(X)
L=P(Z)
def D(t):return np.maximum(1.414*t-.436,0.)
def W(r):return np.minimum.reduce([(y/1000-r+2*r*z/1000)/(y/1000+r) for y,z in lower.NODES])
def cuts(r,t):
 e=[]
 for p,rows in lower.KNOTS:
    e.append(np.maximum(D(t),np.maximum.reduce([(a+b*r+c*t)*1.e-6 for a,b,c in rows])))
 top=1.414*t+.564
 s=D(t)
 for i in range(7):
    g=lower.KNOTS[i][0]*1.e-6
    h=lower.KNOTS[i+1][0]*1.e-6
    A,B=e[i:i+2]
    slope=(B-A)/(h-g)
    z=A+slope*np.clip((top-A-2*g)/(slope+2),0,h-g)
    s=np.maximum(s,np.where(B+2*h>=top,np.maximum(z,B),0))
 return e[0],s
def compute(N=800):
 r,t=np.meshgrid((np.arange(N)+.5)*(.5/N),(np.arange(N)+.5)*(.5/N))
 ok=t>=1.169*r-.324
 q=1.169*r-.324+W(r)
 e,s=cuts(r,t)
 d=D(t)
 extra=(Q(t,e)-Q(t,d))*ok*(t>=q)*2/(64*lam)
 extra2=(Q(t,s)-Q(t,d))*ok/(64*lam)
 sc=1.e9/(4*N*N)
 for n,x in [('qplus',extra),('qprime',extra2)]:
    print(n,x.sum()*sc)
    print('by r',(x.sum(axis=0).reshape(10,-1).sum(axis=1)*sc).round())
    print('by t',(x.sum(axis=1).reshape(10,-1).sum(axis=1)*sc).round())
 u=(np.arange(N)+.5)/N/2
 t1=np.maximum(1.169*u-.324,0)
 t2=1.169*u-.324+W(u)
 print('Q', ((L(u,t2)-L(u,t1))/16).mean()*5.e8)
 w=u+.5
 low=1.169*w-.324
 cut=np.interp(w,[.5,.567,.643],[.156,.074,0])
 print('g cost', ((L(w,low+cut)-L(w,low))/8).mean()*5.e8)
if __name__=='__main__':compute()
