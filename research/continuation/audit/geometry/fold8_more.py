"""Exact maximum on 8 by 8 point grid for no wrap after doubling."""
from itertools import product
from functools import cache
import json
D=range(4)
@cache
def sumset(a,b):
    return sum(1<<e for e in D if any((a>>i)&(b>>(i^e))&1 for i in D))
@cache
def local(mask):
    C=[i for i in D if mask>>i&1]
    options=[]
    for c in C:
        options.append([m for m in range(1,16) if not any(mask>>(c^j)&sumset(m,m)>>j&1 for j in range(1,4))])
    out=[]
    for opt in product(*options):
        w=[0]*16
        for i,m in zip(C,opt):w[i]=m
        h=sum(m.bit_count() for m in opt)
        if h<=len(C):continue
        banned=0
        for i in C:
            for j in C:
                if j>=i:continue
                for k in range(1,4):
                    if sumset(w[i],w[j])>>k&1:
                        banned|=1<<(4*(i^j)+((i&j)^k))
        out.append((h,banned,w[:4]))
    return sorted(out,reverse=True)

def test():
    # Orthogonal parity classes p mod 2. c indexes major digit of projection.
    # For p+2i and p+2j the parity is p xor i xor j and major digit i&j
    # xor p&(i xor j) xor k for lift difference k.
    best=0; ex=None; counts={}; hist={}; signatures=[]; maxima=[]
    for E in range(1<<16):
        s=0; w=[]
        for p in D:
            b=(E>>(4*p))&15
            k=b.bit_count()
            opt=[int(b>>j&1) for j in D]
            for h,ban,u in local(b):
                if h<=k:break
                ok=True
                while ban:
                    t=(ban&-ban).bit_length()-1
                    par,c=divmod(t,4)
                    if E>>(4*(p^par)+(c^(p&par)))&1:
                        ok=False;break
                    ban=ban&(ban-1)
                if ok:k=h;opt=u;break
            s+=k;w.append(opt)
        maxima.append(s)
        counts[s]=counts.get(s,0)+1
        if s>best:best=s;ex=w
        if s>16:
            z=tuple(sorted((E>>(4*p)&15).bit_count() for p in D))
            t=tuple(sorted(sum(x.bit_count() for x in row) for row in w))
            hist[(s,z,t)]=hist.get((s,z,t),0)+1
            signatures.append((E,s,w))
    json.dump(maxima,open("replay/fold8_max.json","w")); json.dump(signatures,open("replay/fold8_signatures.json","w"))
if __name__=='__main__':test()
