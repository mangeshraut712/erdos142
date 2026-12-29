from itertools import combinations,product
from collections import Counter
from math import lcm
counts=Counter()
for n in range(2,14):
 for k in range(3,7):
  for h in range(1,2*n,2):
   for d in range(1,2*n,2):
    for a in range(2*n-(k-1)*d):
     word=[(y//2 if y%2==0 else (y-h)//2,y%2) for y in range(a,a+k*d,d)]
     if min(x for x,e in word)<0: continue
     if len({x for x,e in word})<k:
      assert any(h==i*d for i in range(1,k,2))
      counts['repeat']+=1
      continue
     bad=[]
     for q in (2,3,4,5,7,8,9,11):
      req={(x%q,e) for x,e in word}
      conflict=len({x for x,e in req})<len(req)
      if conflict: bad.append(q)
      if q<=4:
       hits=sum(all(bits[x]==e for x,e in req) for bits in product(range(2),repeat=q))
       assert hits==(0 if conflict else 2**(q-len(req)))
       counts['label']+=1
     assert lcm(*bad)<=abs(__import__('math').prod(x-y for (x,b),(y,c) in combinations(word,2) if b!=c))
     counts['short' if d<=h else 'long']+=1
print(dict(counts))
