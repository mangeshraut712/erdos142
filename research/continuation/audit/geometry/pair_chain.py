"""Exploration only, following exact positive-wrap dependencies."""
import numpy as np
d=np.load('replay/pair_560765_66_200.npz')
Z=d['Z'][0].astype(float)/1e9
z=np.r_[Z[:1000],Z[1001:]]
s=np.arange(1000)/1000+.0005
p=.4+1.5*s
ints=lambda vals,b:np.interp(b,np.arange(1001)/1000, np.r_[0,np.cumsum(vals)/1000])
A=np.zeros(1000)
for i in range(12):
 A=.5*np.maximum(p-1,0)+.5*ints(A,np.minimum(p,1))
 print(i+1,A.mean())
u=1.169*s-.493
z2=np.r_[.5*(Z[:1000]+Z[1:1001]),.5*(Z[1001:-1]+Z[1002:])]
for j in range(0,20):
 h=j/20
 b=(np.arange(3000)/1000+.0005+h)%2
 B=np.where(b>=1,1,np.interp(b,s,A))
 w=z2*B/4000
 pn=.439+1.5*s
 F=lambda v:np.interp(v,np.arange(3001)/1000,np.r_[0,w.cumsum()])
 lo=np.where(u<.37,np.where(u>=.0915,.37,u),u)
 lo=np.maximum(lo,0)
 total=0
 for k in range(-1,2):
    l=np.maximum(lo,2*k-h)
    top=np.maximum(l,2*k+pn-h)
    total=total+F(top)-F(l)
 print('c2',h,'total',total.mean())
Y0=np.interp(np.maximum(0,lo),np.arange(3001)/1000,np.r_[0,z2.cumsum()])*-.00025+z2.sum()*.00025
print('rand',np.mean(Y0*(.5*np.maximum(pn-1,0)+.5*ints(A,np.minimum(pn,1)))))
