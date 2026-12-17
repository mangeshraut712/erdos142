"""Floating search only. Final certificate uses separate rational bounds."""
from math import log,exp,expm1
from scipy.optimize import minimize_scalar,brentq

def H(x):
    if x<=0:return 0.
    if x>=.5:return log(2)
    return -x*log(x)-(1-x)*log(1-x)
def count(t,q=0):
    def r(u):
        return t*u+log(-expm1(-u)/(q*(-expm1(-u/q)) if q else u))
    res=minimize_scalar(r,bounds=(1e-6,10),method='bounded')
    return res.fun,res.x
def eff(x,q):
    a=H((1-x)/2)
    u=brentq(lambda t:count(t,q)[0]-count(1-1/q-2*t,q/2)[0]+log(2)-a,.30,.3334)
    h,t=count(u,q)
    _,v=count(1-1/q-2*u,q/2)
    h4=a+H(x)-2*log(2)
    return h4,h,[u,t,v]
for i in range(8,24):
    q=2**i
    x=brentq(lambda x:eff(x,q)[0]-eff(x,q)[1],.18,.245)
    h4,h,coeff=eff(x,q)
    print(i,'x=',x,'a2=',exp(H((1-x)/2))/2,'u,t,v',*coeff,'rate',exp(h), 'loss',(-8*h)**.5)
