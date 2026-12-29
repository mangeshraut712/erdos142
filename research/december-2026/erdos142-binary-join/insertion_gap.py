from itertools import product
tested=0
for q in range(3,15):
    for b in range(1,6):
        for z in product(range(10),repeat=3):
            if len({i%(2*b) for i in z})!=1: continue
            h=z[0]+z[2]-2*z[1]
            if not h: continue
            for y in range(q-2):
                for step in range(1,(q-1-y)//2+1):
                    a=[(30+i)*q+y+j*step for j,i in enumerate(z)]
                    for j,t in enumerate((-h,h//2,-h)):
                        v=a.copy()
                        v[j]+=q*t
                        assert t%b==0 and v[j] not in a and v[0]+v[2]==2*v[1]
                        assert len(set(v))==3 and 0<=min(v)<=max(v)<70*q
                        tested+=1
print(tested,'nonzero translations checked')
