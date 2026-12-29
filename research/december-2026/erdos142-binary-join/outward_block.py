from itertools import combinations
cases=holes=0
for n in range(3,17):
 for size in range(n,0,-1):
  rows=[A for A in combinations(range(n),size) if all(x+z!=2*y for x,y,z in combinations(A,3))]
  if rows:break
 for A in rows:
  if sum(A)!=max(map(sum,rows)):continue
  for z in set(range(n))-set(A):
   E=[(a,b) for a,b in combinations(A,2) if a+b==2*z or 2*a-b==z or 2*b-a==z]
   def color(x):
    d=abs(x-z)
    return ((d&-d).bit_length()+int(x<z))%2
   assert all(color(x)!=color(y) for x,y in E)
   if any(2*y-x==z for x,y in E):
    assert any(set(e).isdisjoint(f) for e,f in combinations(E,2))
    holes+=1
   cases+=1
print(cases,'missing sites,',holes,'outward completions')
