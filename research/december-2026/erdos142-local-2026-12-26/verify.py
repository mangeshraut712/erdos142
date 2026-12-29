from itertools import product, combinations
from math import gcd
from collections import Counter
tot=Counter()
for p in range(1,10):
 for w in range(1,(p+1)//2+1):
  for i,j,h in product(range(p+w),repeat=3):
   s=i+h-2*j
   if s%p: continue
   assert abs(s)<=2*p
   if abs(s)!=2*p: continue
   tot['extreme']+=1
   assert max(i,j,h)>=p
   for r,b in enumerate((i,j,h)):
    if b<p: continue
    assert (r==1)==(s==-2*p)
    assert all(min((b-z)%p,(z-b)%p)<=2*w-2 for z in (i,j,h))
    tot['extra roles']+=1
for n in range(3,10):
 for t in range(1,n):
  for p in range(1,t+1):
   if t%p: continue
   a=t//p
   for l in range(p):
    if gcd(1+a*l,p)!=1: continue
    for c in range(p):
     f=lambda x:(l*x+c)%p
     for w in range(1,(p+1)//2+1):
      for mask in range(1<<n):
       U=[x for x in range(n) if mask>>x&1]
       Y={x+a*f(x):(x,f(x)) for x in U}
       assert len(Y)==len(U)
       E=[x for x in U if f(x)<w and x+t not in U]
       for x in E:
        z=x+a*f(x)+t
        assert z not in Y
        Y[z]=x,f(x)+p
       count=Counter()
       for b,d in combinations(sorted(Y),2):
        if 2*d-b not in Y: continue
        P=[Y[b],Y[d],Y[2*d-b]]
        (x,i),(y,j),(z,h)=P
        delta=x+z-2*y
        assert delta in (0,t,-t,2*t,-2*t)
        tot['images']+=1
        if len({x,y,z})<3:
         tot['repeated']+=1
         continue
        key=min(x,z),y,max(x,z)
        count[key]+=1
        assert count[key]<=8
        if abs(delta)==2*t:
         tot['distinct extreme']+=1
         assert any(u in E and (delta==2*t)==(u==y) and
                    all(min(l*(u-v)%p,l*(v-u)%p)<=2*w-2 for v in (x,y,z))
                    for u,label in P if label>=p)
       tot['sets']+=1
print(tot)
# p=2,w=2, a=2,l=1,c=0. Labels 3,0,3 give 3p.
# x=1, y=10, z=7 map to 7,10,13.
assert 1+7-2*10==-3*4 and 7+13==2*10
