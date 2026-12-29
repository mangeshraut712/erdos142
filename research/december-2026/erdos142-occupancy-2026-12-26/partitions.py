"""Doubled integral flows and direct, independent edge checks for AW."""
from collections import Counter
from math import isqrt
def make(D):
    assert D>=2 and not D&(D-1)
    f=Counter({(0,D):2})
    for i in range(1,D):
        f[0,i]=f[D-i,D]=2 if i<=D//2 else 1
    L=D
    while L>=4:
        for a in range(0,D,L):
            c=a+L//2
            for h in range(1,L//4+1):
                f[c-h,c]+=1 if 4*h==L else 2
                f[c,c+h]+=1 if 4*h==L else 2
        L//=2
    return f
def check(D):
    f=make(D)
    diff=[0]*(D+1)
    marks=Counter()
    total=0
    for (i,j),v in f.items():
        assert 0<=i<j<=D and v>0
        diff[i]+=v;diff[j]-=v
        marks[j-i,i]+=v; marks[j-i,j]-=v
        total+=v*(j-i)
    assert diff==[3*D//2+1]+[0]*(D-1)+[-3*D//2-1]
    assert total==diff[0]*D
    assert sum(f.values())<=4*D+D*(D.bit_length()-1)
    z=0;last=None
    for h,x in sorted(marks):
        if h!=last:assert z==0
        z+=marks[h,x];assert 0<=z<=2
        last=h
    assert z==0
    print("D",D,"arcs",len(f),"2V",diff[0],"twice total block mass",sum(f.values()))
def direct(N,n,D,k):
    f=make(D)
    primes=[p for p in range(2,2*N+1) if all(p%i for i in range(2,isqrt(p)+1))]
    bins={h:[p for p in primes if h*N<=p*n*D<(h+1)*N] for h in range(1,D+1)}
    assert all(bins.values())
    sites=Counter(); charge=Counter()
    for (i,j),z in f.items():
        a=i*N//D;b=j*N//D
        sites.update({x:z for x in range(a,b)})
        for p in bins[j-i]:
            for r in range(p):
                row=range(a+r,b,p)
                assert len(row)<=n
                for d in range(1,(len(row)-1)//(k-1)+1):
                    for t in range(len(row)-(k-1)*d):
                        charge[row[t],d*p,p]+=z
    assert all(sites[x]==3*D//2+1 for x in range(N))
    assert max(charge.values(),default=0)<=2
    independent=Counter()
    for d in range(1,(N-1)//(k-1)+1):
        for h,B in bins.items():
            for p in B:
                if d%p:continue
                for i in range(D-h+1):
                    for x in range(i*N//D,(i+h)*N//D-(k-1)*d):
                        independent[x,d,p]+=f[i,i+h]
    assert independent==charge
    print("direct",N,n,D,k,"positive charges",len(charge),"twice multiplicity",sum(charge.values()))
if __name__=='__main__':
    for l in range(1,16):check(1<<l)
    for k in range(3,8):
        for N,n,D in [(161,15,2),(383,12,4),(677,7,8),(1307,4,16)]:direct(N,n,D,k)

def added(D,r):
    """Check (215) again after adding every interior path at unit weight."""
    assert D% (32*4**r)==0
    f=make(D)
    occupied=Counter()
    for (i,j),v in f.items():
        occupied[j-i,i]+=v
        occupied[j-i,j]-=v
    widths=set();paths=D//(32*4**r)
    for u in range(1,paths+1):
        x=[D//(3*2**j)+2**j*u for j in range(r+1)]
        route=x[::-1]+[D-i for i in x]
        assert 2**r*x[-1]<D//2
        for j in range(r):
            h=x[j]-x[j+1]
            assert 8*h>D//(2**j)>4*h and x[j+1]>=h and x[j]+h<=D//2**(j+1)
            assert h not in widths; widths.add(h)
        h=D-2*x[0]
        assert 3*h<D<4*h and h not in widths; widths.add(h)
        for i,j in zip(route,route[1:]):
            occupied[j-i,i]+=2;occupied[j-i,j]-=2
    t=0
    for h,x in sorted(occupied):
        t+=occupied[h,x]
        assert 0<=t<=2
    assert not t
    print('AX.2',D,r,paths,'additional paths',len(widths),'distinct widths')
if __name__=='__main__':
    for ell in [7,9,11,13,15]:
        for r in range(1,(ell-5)//2+1):added(1<<ell,r)
