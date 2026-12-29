from itertools import combinations
from certify import search
def tryset(A,h):
 E=[frozenset(e) for e in combinations(A,3) if any(abs(sum(e)-3*x)==h for x in e)]
 while E:
  f=E.pop()
  try:search([f],[e for e in E if e&f])
  except AssertionError as err:
   if h not in found:print(h,A,err,flush=True);found.add(h)
def scan(A,n,hs):
 if len(A)>=6:
  for h in hs:
   if all(x+h not in A for x in A):tryset(A,h)
 if len(A)==7:return
 for x in range(A[-1]+1,n):
  if all(2*y-x not in A for y in A):scan(A+[x],n,hs)
found=set()
scan([0],23,range(1,23,2))
