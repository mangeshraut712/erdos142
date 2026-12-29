from itertools import product
from shifts import families
from catalog import bits
from collections import Counter
from linear import aps

def test(n,B,p,full=False):
    A=set(bits(B)); E=aps(A,3)
    if all(d%p==0 for _,d in E):return
    ranges=[]
    for i in range(p):
        R=[x for x in A if x%p==i]
        ranges.append(range(-(min(R)//p),(n-1-max(R))//p+1) if R else [0])
    static=sum(d%p==0 for x,d in E)
    out=Counter(); mins={};alltrials=[]
    for u in product(*ranges):
        M={x+p*u[x%p]:x for x in A}
        T=aps(M,3)
        g=len(T)
        assert g>=len(E)
        H=Counter()
        t=[2*u[i]-u[i-1]-u[(i+1)%p] for i in range(p)]
        assert sum(t)==0 and sum(j*x for j,x in enumerate(t))%p==0
        for x,d in T:
            if d%p==0:continue
            i=(x+d)%p;h=min(d%p,(-d)%p)
            z=2*u[i]-u[i-h]-u[(i+h)%p]
            assert M[x]+M[x+2*d]-2*M[x+d]==p*z
            assert z==sum((h-abs(j))*t[(i+j)%p] for j in range(1-h,h))
            H[i,h]+=1
        assert sum(H.values())==g-static
        for i in range(p):
            for h in range(1,(p+1)//2):
                a=(i,h)
                if a not in mins or H[a]<mins[a][0]:mins[a]=H[a],u
        if full:alltrials.append((u,t,[H[i,1] for i in range(p)]))
        out[g-static]+=1
    return len(E)-static,out,sum(x for x,_ in mins.values()),mins,alltrials

if __name__=='__main__':
    for p in [3,5,7]:
        counts=Counter();small=both=None
        for n,B,v,e in families():
            data=test(n,B,p)
            if not data:continue
            needed,c,free,where,_=data
            counts['tests']+=1;counts['trials']+=sum(c.values())
            if free<needed:
                counts['strict']+=1
            if free==0:
                counts['vanish']+=1
                if not small:small=(n,B,str(v),e,needed,c,where)
                if needed>=2 and not both:both=(n,B,str(v),e,needed,c,where)
        print(p,counts,'first',small,'two',both,flush=True)
