from fractions import Fraction as F
for k,a,l in [(3,F(119,50),F(18,25)),(4,F(301,100),F(41,25)),(5,F(414,100),F(232,100)),(6,F(527,100),F(305,100))]:
    d=F(k,2)+[0,F(1,2),1,F(1,2)][k%4]
    D=k*(k-1)//2
    p=1-d/a
    def sign(t):return p-l*t*t+p*l*t*(D-1)/D
    lo,hi=p,F(1)
    for i in range(32):
        mid=(lo+hi)/2
        if sign(mid)>=0:lo=mid
        else:hi=mid
    upper=l+D*a/d*(1-p/hi)*(1-l*lo/D)**D
    assert upper<a
    print(k,a,l,'verified slack >',int((a-upper)*10**6),'/ 1000000')
