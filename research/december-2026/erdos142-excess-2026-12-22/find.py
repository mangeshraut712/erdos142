from itertools import combinations,product
from math import gcd,factorial
from collections import Counter
def edges(n,k):
 return [tuple(x+j*d for j in range(k)) for d in range(1,n) for x in range(n-(k-1)*d)]
def mask(row): return sum(1<<i for i in set(row))
def totals(n,E):
 count=[0]*(1<<n)
 for v in E: count[mask(v)]+=1
 for i in range(n):
    b=1<<i
    for j in range(1<<n):
        if j&b: count[j]+=count[j^b]
 return count
def bits(x):return tuple(i for i in range(x.bit_length()) if x>>i&1)
def forms(n,k,B,periods,r,allmaps=False):
    E=edges(n,k)
    old=[v for v in E if set(v)<=set(B)]
    out={tuple(range(len(old))):(len(B)-r,n,1,0,B)}; nb=0
    for p in periods:
        groups={z:[x for x in B if x%p==z] for z in sorted(set(x%p for x in B))}
        for reps in product(*groups.values()):
          for a in (range(1,p) if allmaps else (1,)):
              if gcd(a,p)>1: continue
              for c in range(p):
                  source={(a*x+c)%p:x for x in reps}
                  pre={x:source[x%p] for x in range(n) if x%p in source}
                  target=[]
                  for v in E:
                      if set(v)<=pre.keys():
                          y=tuple(pre[x] for x in v)
                          lab=min(y,y[::-1])
                          target.append((mask(v),old.index(lab) if lab in old else -1))
                  for size in range(len(pre),r,-1):
                      for S in combinations(pre,size):
                          cover=mask(S)
                          load=tuple(sorted(i for v,i in target if v&cover==v))
                          if -1 in load: continue
                          nb+=1
                          assert len(load)>=size-r
                          if load not in out or out[load][0]<size-r:
                              out[load]=(size-r,p,a,c,S)
    return old,out,nb
def hit(F,load):return sum(i in F for i in load)
