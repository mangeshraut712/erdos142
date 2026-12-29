from itertools import product
from collections import Counter
from math import gcd,factorial
total=0
for k,D,B in [(3,5,4),(4,5,4),(5,7,3),(6,7,3),(7,11,2)]:
 assert gcd(D,factorial(k))==1
 for u,v in product(range(D),range(1,D)):
  labels=[(u+i*v)%D for i in range(k)]
  assert len(set(labels))==k
  counts=Counter()
  for z in product(range(B),repeat=k):
   b=[i+D*j for i,j in zip(labels,z)]
   t=[2*y-x-w for x,y,w in zip(b,b[1:],b[2:])]
   assert all(a%D==0 for a in t)
   counts[tuple(a//D for a in t)]+=1
   total+=1
  assert max(counts.values())<=B**2
print(total,'label and offset assignments checked')
