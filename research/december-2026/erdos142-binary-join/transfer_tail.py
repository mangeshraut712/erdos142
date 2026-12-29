from fractions import Fraction as F
from math import gcd
tests=hits=0
for H in range(5,42,2):
    C=list(range(0,H,3))
    for w in range(1,1+H//3):
        counts=[]
        for v in range(H):
            for c in range(H):
                counts.append(sum(((2*v+1)*y+c)%H<w for y in C))
                if gcd(v,H)!=1:continue
                for y in C:
                    for step in (1,2,3):
                        a,b,d=[((2*v+1)*z+c)%H for z in (y+step,y,y-step)]
                        r=(2*v+1)*step%H
                        if min(r,H-r)>=w:
                            if b<w:assert a+d-2*b==H;hits+=1
                            if b>=H-w:assert a+d-2*b==-H;hits+=1
        assert sum(counts)==len(C)*H*w
        var=F(sum(x*x for x in counts),H*H)-F(len(C)*w,H)**2
        assert var<=len(C)*H
        tests+=1
print(tests,'phase windows,',hits,'carry checks')
