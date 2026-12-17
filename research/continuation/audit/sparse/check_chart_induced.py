"""Exact checks on folded modular charts and the nested integer encoding."""
from collections import Counter, defaultdict
from itertools import product
from math import comb,prod
from random import Random
import json

def delta(v,r):
    for _ in range(r):
        v=[b-a for a,b in zip(v,v[1:])]
    return v

def crt(y,qq):
    P=prod(qq)
    return sum(t*(P//q)*pow(P//q,-1,q) for t,q in zip(y,qq))%P

def modular(out):
    for p,k,Q,m in [(1,5,17,2),(2,5,17,3),(2,6,19,5),(4,9,37,7)]:
        C=[x for x in range(Q) if 2**p*(m*x%Q)<Q]
        tests=[]
        for u in product(C,repeat=p+1):
            w=list(u)
            while len(w)<k:
                w.append(-sum((-1)**(p+1-j)*comb(p+1,j)*a for j,a in enumerate(w[-p-1:]))%Q)
                if w[-1] not in C:
                    break
            if len(w)<k or w[-1] not in C:
                continue
            z=[m*x%Q for x in w]
            assert not any(delta(z,p+1))
            tests.append((w,z))
            out['modular_polynomial_words']+=1
        for w,z in tests:
            for h in range(Q):
                v=[(x+h)%Q for x in w]
                if any(x not in C for x in v):
                    continue
                r=[m*x%Q for x in v]
                assert len(set(a-b for a,b in zip(z,r)))==1
                out['constant_lifted_shifts']+=1

def bins(out):
    rng=Random(142)
    for k in [5,6,8,9,11,17]:
        p=2**((k-1).bit_length()-2)
        l=k-1
        L=1+l*2**p
        q=1000000007
        m=7
        inv=pow(m,-1,q)
        for _ in range(80):
            r=rng.randint(1,min(2,p))
            c=[m*rng.randint(1,5) for j in range(r+1)]
            c[0]+=rng.randrange(m)
            t=[sum(a*j**i for i,a in enumerate(c)) for j in range(k)]
            u=[a+rng.randrange(10) for a in t[:1]]
            shift=u[0]-t[0]
            z=[a+shift for a in t]
            x=[a*inv%q for a in t]
            y=[a*inv%q for a in z]
            assert len({a*L//q for a in x})==1 and len({a*L//q for a in y})==1
            assert max(t+z)*2**p<q and len(set(x))>1
            for i in list(range(k))+[None]:
                Y=[(l-(j if i is None else i))*a+(j if i is None else i)*b for j,(a,b) in enumerate(zip(x,y))]
                assert not any(delta(Y,r+1))
                out['degree_preserving_bin_tests']+=1
        # A general inverse multiplier can change the ordinary representative degree.
        w=[(m-1)*j*inv%q for j in range(k)]
        assert any(delta(w,2)) and len({a*L//q for a in w})>1
        out['bin_omission_witnesses']+=1

def full(k,stages,out):
    l=k-1
    assert len(stages)==l.bit_length()-1
    L=1+l*2**(2**(len(stages)-1))
    data=[]
    for j,(qq,m) in enumerate(stages):
        p=2**j
        z=product(*[range(min(4,(q+2**p-1)//2**p)) for q in qq])
        v={crt([pow(m,-1,q)*a%q for a,q in zip(t,qq)],qq):sum(a*a for a in t) for t in z}
        data.append((prod(qq),v))
    X=list(product(*(list(g) for M,g in data)))
    tags={}
    tag={}
    high={}
    for x in X:
        u=tuple(a*L//M for a,(M,g) in zip(x,data))
        tag[x]=tags.setdefault(u,1<<len(tags))
        v=0
        for a,(M,g) in reversed(list(zip(x,data))):
            v=a+M*(g[a]+v)
        high[x]=v
    B=2*l*max(tags.values())+2
    f={x:tag[x]+B*high[x] for x in X}
    assert len(set(f.values()))==len(X)
    groups=defaultdict(list)
    known=set()
    for x,y in product(X,repeat=2):
        h=tuple((b-a)%M for a,b,(M,g) in zip(x,y,data))
        c=(tag[x],tag[y],tuple((g[b]-g[a])//l for a,b,(M,g) in zip(x,y,data))) if any(h) else ()
        groups[h,c].append((x,y))
        for i in range(k):
            d=(l-i)*f[x]+i*f[y]
            assert (h,i,d) not in known
            known.add((h,i,d))
            d//=B
            for a,b,t,(M,g) in zip(x,y,h,data):
                aa=(d-i*t)*pow(l,-1,M)%M
                bb=(aa+t)%M
                assert aa==a and bb==b
                d=(d-(l-i)*a-i*b)//M-(l-i)*g[a]-i*g[b]
                out['nested_decodings']+=1
            assert d==0
    for g in groups.values():
        U=[{(l-i)*f[x]+i*f[y]:x for x,y in g} for i in range(k)]
        for sites in [U]+[[d]*k for d in U]:
            for a,b in product(sites[0],sites[1]):
                z=[a+i*(b-a) for i in range(k)]
                if all(v in S for v,S in zip(z,sites)):
                    assert len({S[v] for v,S in zip(z,sites)})==1
                    out['constant_source_lines']+=1
                out['initial_pairs']+=1
    out['products']+=1

if __name__=='__main__':
    out=Counter()
    modular(out);bins(out)
    for k in [5,6,8]:
        full(k,[((11,13),7),((17,),3)],out)
    for k in [9,10]:
        full(k,[((11,),7),((17,),3),((37,),5)],out)
    print(json.dumps(dict(out),sort_keys=True,indent=2))
