from project_rank import *
from functools import lru_cache
from math import expm1
def finite_m(s,k):
 if s<1e-7:return (k-1)/2
 return 1/expm1(s)-k/expm1(k*s)
def entropy(k,r):
 if r<=0:return 0
 if r>=(k-1)/2:return log(k)
 t=brentq(lambda s:finite_m(s,k)-r,0,680/k)
 return r*t+log(expm1(-k*t)/expm1(-t))
def tails(k,s,r,upper):
 gt=finite_m(s,k)>=r
 if gt != upper:return log(expm1(-k*s)/expm1(-s))
 return entropy(k,r)-r*s
def optk(k,r,show=False):
 a=entropy(k,r)
 def val(s,x,center):
    if not center:return cost(s,x)+tails(k,s,r,False)-log(k)
    return a+cost(2*s,k/2-x)+tails(k//2,2*s,(k-1)/2-r,True)-log(k)
 def opt(x,center):
    return minimize_scalar(val,args=(x,center),bounds=(1e-8,300/k),method='bounded')
 try:x=brentq(lambda x:opt(x,False).fun-opt(x,True).fun,0,k/2)
 except ValueError:return 0
 s,t=opt(x,False),opt(x,True)
 ret=exp(s.fun)
 if show:print(f'{k=} {r:.6f} {a:.8f} {x:.6f} {s.x:.6f} {t.x:.6f} {ret:.9f}',flush=True)
 return ret
for k in (2,4,8,16,32):
 for i in range(1,11):
    optk(k,i*(k-1)/20,True)
 r=minimize_scalar(lambda r:-optk(k,r),bounds=(.05,(k-1)/2),method='bounded').x
 optk(k,r,True)
