import numpy as np
X,Z=np.fromfile('replay/signed-expl.bin',dtype=np.int64).reshape(2,201,3002)
a=np.arange(40,61,dtype=np.int64)[:,None]*10
w=np.arange(120,451,dtype=np.int64)[None,:]
P=278692*10**6+(1404124*w-75628*a)*1000+396183*w*w-50737*a*w+1743*a*a
print('right',np.max(1000*X[140:161,120:451]/P))
a=np.arange(9,38,dtype=np.int64)[:,None]; w=np.arange(86,dtype=np.int64)[None,:]
print('high',np.max(X[109:138,:86]/(290000000-700000*a+1560000*w)))
for rate in [550,600,650,700]:
    x=np.arange(1001,dtype=np.int64)
    p=(X[100:,:1001]-rate*(1000-x)*np.arange(100,-1,-1,dtype=np.int64)[:,None]).min(axis=0)
    knots=p[::50]//1000000-2
    print(rate,knots)
    print((p-np.interp(x,x[::50],knots)*1e6).min())
print('edges',X[187:,1000].max(),X[60:75,0].min(),X[:,0].min())
print('derivs',abs(X[1:,:]-X[:-1,:]).max(axis=0).argmax())
for i in [0,100,200]:
 print(i,X[i,:1001:50])
