from fractions import Fraction as F
from itertools import accumulate
def center(z):
 z=list(z)
 m=F(sum(z),len(z))
 return tuple(x-m for x in z)
def residual(v,d):
 assert sum(v)==0
 for i in range(d+1):
    v=center(accumulate((0,)+tuple(v[:-1])))
 return v
if __name__=='__main__':
 from wordscan import *
 for d,k,w in [(8,16,F(1,50)),(4,17,F(1,4)),(2,23,F(3,5))]:
    G=allwords(d,k,w)
    s={}
    for v,t in sorted(G.items(),key=lambda v:v[1]):
        h=period(v)
        if h in s:continue
        s[h]=1
        r=residual(v[:h],d)
        print(d,h,str(max(r)-min(r)),','.join(str(x-min(r)) for x in r))
