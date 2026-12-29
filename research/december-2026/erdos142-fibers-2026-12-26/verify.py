from math import gcd
from itertools import combinations
from collections import Counter
C=Counter()
for t in range(1,25):
 for q in range(1,t+1):
  if t%q: continue
  a=t//q
  for i in range(q):
   U=list(range(i,5*t+1,q))
   base={}; extra={}
   for x in U:
    r=((x-i)//q-x)%a
    L=[x+r+a*j for j in range(q)]
    assert L==[y for y in range(x,x+t) if (q*y+i-x)%t==0]
    E=[y+t for y in L if 2*(y-x)<t]
    assert 3*len(E)>=q or q==1
    if q==1: assert len(E)==1
    for y in L:
     assert y not in base
     base[y]=x
    for y in E:
     assert y not in extra
     extra[y]=x
    C['fibers']+=1
    if gcd(q,a)>1: C['nonunitary']+=1
   for y,x in extra.items():
    assert (y in base)==(x+t in U)
    if y in base: assert base[y]==x+t
   for k in range(3,8):
    for y in base:
     for h in range(1,(max(base)-y)//(k-1)+1):
      Y=[y+j*h for j in range(k)]
      if not all(z in base for z in Y): continue
      X=[base[z] for z in Y]
      g=h-((1-q)*h)%t
      assert all(x==X[0]+j*g+t*((y-X[0]+j*(((1-q)*h)%t))//t) for j,x in enumerate(X))
      C['base progressions']+=1
   # Keep both sheets wherever possible, including overlaps via two source choices.
   from itertools import product
   pool={y:[d[y] for d in (base,extra) if y in d] for y in base.keys()|extra.keys()}
   for x,y in combinations(sorted(pool),2):
    z=2*y-x
    if z not in pool: continue
    for X,Y,Z in product(pool[x],pool[y],pool[z]):
     s=X+Z-2*Y
     assert s in (-2*t,-t,0,t,2*t)
     if s==-2*t: assert max(x-X,z-Z)>=t and y-Y<t
     if s==2*t: assert y-Y>=t and max(x-X,z-Z)<t
     C['extremes' if abs(s)==2*t else 'other triples']+=1
print(C)
