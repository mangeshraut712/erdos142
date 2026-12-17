"""Exploratory continuum search; no output used directly as a certificate."""
from analyze_regions import *
import numpy as np
from scipy.optimize import minimize
def eff(r,t,allpanels=False):
    rows=[f for p,group in lower.KNOTS for f in group if allpanels or p==0]
    # Z does not depend on the first coordinate.
    smax=np.maximum.reduce([(a+b*r+c*t)*1.e-6 for a,b,c in rows])
    d=D(t)
    gap=(Q(t,np.maximum(smax,d))-Q(t,d))/(2*lam)
    return np.interp(t,np.arange(1001)*.001,Z[0,:1001])-gap
def baseline(r):return np.interp(r,[.50,.567,.643],[.156,.074,0.])
def mesh_problem(nodes,N=401):
    x=(np.arange(N)+.5)*.5/N
    z=(np.arange(N//2)+.5)*.25/(N//2)+.5
    def add(r):return 1.169*r-.324
    Y=nodes[:,None]
    M=(Y-x)/(Y+x)
    B=2*x/(Y+x)
    i=np.searchsorted(nodes,z,side='left').clip(1,len(nodes)-1)
    p=np.clip((z-nodes[i-1])/(nodes[i]-nodes[i-1]),0,1)
    def val(v):
        g=(1-p)*v[i-1]+p*v[i]
        choices=M+B*v[:,None]
        k=choices.argmin(axis=0)
        w=choices[k,np.arange(len(x))]
        return g,w,k
    gn,wn=baseline(z),W(x)
    def deriv(v):
        g,w,k=val(v)
        a=eff(x,add(x)+w)/(16*2*len(x))*B[k,np.arange(len(x))]
        b=eff(z,add(z)+g,True)/(8*4*len(z))
        def wt(j,x):return np.bincount(j,weights=x,minlength=len(nodes))
        return wt(k,a)-wt(i-1,b*(1-p))-wt(i,b*p)
    def lower(v):
        g,w,k=val(v)
        return diff(x,z,wn,w,gn,g,3)
    def score(v):
        g,w,k=val(v)
        return diff(x,z,wn,w,gn,g,9)
    def diff(x,z,wn,w,gn,g,n):
        t=(np.arange(n)+.5)/n
        gi=w-wn
        a=(gi*eff(x,add(x)+wn+gi*t[:,None])).mean()/(16*2)
        gj=g-gn
        b=(gj*eff(z,add(z)+gn+gj*t[:,None],True)).mean()/(8*4)
        return a-b
    return lower,deriv,score
def opt(nodes,N=601,start=None):
    lower,deriv,score=mesh_problem(nodes,N=N)
    x0=baseline(nodes) if start is None else start
    cons=[]
    for i in range(1,len(nodes)-1):
        a=nodes[i+1]-nodes[i]
        b=nodes[i]-nodes[i-1]
        line=np.zeros_like(nodes)
        line[i-1:i+2]=[a,-a-b,b]
        cons.append(line)
    # convex g increasing slope from at least -1.5.
    l0=np.zeros_like(nodes)
    l0[:2]=[-1,1]
    A=np.array(cons)
    f=lambda u:-1.e4*lower(u)
    df=lambda u:-1.e4*deriv(u)
    options=dict(ftol=1e-9,maxiter=120)
    run=minimize(f,x0,jac=df,method='SLSQP',
                  bounds=[(0,.2)]*(len(nodes)-1)+[(0,0)],
                  constraints=[dict(type='ineq',fun=lambda u:A@u,jac=lambda u:A),
                         dict(type='ineq',fun=lambda u:l0@u+1.75*(nodes[1]-nodes[0]),jac=lambda u:l0)],
                  options=options)
    print(len(nodes),N,run.message,run.nit,'gain',score(run.x)*1.e9)
    print('nodes',nodes.round(5), 'values',run.x.round(6),flush=True)
    return run.x
def evaluate(nodes,values,n=10000):
    lower,deriv,score=mesh_problem(nodes,N=n)
    print('verify raw gain',score(values)*1.e9,flush=True)
if __name__=='__main__':
    for nd in [[.5,.567,.643],[.5,.53,.567,.6,.643,.68],list(np.linspace(.5,.70,21)),list(np.linspace(.5,.70,41))]:
        nd=np.array(nd)
        v=opt(nd,N=901)
        evaluate(nd,v)
