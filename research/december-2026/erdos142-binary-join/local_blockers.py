from collections import Counter
from itertools import combinations
count=0
for n in range(3,13):
 for mask in range(1<<n):
  A=[i for i in range(n) if mask>>i&1]
  if any(a+c==2*b for a,b,c in combinations(A,3)):continue
  E=sum(v*v for v in Counter(a-b for a in A for b in A).values())
  for J in range(2,n+1):
   w=(n+J-1)//J
   X=[a for a in A if a<n-w]
   f=Counter(2*v-u for u,v in combinations(X,2) if u//w==v//w)
   assert all(0<=z<n and z not in A for z in f)
   assert sum(v*v for v in f.values())<=E
   assert 2*J*sum(f.values())>=len(X)**2-J*len(X)
   count+=1
print(count,'set and partition checks')
