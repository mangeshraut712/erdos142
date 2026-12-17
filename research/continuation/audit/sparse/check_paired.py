"""Exact finite checks for the paired-slot audit. No floating logarithms."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod
import json


def spectrum4(v):
    a,b,c,d=v
    return (sum(v)**2,(a-c)**2+(b-d)**2,
            (a+c-b-d)**2,(a-c)**2+(b-d)**2)


def binary(phi,marks,out,check_marks):
    # phi values are integer numerators, phi[0] is their common scale.
    @lru_cache(None)
    def subtree(m):
        h=len(m)//2
        if h==1:
            a,b=m
            return tuple(phi[y]*sum(a[(x+y)%4]*b[x] for x in range(4))
                         for y in range(4))
        a,b=subtree(m[:h]),subtree(m[h:])
        return tuple(phi[y]*sum(a[(y-x)%4]*b[x] for x in range(4))
                     for y in range(4))
    v=marks[0];N=sum(v)
    assert N
    z0=sum(subtree((v,v)))
    z=F(z0,N*N*phi[0])
    for s in range(4):
        q=F(sum(phi[(s+x)%4]*v[x] for x in range(4)),N*phi[0])
        assert z>=q*q
        out["root_means"]+=1
    prev=z
    for n in [1,2,4,8,16]:
        h=subtree((v,)*(2*n));g=sum(h)
        assert g>0 and h[1]==h[3]
        if n>1:
            lower=sum(subtree((v,)*n))
            z=F(g,lower*lower*phi[0])
            assert z>=prev*prev
            prev=z
            out["tree_normalizers"]+=1
        for j in range(n.bit_length()):
            u=1<<j
            base=(N**(2*n) if u==1 else sum(subtree((v,)*u))**(2*n//u))
            expected=F(g,base*phi[0]**sum(n>>k for k in range(j,n.bit_length())))
            lower=F(1)
            for k in range(j,n.bit_length()):
                a=1<<k
                den=(N if a==1 else sum(subtree((v,)*a)))
                num=sum(subtree((v,)*(2*a)))
                lower*=F(num,den*den*phi[0])**(n//a)
            assert expected==lower
            out["partial_normalizers"]+=1
        if n>4 and not check_marks:continue
        for w in marks[1:]:
            one=sum(subtree((w,)+(v,)*(2*n-1)))
            all_sum=sum(subtree((w,)*(2*n)))
            assert one**(2*n)<=all_sum*g**(2*n-1)
            out["marked_response"]+=1
        sources=tuple(marks[(3*i+i//2+n)%len(marks)] for i in range(2*n))
        mixed=spectrum4(subtree(sources))
        same=[spectrum4(subtree((f,)*(2*n))) for f in sources]
        assert all(mixed[i]**(2*n)<=prod(a[i] for a in same) for i in range(4))
        out["pointwise_holder"]+=4


def cells(out):
    for P in range(2,50):
        for H in range(2,15):
            parts=[{x for x in range(P) if x*H//P==i} for i in range(H)] if P>=H else [{i} for i in range(P)]
            for block in parts:
                if P>=H:
                    assert 2*H*len(block)>=P and H*(max(block)-min(block))<P
                for other in parts:
                    D={(x-y)%P for x,y in product(block,other)}
                    assert (len(D)*H<=4*P if P>=H else len(D)==1)
                    out["cell_pairs"]+=1


def tree_information(p,seed,out):
    # Values are exp(total mass times entropy). Indices are D,A,B,W,D+A,D+B.
    mass={}
    for d,a,b in product(range(p),repeat=3):
        i=d*p*p+a*p+b
        z=(int((seed>>i)&1) if p==2 else
           ((17*i+5)*(i+seed+1)+seed*seed+(d+b)**2+11*a*d)%5)
        if z:mass[d,a,b,(d+a+b)%p,(d+a)%p,(d+b)%p]=z
    T=sum(mass.values())
    if not T:return
    @lru_cache(None)
    def H(*args):
        counts=Counter()
        for variables,n in mass.items():
            counts[tuple(variables[i] for i in args)]+=n
        return F(T**T,prod(x**x for x in counts.values()))
    def I(d,a,w):
        return H(d,w)*H(a,w)/(H(w)*H(d,a,w))
    i0=H(0)*H(3)/H(0,3)
    iL=H(0)*H(4)/H(0,4)
    iR=H(0)*H(5)/H(0,5)
    cost=H(0)*H(1)*H(2)/H(0,1,2)
    left=I(0,1,3);right=I(0,4,3)
    assert left*i0==iR*I(0,1,5)
    assert right*i0==iL*I(0,2,4)
    assert 1<=I(0,1,5)<=cost and 1<=I(0,2,4)<=cost
    delta=H(0)/i0
    dl=H(0)/iL;dr=H(0)/iR
    # Optimal multiplicative residual in the provisional SB comparison.
    E=delta/(left*right)**2
    assert (dl*dr)**2<=delta**3*cost**4*E
    out["information_chain_rules"]+=2
    out["descent_implications"]+=1


def selection(p,out):
    # Each v has arbitrary prescribed fibers T_v and a positive integer weight.
    for seed in range(1,30):
        G=list(range(p-1))
        V=list(range(p))
        vals=[(v*v+3*seed+v*seed)%7+1 for v in V]
        cap=1+seed%(p-1)
        good=[]
        for v in V:
            subset=[x for x in G if (x*x+3*x*v+v*seed+1)%7>=2]
            if not subset:subset=[v%(p-1)]
            mult=Counter((x-y)%p for x,y in product(subset,repeat=2))
            good.append({(x,y) for x,y in product(subset,repeat=2) if mult[(x-y)%p]<=cap})
        rho=F(min(map(len,good)),len(G)**2)
        if not rho:continue
        Z=[(x,y) for x,y in product(G,repeat=2)
           if 2*sum(vals[v] for v in V if (x,y) in good[v])>=rho*sum(vals)]
        assert 2*len(Z)>=rho*len(G)**2
        D=Counter((x-y)%p for x,y in Z)
        assert max(D.values())*rho**2*len(G)**2<=4*cap*len(Z)
        out["weighted_fiber_selections"]+=1


def schedules(out):
    assert 2**100*3**241<4**241
    for r in range(1,129):
        assert 1+r<=2*F(3,2)**r
        assert sum(F(3,4)**(j-1)*2**j*(r-j+2) for j in range(1,r+1))<=16*F(3,2)**r
        out["descent_costs"]+=1
    for j in range(1,257):
        loss=F(1);charge=F(0);Q=F(0)
        for i in range(1,j+1):
            r=1
            while 4**r<3**r*min(i*i,j):r+=1
            q=F(3,4)**r
            Q+=q
            assert q*min(i*i,j)<=1 and q*min(i*i,j)>=F(3,4)
            charge+=F(3,2)**r/2**i
            loss*=F(1)/(1-q/2)
        assert charge<40 and Q<=3 and loss<12
        out["logarithmic_schedules"]+=1


def main():
    out=Counter()
    cells(out);schedules(out)
    for p in range(2,20):selection(p,out)
    for p in range(2,6):
        for seed in range(1,256 if p==2 else 65):tree_information(p,seed,out)
    phis=sorted({spectrum4(x) for x in product(range(3),repeat=4) if any(x)})
    for phi in phis:
        for mask in range(1,16):
            v=tuple((mask>>i)&1 for i in range(4))
            marks=[v]+[tuple(x[i]*v[i] for i in range(4))
                       for x in product(range(2),repeat=4) if any(x) and all(x[i]<=v[i] for i in range(4))]
            marks.append(tuple((2+i*i)*v[i] for i in range(4)))
            binary(phi,marks,out,mask==15)
    print(json.dumps(dict(out),indent=2,sort_keys=True))


if __name__=='__main__':main()

