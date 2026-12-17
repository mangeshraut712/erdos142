from four_patterns import *
from functools import lru_cache
UP=list(product((0,1),repeat=4))
PATS=[(u,p,q) for u in UP for p,q in possibilities(u)]
@lru_cache(None)
def corner(u,p,q):return poly(u,p,q)
def tests(t,delta=0.,b01=None):
 if b01 is None:b01=t
 for (u,p,q),(v,r,s) in product(PATS,repeat=2):
    if p==q==r==s==0:continue
    if next(k for k in [p,q,r,s] if k)!=1:continue
    f,g=defect(u),defect(v)
    x=corner(u,p*(1+delta)+b01*r,q*(1+delta)+b01*s)
    y=corner(v,r*(1+delta)+t*p,s*(1+delta)+t*q)
    if not(len(x)>2 and len(y)>2):continue
    yield u,v,(p,q,r,s),f,g,x,y
def value(x):return (x**2)@np.r_[1,-1,-1,1]
def scan(t):
 from collections import Counter
 d=Counter()
 for u,v,c,f,g,x,y in tests(t):
    if f+g>0: continue
    d[(f,g)]+=1
    if f<g:continue
    print(mode(u),mode(v),c,f,g,len(x),len(y),round(value(x).min()+value(y).min(),3))
 print(t,d)
if __name__=='__main__':scan(.16)
