from compact_cost import *
import move_scan as mod
s=Variation(200,40)
base=mod.cost_integral
for prm in [[.51,.1,1.5,1.886,.32],[.51,.1,1.5,1.888,.32]]:
    mod.cost_integral=base
    x=np.array(prm);X,Z,R,M,*_=s.rate(x,full=True)
    mod.cost_integral=proxy(x,Z,1000,.002)
    X,Z,R,M,C,rate,r0=s.rate(x,full=True)
    print('candidate',prm,rate,r0,M)
    print('X',X.min(),X.max(),'Z',Z.min(),Z.max())
    print('dw',max(abs(np.diff(X[:,:201])).max(),abs(np.diff(X[:,201:])).max())*200,'dv',abs(np.diff(X,axis=0)).max()*40)
    for a in [.06,.065,.07,.075]:
        q=X[40:,:201]-a*(1-np.arange(41)[:,None]/40)*(1-np.arange(201)/200)
        y=q.min(axis=0)[::10]
        print(a,((y-.001)*1000).astype(int))
    for a in [.35,.42,.5,.6]:
        low=X[73:,131:201]-a*(np.arange(131,201)/200-1)
        print(a,low.min(),X[73:,200].max())
    for a in [.9,.95,1,1.05]:
        neg=X[35:41,88:123]-a*(np.arange(88,123)/200-.5)
        print(a,neg.min())
    for i in (0,20,40,60,80):
        print(i,np.round(X[i,0:201:20],4))
    a=np.arange(16,25)[:,None]/40;t=np.arange(24,91)/200
    q=(.278692+1.404124*t-.075628*a+.396183*t*t-.050737*a*t+.001743*a*a)
    print('right',np.max(X[56:65,24:91]/q))
    a=np.arange(3,16)[:,None]/40;t=np.arange(18)/200
    print('high',np.max(X[43:56,0:18]/(.29-.07*a+1.56*t)))
    np.save('replay/moveZ.npy',Z)
