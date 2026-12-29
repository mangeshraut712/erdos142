
from spectrum import *
from itertools import combinations
import math,hashlib
def intervals(n,k):
    return [sum(1<<(i+j*a) for j in range(k)) for i in range(n) for a in range(1,(n-1-i)//(k-1)+1)]
def gen(k,N=None):
    q=Q(k,k-1)**k
    for n,L in data(k).items():
        if n<k or N and n>N:continue
        frames=intervals(n,k)
        H=hull(L)
        for m,l,u in H[1:-1]:
            e,B=L[m]
            G=[g for g in frames if g&B==g]
            assert len(G)==e
            deg=[sum(g>>i&1 for g in G) for i in range(n)]
            for v in sorted({l,(l+u)/2,u}):
                b=max(v*i-q*f for i,(f,_) in enumerate(L))
                val=m*v-e-b
                uniform=e*min(q-1,v/max(deg))
                assert val<=(q-1)*e and max(deg)<=v
                yield n,m,B,G,v,q,val,uniform

def scan(k,N=None):
    larger=Counter()
    top=None;sample=None
    for n,m,B,G,v,q,val,uniform in gen(k,N):
        e=len(G)
        larger['tests']+=1
        larger['ratio exceeds one']+=int(val>e)
        if val>uniform:
            larger['non-uniform']+=1
            if not sample:sample=(n,m,B,v,val,uniform)
        r=(val/e,n,m,B,v,e,uniform)
        if top==None or r>top:top=r
    print('k, tests, strongest local drop, uniform fails',k,dict(larger),top,sample,flush=True)
if __name__=='__main__':
    for k in range(3,8):scan(k)

