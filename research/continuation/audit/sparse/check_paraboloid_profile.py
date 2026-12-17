"""Integer finite checks for the hidden-height entropy construction."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def entropy(n):
    T=sum(n)
    return F(T**T,prod(z**z for z in n))


def digit_transport(a,b,sites,out):
    # Exact optimal table via dual potentials log(a), log(b).
    c={};ab={}
    for i,j in product(range(len(a)),repeat=2):
        t=sites[i]+sites[j]
        if a[i]*b[j]>c.get(t,0):c[t]=a[i]*b[j];ab[t]=(i,j)
    A=sum(x*x for x in a);B=sum(y*y for y in b)
    assert 4*A*B<=(sum(c.values())+max(a)*max(b))**2
    out["discrete_pl"]+=1
    # Construct monotone transportation weights from masses a_i²/A, b_j²/B.
    aa=sorted((x for x in a if x),reverse=True)
    bb=sorted((x for x in b if x),reverse=True)
    m=[];i=j=0;ra=aa[0]**2*B;rb=bb[0]**2*A
    while i<len(aa) and j<len(bb):
        z=min(ra,rb)
        m.append((aa[i]*bb[j],F(z,aa[i]**2*B)+F(z,bb[j]**2*A)))
        ra-=z;rb-=z
        if not ra:
            i+=1
            if i<len(aa):ra=aa[i]**2*B
        if not rb:
            j+=1
            if j<len(bb):rb=bb[j]**2*A
    assert i==len(aa) and j==len(bb)
    for p,_ in m:
        assert sum(w for z,w in m if z>=p)<=1+sum(v>=p for v in c.values())
        out["quantile_thresholds"]+=1
    L=sum(p*w for p,w in m)
    assert L*L>=4*A*B and L<=sum(c.values())+max(c.values())
    pa=[0]*len(a);pb=[0]*len(b)
    for s,u in c.items():
        i,j=ab[s]
        pa[i]+=u;pb[j]+=u
    N=sum(pa)
    assert max(c.values())<=min(max(pa),max(pb))
    assert entropy(c.values())**2>=entropy(pa)*entropy(pb)*F(2*N,N+min(max(pa),max(pb)))**(2*N)
    out["coupling_entropy"]+=1
    if N>12 or sites!=tuple(range(len(a))):return
    # Redraw with probability 1/3. Compare exact KL after clearing N²·3.
    q=len(a);s=2*q-1
    alt=Counter()
    for i,j in product(range(q),repeat=2):alt[i+j]+=pa[i]*pb[j]
    mixed=[2*N*c.get(k,0)+alt[k] for k in range(s)]
    assert sum(mixed)==3*N*N
    delta=F(q**(2*N),entropy(pa)*entropy(pb))
    change=entropy(c.values())**(3*N)/entropy(mixed)
    norm=sum(abs(F(u,3*N*N)-F(1,s)) for u in mixed)
    assert change<=delta**N*((1+2*norm)*F(3,2))**(N*N)
    out["redraw_mixture"]+=1


def quantile(a,h):
    N=sum(a)
    bins=[]
    for j in range(h):
        cuts=[h*sum(a[:i]) for i in range(len(a)+1)]
        bins.append([max(0,min(cuts[i+1],(j+1)*N)-max(cuts[i],j*N)) for i in range(len(a))])
    assert all(sum(x)==N for x in bins)
    return bins


def bins(a,b,h,out):
    A=sum(a);B=sum(b);q=len(a)
    aa=quantile(a,h);bb=quantile(b,h)
    tab=Counter();xy=Counter();su=Counter();bs=Counter()
    x=Counter();y=Counter();bx=Counter();by=Counter()
    def tv(z):
        return sum(abs(F(v,sum(z))-F(1,q)) for v in z)/2
    dev=tv(a)+tv(b)+F(2,q)+F(1,h)
    for k in range(h):
        for i,j in product(range(q),repeat=2):
            w=aa[k][i]*bb[k][j]
            if not w:continue
            tab[k,i,j]+=w;xy[i,j]+=w;su[i+j]+=w;bs[k,i+j]+=w
            x[i]+=w;y[j]+=w;bx[k,i]+=w;by[k,j]+=w
            assert F(abs(i-j),q)<=dev
    assert sum(tab.values())==A*B*h
    assert all(x[i]==a[i]*B*h and y[i]==b[i]*A*h for i in range(q))
    H=lambda z:entropy(z.values())
    assert H(tab)/H(xy)==H(bs)/H(su)
    assert H(bs)/H(su)<=min(H(bx)/H(x),H(by)/H(y))
    out["conditional_quantiles"]+=1


def cycle_count(q,out):
    # Count the trace integral by four-digit difference multiplicities.
    counts=Counter()
    for x in product(range(q),repeat=4):
        u=[x[i]-x[(i+1)%4] for i in range(4)]
        dist=Counter({0:1})
        for z in u:
            nxt=Counter()
            for a in range(q):
                for s,n in dist.items():nxt[s+z*a]+=n
            dist=nxt
        counts.update(dist)
    assert sum(counts.values())==q**8
    assert counts[0]<=1000*q**6
    # Recount from independently chosen differences and their allowable origins.
    v=range(-q+1,q)
    ux=[];uz=[]
    for a,b,c in product(v,repeat=3):
        n=max(0,q-(max(0,c,b+c,a+b+c)-min(0,c,b+c,a+b+c)))
        if n:ux.append(((a,b,c),n))
        n=max(0,q-(max(0,c,b,a)-min(0,c,b,a)))
        if n:uz.append(((a,b,c),n))
    t=sum(w*z for (a,b,c),w in ux for (d,e,f),z in uz if a*d+b*e+c*f==0)
    assert t==counts[0]
    out["trace_integrals"]+=1
    return t


def energy(q,r,T,out):
    vec=list(product(range(q),repeat=r))
    for k in range(1,10):
        A=[x for i,x in enumerate(vec) if (11*i+i*i+(i>>2))%k==0]
        M=len(A)
        c=Counter()
        for x,y in product(A,repeat=2):
            s=tuple(u+v for u,v in zip(x,y))
            h=sum(u*u+v*v for u,v in zip(x,y))
            c[s,h]+=1
        E=sum(n*n for n in c.values())
        # E/M³ ≤ (q^r/M)^(8/r) · T/q^8, cleared exactly.
        assert E**r*M**8<=(M**3*T)**r
        out["paraboloid_energies"]+=1


def stopping(out):
    # Deterministic core of the redraw estimate with squared increments scaled by 4.
    for symbols in product(range(4),repeat=7):
        # 0 no increment, 1 small coin, 2 unavailable small coin, 3 unrefreshed move.
        hits=sum(z in (1,2) for z in symbols);bad=symbols.count(2)
        target=1+sum(symbols)%3
        s=u=0
        for z in symbols:
            if s<target*4 and z==1:s+=2
            if z==3:s+=1;u+=1
        assert s<=target*4+2+u
        if hits-bad>=2*target:assert s>=4*target
        out["stopped_paths"]+=1


def main():
    out=Counter()
    for n in [3,4]:
        vec=[a for a in product(range(3),repeat=n) if any(a)]
        for a,b in product(vec,repeat=2):
            digit_transport(a,b,tuple(range(n)),out)
            if n==3:
                digit_transport(a,b,(-7,2,4),out)
                for h in [2,3,5]:bins(a,b,h,out)
    for q in range(2,7):
        t=cycle_count(q,out)
        if q==2:
            for r in [8,9]:energy(q,r,t,out)
    stopping(out)
    print(json.dumps(dict(out),indent=2,sort_keys=True))


if __name__=="__main__":main()

