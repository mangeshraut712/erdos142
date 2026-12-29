from itertools import product
count=0
for r in (2,3):
 V=list(product(range(2),repeat=r))
 boxes=list(product(list(product(range(2),repeat=2)),repeat=r))
 for bits in product(range(2),repeat=len(V)):
  f=dict(zip(V,bits))
  total=sum(all(f[tuple(pair[i] for pair,i in zip(box,v))] for v in V) for box in boxes)
  assert total*len(V)**len(V)>=len(boxes)*sum(bits)**len(V)
  count+=1
print(count,'Boolean functions checked including degenerate boxes')
