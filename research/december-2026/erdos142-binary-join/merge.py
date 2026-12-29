from itertools import combinations
def free(a,k):
    return all(any(x+i*(y-x) not in a for i in range(2,k))
               for x,y in combinations(sorted(a),2))
checks=0
for k in range(3,7):
 for q in range(2,7):
  for shift in range(q):
   for mask in range(1<<10):
    a={i+shift for i in range(10) if mask>>i&1}
    if not free(a,k): continue
    if any(abs(x+z-2*y)==1 for x in a for z in a for y in a): continue
    c={x-x//q for x in a}
    inside={y for y in c if y%(q-1)==0}
    assert len(c)==len(a) and free(c,k)==free(inside,k)
    checks+=1
print(checks)
