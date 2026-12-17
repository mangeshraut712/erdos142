from third_cert import old,np,KNOTS
d=np.load('replay/pair_560765_66_200.npz')
X,Z,R=d['X'],d['Z'],d['R']; old.RATE=560765; old.NODES=KNOTS
I=old.primitive(Z); c=old.cut(2); M=R*10**6//old.RATE; U=10**6
u,b=c; G,W=old.geometry(); g=old.grid
L=2*(I(g,np.minimum(u,U))-I(g,np.maximum(u-U,0)+G)+M*np.maximum(u-U,0)//U)
H=I(g,np.full_like(g,3*U))-I(g,u)
Q=I(g[:501],u[:501]-U+W)-I(g[:501],np.maximum(u[:501]-U,0)); Q=np.r_[Q,np.zeros(500)]
q=L+H+Q
for i in range(495,801,30):
 print('A',i,np.mean(q[:i])/4e9)
print('Z',[(j,round(Z[0,j+1001]/1e9,4)) for j in range(0,1001,50)])
r=g[374:]
Y=(I(r,439000+1500*r)-I(r,np.full_like(r,U)))/1e9
print('B',np.trapezoid(Y)/4000)
for m in range(-5,36):
 e=m*.05
 ylo=1169*r-493000
 def Yshift(d):
    b0=np.maximum(ylo,round(1e6*d))
    b1=np.maximum(b0,np.minimum(3000000,round((.439+d-1)*1e6)+1500*r))
    return I(r,b1)-I(r,np.maximum(0,b0))
 if e>=0:print('B shifted',round(e,3), np.trapezoid(Yshift(e)+Yshift(e+2))/4e12)
r=g[374:]
lo=np.minimum(np.maximum(1169*r-493000,400000),880000)/U
print('C',M/1e9*np.trapezoid((.48**2-(lo-.4)**2)*.75)/8000)
