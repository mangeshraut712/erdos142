"""Test the arbitrary-height identity with the unit condition."""
from math import gcd
from itertools import combinations,product
from random import Random
from linear import aps
from catalog import bits
from shifts import families
from functools import lru_cache

@lru_cache(None)
def table(t):
    units=[u for u in range(t) if gcd(u,t)==1]
    weights=[]
    for h in range(t):
        w=sum(min((u*h-h)%t,(h-u*h)%t) for u in units)
        g=gcd(t,h);b=t//g
        mb=sum(min((v-h//g)%b,(h//g-v)%b) for v in range(b) if gcd(v,b)==1)
        phi=sum(gcd(v,b)==1 for v in range(b))
        assert w*phi==mb*g*len(units)
        weights.append(w)
    return units,weights

def trial(n,U,t,score=None):
    units,w=table(t);runs=t*len(units)
    triples=aps(U,3)
    terms=penalty=0
    for x,z in combinations(sorted(U),2):
        for y in U-{x,z}:
            d=x+z-2*y
            if d==0:penalty+=2*w[(y-x)%t]
            if abs(d)==t:terms+=w[(y-x)%t]
    actual=clipped=0
    for u,c in product(units,range(t)):
        img={x+((u-1)*x+c)%t for x in U}
        assert len(img)==len(U)
        actual+=len(aps(img,3))
        clipped+=len(aps({x for x in img if x<n},3))
    assert actual+penalty==runs*len(triples)+terms
    if score:
        v,e,m=score
        b=sum(x>=n-t+1 for x in U)
        assert clipped>=runs*(e-v*(m-len(U)+b))
    return runs

def exact():
    runs=tests=0
    for mask in range(256):
        A=set(bits(mask))
        for t in range(1,11):
            runs+=trial(8,A,t);tests+=1
    print('all subsets',tests,runs)
    rng=Random(106);tests=runs=0
    for n,B,v,e in families():
        A=set(bits(B))
        for U in (A,A-{rng.choice(sorted(A))}):
            t=rng.randrange(1,min(n,14))
            runs+=trial(n,U,t,(v,e,len(A)));tests+=1
    print('optimizer trials',tests,runs)
    img=[x+(x+4)%6 for x in (0,1,2)]
    assert img==[4,6,2] and img[1]+img[2]==2*img[0]
    assert 1+2-2*0==3
    print('nonunit counterexample',img)
if __name__=='__main__':exact()
