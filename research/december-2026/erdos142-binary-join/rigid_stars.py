from itertools import product
count=0
for k,D in [(3,5),(4,5),(5,7),(6,7)]:
 b=[i+D*8**i for i in range(D)]
 for u,v,r in product(range(D),range(1,D),range(k)):
  J=[j for j in range(k) if j!=r]
  V=[(j-r,b[(u+j*v)%D]-b[(u+r*v)%D]) for j in J]
  for a in product(range(-2,3),repeat=k-1):
   if not any(a):continue
   A=sum(c*x for c,(x,y) in zip(a,V))
   F=sum(c*y for c,(x,y) in zip(a,V))
   if not A:continue
   x,y=next((x,y) for x,y in V if x*F!=A*y)
   q,p=137,97
   assert A*(x*p-y*q)-x*(A*p-F*q)==(x*F-A*y)*q
   count+=1
print(count,'nonzero slope eliminations checked')
