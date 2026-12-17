"""Exploratory entropy estimates for fiberwise endpoint projection."""
import math
from scipy.optimize import minimize_scalar,brentq
from math import exp,log
def h(x):
 if x in (0,1):return 0
 return -x*math.log(x)-(1-x)*math.log(1-x)
def cost(s,x):
 return math.log(-math.expm1(-s)/s)+x*s
def tilt(s,x,lo,hi):
 p=min(hi,max(lo,1/(1+math.exp(s/2))))
 return s*x+math.log(-math.expm1(-s/2)/s)+h(p)-p*s/2
def bound(x,lo=0,hi=1):
 return minimize_scalar(tilt,args=(x,lo,hi),bounds=(1e-8,100),method='bounded').fun
def proj(r,show=False):
 def vals(x):
    return bound(x,r,1),bound(1-2*x,0,1-2*r)-math.log(2)+h(r)
 x=brentq(lambda x:vals(x)[0]-vals(x)[1],.23,.45)
 v=vals(x)[0]
 s=minimize_scalar(tilt,args=(x,r,1),bounds=(1e-8,100),method='bounded',options={'xatol':1e-10}).x
 t=minimize_scalar(tilt,args=(1-2*x,0,1-2*r),bounds=(1e-8,100),method='bounded',options={'xatol':1e-10}).x
 if show:print(f'{r:.9f} {h(r):.9f} {x:.9f} {math.exp(v):.9f} {s:.9f} {t:.9f} {1/(1+exp(s/2)):.7f} {1/(1+exp(t/2)):.7f}')
 return math.exp(v)
if __name__=='__main__':
 for i in range(25,50):proj(i/100,True)
 r=minimize_scalar(lambda r:-proj(r),bounds=(.25,.49),method='bounded',options={'xatol':1e-10}).x
 proj(r,True)
