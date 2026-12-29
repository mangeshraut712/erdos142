from itertools import combinations
from math import factorial,gcd
count=0
for k in range(3,9):
 for H in range(3,81):
  if gcd(H,factorial(k-1))!=1:continue
  supports=set()
  for d in range(1,(2*H-1)//(k-1)+1):
   for u in range(H):
    if not H<=u+(k-1)*d<2*H:continue
    X=[(u+i*d)%H for i in range(k)]
    assert len(set(X))==k
    assert [v-w for w,v in zip(X,X[1:])].count(d-H)==1
    supports.add(tuple(sorted(X)))
    count+=1
  if k==3:
   assert supports=={s for s in combinations(range(H),3) if any(abs(sum(s)-3*y)==H for y in s)}
print(count,'one-wrap words checked')
