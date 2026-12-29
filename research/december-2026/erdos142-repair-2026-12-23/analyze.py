from collections import Counter,defaultdict
from math import log
from fractions import Fraction as F
from decimal import Decimal as D,getcontext
from itertools import groupby
import sys
getcontext().prec=48
def val(x):return D(x.numerator)/D(x.denominator)
def load(path):
    with open(path) as f:
        while l:=f.readline():
            group=[l]+[next(f) for _ in range(3)]
            res=[]
            for line in group:
                k,n,t,B,e,fee,s,raw,y,Z,nodes=map(int,line.split())
                if res:assert head==(k,n,t,B,e) and F(raw,s)==r
                else:head=(k,n,t,B,e);r=F(raw,s)
                res.append((F(fee,s),F(y,s),Z))
            yield head,r,res
def report(path):
    tables=defaultdict(Counter)
    ex=defaultdict(list)
    best=defaultdict(list)
    for (k,n,t,B,e),r,R in load(path):
        c=tables[k]
        H=D(k-1).ln()*e
        h=F(k-2,k-1)*e
        assert val(r)!=H
        def sig(r):
            return (val(r)<H,r<h,r<=h)
        assert sig(R[0][1])==sig(R[1][1]) and sig(R[2][1])==sig(R[3][1])
        assert R[0][1]<=R[1][1]<=R[2][1]<=R[3][1]
        assert abs(val(R[0][1])-H)>D('1e-30')
        c['total']+=1
        c['rawAbove']+=val(r)>H
        c['improved']+=R[1][1]<r
        c['possible']+=val(R[1][1])<H
        c['always']+=val(R[2][1])<H
        c['flipLo']+=val(R[1][1])<H<val(r)
        c['flipHi']+=val(R[2][1])<H<val(r)
        c['finiteFlipLo']+=R[1][1]<h<=r
        c['finiteFlipHi']+=R[2][1]<h<=r
        if val(R[1][1])<H<val(r):
            l,y,Z=R[1]
            ex[k].append((n,t,B,e,r,l,y,Z))
            best[k].append((y/e,-r/e,n,t,B,e,r,l,y,Z))
    for k,T in tables.items():
        print(k,T)
        for x in sorted(best[k])[:4]: print('   ',*(str(j) for j in x))
        if ex[k]:print(' max sites',max(x[-1].bit_count() for x in ex[k]))
if __name__=='__main__':report(sys.argv[1])
