from itertools import combinations
tests=0
for n in range(3,16):
 for g in range(n,0,-1):
  rows=[A for A in combinations(range(n),g) if all(x+z!=2*y for x,y,z in combinations(A,3))]
  if rows:break
 for A in rows:
  if sum(A)!=max(map(sum,rows)):continue
  for a,c in combinations(A,2):
   if (a+c)%2:continue
   m=(a+c)//2
   assert m not in A
   assert any(sum((x,y,m))==3*sorted((x,y,m))[1] for x,y in combinations(set(A)-{a},2))
   tests+=1
print(tests,'midpoint swaps checked on maximum-sum optimizers')
