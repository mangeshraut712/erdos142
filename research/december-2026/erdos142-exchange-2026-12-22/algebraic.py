"""All-price test. Enclose the algebraic D=2 endpoints tightly,
classify both ends of each feasible interval by the *exact* PSD
threshold. Separately prove noncontact at exponent 3 by outer bounds.
"""
from exact import *
from cases import possible

def floorroot(x,d):
    lo,hi=0,x+1
    while hi-lo>1:
        q=(lo+hi)//2
        if q**d<=x:lo=q
        else:hi=q
    return lo

def bounds(L,m,D):
    e=L[m][0];B=10**24
    lo=[];hi=[]
    for j,(g,_) in enumerate(L):
        if j==m:continue
        X=g*e**(D-1)*B**D
        q=floorroot(X,D)
        assert q**D<=X<(q+1)**D
        v=Q(D*(q-e*B),(j-m)*B)
        w=Q(D*(q+(q**D!=X)-e*B),(j-m)*B)
        (hi if j>m else lo).append((min(v,w),max(v,w)))
    return (max(x for x,y in lo),max(y for x,y in lo),min(x for x,y in hi),min(y for x,y in hi))

def threshold(M,s,e):
    # Solve M z=s with rational Gaussian elimination.
    A=[list(map(Q,row+[t])) for row,t in zip(M,s)]
    n=len(A);pos=[]
    for j in range(n):
        i=len(pos)
        k=next((h for h in range(i,n) if A[h][j]),None)
        if k is None:continue
        A[i],A[k]=A[k],A[i];v=A[i][j]
        A[i]=[x/v for x in A[i]]
        for h in range(n):
            if h!=i and A[h][j]:
                A[h]=[x-A[h][j]*y for x,y in zip(A[h],A[i])]
        pos.append(j)
    if any(row[-1] for row in A[len(pos):]):return Q(0)
    z=[Q(0)]*n
    for j,row in zip(pos,A):z[j]=row[-1]
    assert all(sum(x*y for x,y in zip(row,z))==target for row,target in zip(M,s))
    energy=sum(x*y for x,y in zip(s,z))
    assert energy>0 and quadratic(M,z)==energy
    val=Q(e,1)/energy
    assert negative([[e*x*val.denominator-val.numerator*s[i]*s[j] for j,x in enumerate(row)] for i,row in enumerate(M)]) is None
    return val

def check(end):
    count=Counter();examples={}
    for n,m,e,l,u,Z in samples(end):
        if len(Z)<2:continue
        r,L,U,h=bounds(T[n],m,3)
        if r<=h:
            print('possible D=3',n,m,e,l,u,r,L,U,h)
            count['D3 uncertain or possible']+=1
        if not possible(T[n],m):continue
        r,L,U,h=bounds(T[n],m,2)
        assert r<=L<=U<=h and power(T[n],m,2,L) and power(T[n],m,2,U)
        for a,b in combinations(Z,2):
            V,s,W=graph(n,a,b);M=matrix(s,W)
            count['support-pairs']+=1
            if negative(M):
                print('plain failure',n,m,e,a,b)
                count['indef']+=1
                continue
            v2=threshold(M,s,e)
            limit=Q(4*e,len(V))
            if limit<r:
                count['outside']+=1
                continue
            assert L<=limit
            if v2>=min(h,limit)**2:tag='never'
            elif v2<r**2:tag='throughout'
            elif v2<min(U,limit)**2 and v2>=L**2:tag='sometimes'
            else:tag='boundary'
            count[tag]+=1
            examples.setdefault(tag,(n,m,a,b,L,min(U,limit),v2))
    print(count)
    for k,v in examples.items():print(k,v)
if __name__=='__main__':check(int(sys.argv[1]))
