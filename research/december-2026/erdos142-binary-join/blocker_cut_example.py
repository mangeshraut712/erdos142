from itertools import combinations,product
rows=[(0,1,3),(1,2,4),(0,2,5)]
def free(A):
 return all(a+c!=2*b for a,b,c in combinations(sorted(A),3))
for n in range(8,21):
 for g in range(n,0,-1):
  choices=[A for A in combinations(range(n),g) if free(A)]
  if choices:break
 for A in choices:
  for v in combinations(A,6):
   Z=[2*v[j]-v[i] for row in rows for i,j in combinations(row,2)]
   if max(Z)>=n or len(set(Z))<9:continue
   for h in product((0,1),repeat=9):
    if any(sum(h[i:i+3])%2 for i in (0,3,6)) or (h[0]+h[3]+h[6])%2==0:continue
    S=[z for z,y in zip(Z,h) if y]
    if free(S): print(n,A,v,Z,S);quit()
