"""Check all positions and repeats on copies of one CRT row.
Also reconstruct the singleton repair, full words and screened words."""
from math import gcd
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from recount import recalc,weights
from cases import data,power
def lift():
    C=Counter()
    for q in range(2,15):
        for a in range(1,14):
            if gcd(q,a)>1:continue
            t=q*a
            # Translation by a common constant handles every initial residue.
            V=[q*j for j in range(10)]
            Y={x+a*i:x for x in V for i in range(q)}
            assert len(Y)==q*len(V)
            C['maps']+=1
            for k in range(3,8):
                mult=Counter()
                for y,x in Y.items():
                    for d in range(1,(max(Y)-y)//(k-1)+1):
                        X=tuple(Y.get(y+i*d) for i in range(k))
                        if None in X:continue
                        kind='repeat'
                        if len(set(X))==k:
                            g=min(v-u for u,v in zip(X,X[1:]))
                            S=tuple((x-X[0]-j*g)//t for j,x in enumerate(X))
                            assert all(X[i]==X[0]+i*g+t*S[i] for i in range(k))
                            if S[-1]:
                                assert S in weights(k)
                                kind='signed'
                            else:kind='old'
                        mult[X]+=1
                        C[kind]+=1
                assert max(mult.values(),default=0)<=q*q
    print('lifts',C)
    assert 2*0+2*1==2*1+2*0
    print('collision',2,2,[(0,1),(2,0)])
def labels():
    counts=Counter()
    for P,a in [(257,10),(343,21)]:
        w0=7 if P==343 else 4
        R=[(0,h) for h in range(w0)]+[(a,h) for h in range(w0)]+[(5*a,0)]
        for (i,u),(j,v),(l,w) in product(R,repeat=3):
            h=(i+u+l+w-2*(j+v))%P
            if h==0:assert i==j==l and u+w==2*v
            if h in (3*a,P-3*a):assert h==3*a and j==a and {i,l}=={0,5*a} and u+w==2*v
            counts[P,h in (0,3*a,P-3*a)]+=1
    print('labels',counts)
def finite():
    B=(1<<49)-1-sum(1<<x for x in range(8,49,7))
    assert B==554084599824127
    v=Q(89,10);e=13
    L=data(7)[49]
    assert power(L,43,3,v)
    for t in range(7,49,7):
        E,G=recalc(7,B,t,True)
        E1,H=recalc(7,B,t)
        assert E1==E and len(E)==13 and sum(bool(x&2) for x in E)==7
        old=sum(G.values());rem=sum(w for x,w in G.items() if not x&2)
        assert old>=Q(249,10) and rem<=Q(3,2)
        assert sum(H.values())<=Q(13,20)
        print(t,old,rem,v-7+rem,sum(H.values()),len(G))
if __name__=='__main__':lift();labels();finite()
