"""Exact lower bounds using even/odd counts and ordinary interval cuts."""
from spectrum import data
from check import count, rankrows
def path(a,b,h):
    t=max(0,min(a,b,(a+b-h)//2))
    return t*(a+b-h-t)
def run():
    T=data(3);R=rankrows()
    scalar={};split={}
    first={};cross=0
    for n in range(1,len(R)):
        l=(n+1)//2;r=n//2
        if n<=2:
            scalar[n]=[0]*(n+1)
            split[n]={(i,j):0 for i in range(l+1) for j in range(r+1)}
            continue
        def child(q,m,h):
            return min(split[q][j,m-j]+path(j,m-j,h)
                       for j in range(max(0,m-q//2),min(m,(q+1)//2)+1))
        raw={(i,j):child(l,i,r-j)+child(r,j,l-i) for i in range(l+1) for j in range(r+1)}
        A=[]
        E=(n-1)**2//4
        for m in range(n+1):
            z=min(raw[i,m-i] for i in range(max(0,m-r),min(m,l)+1))
            z=max(z,m-R[n])
            for d in range(1,n//2+1):
                z=max(z,min(scalar[d][i]+scalar[n-d][m-i] for i in range(max(0,m-(n-d)),min(d,m)+1)))
            h=n-m
            if 7*h+3<=n:
                z=max(z,E+h*(h-1)-sum(sorted((i//2+(n-1-i)//2+min(i,n-1-i) for i in range(n)),reverse=True)[:h]))
            if n in T:
                assert z<=T[n][m][0]
                if n>3:cross+=1
                z=T[n][m][0]
            A.append(z)
            if R[n]<m<n:
                for D in (3,4,5,6):
                    if z*(n-R[n])**D<=E*(m-R[n])**D:
                        first.setdefault(D,(n,m,z))
        scalar[n]=A
        split[n]={(i,j):max(z,A[i+j]) for (i,j),z in raw.items()}
        if n<=18:
            for B in range(1<<n):
                i=(B&0x55555555).bit_count()
                assert count(B,n)>=split[n][i,B.bit_count()-i]
    print('propagation vs exact cells',cross,'; first inconclusive n,m,lower',first)
    assert min([len(R)]+[a[0] for d,a in first.items() if d>=4])>128
    assert 5 not in first
if __name__=='__main__':run()
