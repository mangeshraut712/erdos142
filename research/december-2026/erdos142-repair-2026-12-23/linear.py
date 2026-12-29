"""Test (100) without computing target counts from source gaps."""
from itertools import product,combinations
from collections import Counter
from random import Random
from shifts import families
from catalog import bits
from fractions import Fraction
def aps(A,k):
    return [(x,y-x) for x,y in combinations(sorted(A),2) if all(x+j*(y-x) in A for j in range(2,k))]
def loss(Y,n):
    return len(Y)-max((sum(x<=y<x+n for y in Y) for x in Y),default=0)
def test(B,k,p,a,n=None,v=None):
    P=a*p*p
    runs=p*(p-1)
    probs=Counter()
    for s,r in product(range(p),range(1,p)):
        word=tuple(int((s+j*r)%p+r>=p) for j in range(k-1))
        if len(set(word))==2:probs[word]+=1
    alpha=sum(probs.values())
    assert alpha*2>=runs
    E=aps(B,k)
    g=len(E);inner=sum(d%p==0 for x,d in E)
    theory=0
    for word,mult in probs.items():
        pref=[P*sum(word[:i]) for i in range(k)]
        for x in B:
            for y in B:
                h=y-x-pref[1]
                if h%p==0:continue
                sites={x+i*h+pref[i] for i in range(k)}
                if len(sites)==k and sites<=B:theory+=mult
    actual=clipped=0
    for l,c in product(range(1,p),range(p)):
        Y={x+a*p*((l*x+c)%p) for x in B}
        assert len(B)==len(Y)
        actual+=len(aps(Y,k))
        if n:clipped+=loss(Y,n)
    assert 2*actual==2*runs*g-2*alpha*(g-inner)+theory
    if k==3:
        direct=sum(1 for x,y in product(B,repeat=2) for P in (a*p*p,-a*p*p) if (x-y)%p and (2*y+P-x) in B and len({x,y,2*y+P-x})==3)
        assert direct*alpha==2*theory,(B,p,a,direct,alpha,theory)
    if n:
        assert 2*alpha*(g-inner)<=2*v*clipped+theory
        return (g,inner,clipped,theory//alpha)
if __name__=='__main__':
    cnt=0
    for mask,k,p in product(range(1<<9),range(3,7),(2,3,5)):
        test(set(bits(mask)),k,p,1);cnt+=1
    rand=Random(142)
    for j in range(1200):
        n=rand.randrange(8,75)
        B={x for x in range(-n//2,n) if rand.randrange(3)==0}
        test(B,rand.randrange(3,9),rand.choice([2,3,5,7]),rand.randrange(1,4));cnt+=1
    print('Full images',cnt,flush=True)
    stats=Counter();eg={}
    for n,mask,v,e in families():
        B=set(bits(mask))
        for p in [2,3,5]:
            g,inner,b,t=test(B,3,p,1,n,v)
            assert g==e
            stats['trials']+=1
            if inner==g:continue
            f=(n,mask,str(v),g,p,inner,b,t)
            for name,flag in [('breaksUnclipped',t<2*(g-inner)),('noLoss',b==0),('sharp',b==0 and t==2*(g-inner)),('small',b==0 and t<3*(g-inner)),('zero',t==0)]:
                if flag:
                    stats[name]+=1;eg.setdefault(name,f)
    print(stats,eg)
