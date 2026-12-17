from itertools import product,combinations
from collections import defaultdict
def good(A,B,C):
 W=defaultdict(list)
 for a,b,c in product(A,B,C): W[a+c-2*b].append((a,b,c))
 for t in range(-16,17):
  L=W[t]
  if len(L)<2:return False
  if not (len({a for a,b,c in L})<len(L) or len({c for a,b,c in L})<len(L) or any(sum(y==b for x,y,z in L)>2 for a,b,c in L)):return False
 return True
def induced(A):
 E=[t for t in combinations(A,3) if t[0]+t[2]==2*t[1]]
 return len(set().union(*E))==3*len(E)
if __name__=='__main__':
 for s in range(5,7):
  for m in range(10,25):
   found=[A for V in combinations(range(1,m),s-2) if induced(A:=(0,)+V+(m,)) and good(A,A,A)]
   if found:print(found[:4]);break
