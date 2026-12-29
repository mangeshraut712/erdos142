from itertools import product,combinations
count=0
for M in range(1,7):
 V=[(1,)+v for v in product((0,1),repeat=M)]
 for v,w in combinations(V,2):
  for a,b in product(range(-4,5),repeat=2):
   if a or b:
    assert any(a*x-b*y for x,y in zip(v,w))
    count+=1
print(count,'nonzero mixed coefficient vectors verified')
