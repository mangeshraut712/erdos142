from itertools import combinations
count=0
for M in range(1,8):
 for mask in range(1<<M):
  T={i for i in range(M) if mask>>i&1}
  if any(x+z==2*y for x,y,z in combinations(sorted(T),3)):continue
  n=130*M+1
  X={t:80*M+1+t for t in T}
  Z={t:30*M+1+2*t for t in T}
  Y={0}|set(X.values())|set(Z.values())
  for H in range(n-2*M,n+2*M+1):
   A=Y|{v+H for v in Y}
   triples={(x,y,2*y-x) for x in A for y in A if x<y and 2*y-x in A}
   pairs=[(t,u) for t in T for u in T if H==n+2*(t-u)]
   expected={(0,X[t],H+Z[u]) for t,u in pairs}|{(Z[u],X[t],H) for t,u in pairs}
   assert triples==expected
   cost=next(i for i in range(3) if any(all(set(c).intersection(e) for e in triples) for c in combinations(A,i)))
   assert cost==min(2,len(pairs))
   count+=1
print(count,'set and height cases verified')
