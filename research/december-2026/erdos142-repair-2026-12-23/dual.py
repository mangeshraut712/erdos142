"""Independent dual certificates for the D=3 obstruction. Recompute
the words directly from endpoint gaps with rational polygon areas."""
from recount import recalc,points
from collections import Counter
from fractions import Fraction as Q
from cases import data
from random import Random
from math import lcm
from pathlib import Path
def wins(v,e,k):
    return v<2*e and (k-1)*(2*e-v)**2>4*e**2
def main():
    C=Counter();non=[]
    output=[]
    rng=Random(318)
    for line in open('ties.cost'):
        k,n,t,B,e,f,s,w,m,z,c=map(int,line.split())
        if wins(Q(w,s),e,k):continue
        L=data(k)[n]
        r=max(i for i,(g,x) in enumerate(L) if not g)
        v=Q(3*e,B.bit_count()-r)
        assert v==Q(f,s)
        E,G=recalc(k,B,t)
        assert e==len(E) and sum(G.values())==Q(w,s)
        assert not wins(Q(m,s),e,k)
        roots=list(E.items())+list(G.items())
        D=lcm(v.denominator,*(a.denominator for x,a in roots))
        words=[(x,int(u*D),points(x)) for x,u in roots]
        fee=int(v*D)
        best=0
        for trial in range(30):
            if trial:rng.shuffle(words)
            left=[fee]*n;total=0;assign=[]
            for x,u,S in words:
                a=min(u,*(left[i] for i in S))
                if a:
                    assign.append((x,a))
                    total+=a
                    for i in S:left[i]-=a
            best=max(best,total)
            if not wins(Q(total,D)-e,e,k):
                C[k,'dual']+=1
                output.append((k,n,t,B,e,D,fee,assign))
                break
        else:
            C[k,'unsolved']+=1
            non.append((k,n,t,B,e,Q(best,D)-e,Q(m,s)))
    print('certificates',C)
    for x in non[:5]:print(x)
    with open('dual.cost','w') as f:
        for k,n,t,B,e,D,fee,assign in output:
            print(k,n,t,B,e,D,fee,*(j for p in assign for j in p),file=f)
if __name__=='__main__':main()
