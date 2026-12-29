from itertools import combinations
def maxima(n):
 best=0
 rows=[]
 def visit(A,V):
  nonlocal best,rows
  if len(A)>best:best=len(A);rows=[]
  if len(A)==best:rows.append(A)
  while V and len(A)+V.bit_count()>=best:
   bit=V&-V
   V-=bit
   x=bit.bit_length()-1
   W=V
   for y in A:W&=~(1<<(2*x-y))
   visit(A+(x,),W)
 visit((),(1<<n)-1)
 return rows

def test(A,q):
 global active
 E=[{frozenset((x,y,z)) for x,z in combinations(A,2) for y in A if abs(x+z-2*y)==h} for h in (q,3*q)]
 if not all(E):return
 active+=1
 P=set.intersection(*[{tuple(sorted(p)) for e in F for p in combinations(e,2)} for F in E])
 def cost(F,s):
  if not F or not s:return 0
  return 1+min(cost({e for e in F if x not in e},s-1) for x in next(iter(F)))
 def bill(S,s):
  return len(S)+sum(cost({e for e in F if not any(set(p)<=e for p in S)},s) for F in E)
 for s in range(2,min(map(len,E))+1):
  if bill([],s)<2*s:break
  if any(bill([p],s)<2*s for p in P):continue
  for l in range(2,min(len(P)+1,2*s)):
   for S in combinations(sorted(P),l):
    if bill(S,s)<2*s:return q,E,s,S,bill(S,s)
cases=active=0
for n in range(9,36):
 rows=maxima(n)
 print(n,len(rows),len(rows[0]),flush=True)
 for A in rows:
  for q in (5,7,11,13,17,19,23):
   if 3*q>=2*n or len(set(x%q for x in A))<len(A):continue
   cases+=1
   out=test(A,q)
   if out:print(A,out);quit()
print(cases,'separated cases,',active,'with both heights active')
