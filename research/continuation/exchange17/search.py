from itertools import combinations,product
def triples(U):
 return [(x,y,2*y-x) for x,y in combinations(sorted(U),2) if 2*y-x in U]
def edges(U):
 return [(x,y) for x,y in combinations(sorted(U),2) if x+y==0 or y==2*x or x==2*y]
def solve(L,E):
 return next((D for D in product(*L) if all(a in D or b in D for a,b in E)),None)
if __name__=='__main__':
 for j in (2,3):
  best=10
  for n in range(5,32):
   for L in combinations(triples(set(range(-n,n+1))-{0}),j):
    U=set().union(*L)
    if len(U)!=3*j or max(map(abs,U))!=n:continue
    E=edges(U)
    if len(E)>=best or len(E)<3 or len(triples(U))!=j:continue
    if solve(L,E) is None:
     best=len(E);print(n,L,E,flush=True)
     if best==3:break
   if best==3 or n>12:break
