from math import gcd
from itertools import permutations
n=25
count=reverse=short=extra=0
for h in range(1,n,2):
    hits=set()
    for q in (4,8,16,32):
        for s in (0,q//2):
            r=[(pow(h,-1,q)*x+s)%q for x in range(n)]
            f=[((q-1)*x+h*(r[x]-s))//q for x in range(n)]
            for x,y,z in permutations(range(n),3):
                if f[x]+f[z]!=2*f[y] or (f[x]==f[z] and (x-z)%h==0):continue
                if all(r[i] in (0,q-1) for i in (x,y,z)):continue
                if x+z==2*y:continue
                if (x+z-2*y)%h:
                    assert gcd(h,q-1)>1
                    extra+=1
                    continue
                assert abs(x+z-2*y)==h
                reverse+=1
                hits.add((x,y,z))
    for x,y,z in permutations(range(n),3):
        if abs(x+z-2*y)!=h or abs(x-y)==h or abs(y-z)==h or abs(x-z)==h:continue
        a=abs(x-y) if (x-y)%2==0 else abs(z-y)
        q=2*(a&-a)
        rs=[(pow(h,-1,q)*v)%q for v in (x,y,z)]
        good=0
        for s in (0,q//2):
            r=[(v+s)%q for v in rs]
            f=[((q-1)*v+h*(t-s))//q for v,t in zip((x,y,z),r)]
            if f[0]+f[2]==2*f[1] and (f[0]!=f[2] or (x-z)%h!=0) and any(t not in (0,q-1) for t in r):good+=1
        assert good==1 and (x,y,z) in hits
        count+=1
        short+=abs(x-z)<h
print(count,'forward,',short,'short,',reverse,'reverse',extra,'filtered')
