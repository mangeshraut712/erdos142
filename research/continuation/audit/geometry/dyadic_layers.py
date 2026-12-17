from scipy.optimize import minimize_scalar,brentq
from math import log,exp
def f(q,u):
    if u<1e-8:return log(q)
    return log((1-exp(-u))/(1-exp(-u/q)))
def B(q,c):
    if c<=0:return 0
    if c>=.5*(q-1)/q:return log(q)
    return minimize_scalar(lambda u:f(q,u)+u*c,bounds=(0,40),method='bounded').fun
def upper(q,a):
    z=1-1/q
    x=brentq(lambda x:B(q,x)-a-B(q/2,z-2*x),.0001,z/2-.0001)
    return exp(B(q,x))/q
if __name__=='__main__':
 a=log(1.947863916)
 for k in range(2,13):
    q=2**k
    print(q,upper(q,a))
