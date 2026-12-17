import numpy as np
X,Z=np.fromfile('replay/cells.bin',dtype=np.int64).reshape(2,201,3002)
for p in [.07,.071,.075,.08]:
 a=np.arange(101)[:,None]/100;t=np.arange(1001)/1000
 y=X[100:,:1001]/1e9-p*(1-a)*(1-t)
 m=y.min(axis=0)
 q=m[::50]
 print('knot',p,(1000*q).astype(int))
 print((1000*(m-np.interp(t,t[::50],q))).min())
for a in np.arange(.40,.51,.01):
 q=X[185:,660:1001]/1e9 - a*(np.arange(660,1001)/1000-1)
 print('tail',a,q.min())
for a in np.arange(.8,1.0,.02):
 q=X[88:101,443:611]/1e9-a*(np.arange(443,611)/1000-.5)
 print('neg',a,q.min())
a=np.arange(40,61,dtype=np.int64)[:,None]*10
w=np.arange(120,451,dtype=np.int64)[None,:]
P=278692*10**6+(1404124*w-75628*a)*1000+396183*w*w-50737*a*w+1743*a*a
print('right',np.max(1000*X[140:161,120:451]/P))
a=np.arange(9,38,dtype=np.int64)[:,None]; w=np.arange(86,dtype=np.int64)[None,:]
print('high',np.max(X[109:138,:86]/(290000000-700000*a+1560000*w)))
