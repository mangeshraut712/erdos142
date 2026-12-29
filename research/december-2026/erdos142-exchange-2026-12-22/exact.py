from pairs import *
from math import gcd
import sys
def negative(M):
    """Exact symmetric elimination over integers, with a witness for every negative case."""
    n=len(M)
    for i,row in enumerate(M):
        if row[i]<0:return [int(i==j) for j in range(n)]
    if not n:return
    k=next((i for i,row in enumerate(M) if row[i]),None)
    if k is None:
        for i,row in enumerate(M):
            for j,v in enumerate(row):
                if v:
                    ans=[0]*n;ans[i]=1;ans[j]=-1 if v>0 else 1
                    return ans
        return
    h=M[k][k]
    A=[i for i in range(n) if i!=k]
    B=[[h*M[i][j]-M[i][k]*M[k][j] for j in A] for i in A]
    div=gcd(*(x for row in B for x in row))
    if not div:return
    z=negative([[x//div for x in row] for row in B])
    if z is not None:
        ans=[h*t for t in z];ans.insert(k,-sum(M[k][i]*t for i,t in zip(A,z)))
        c=gcd(*ans);ans=[x//c for x in ans]
        assert quadratic(M,ans)<0
        return ans

def search(end):
    totals=Counter(); first={}
    for n,m,e,l,u,Z in samples(end):
        v=witness2(T[n],m)
        for a,b in combinations(Z,2):
            R,s,W=graph(n,a,b);M=matrix(s,W)
            tags=['all']
            if reverse(n,a)==b:tags.append('mirror')
            if v:tags+=['power']
            if (a&-a)*b==(b&-b)*a:tags.append('shift')
            z=negative(M)
            for tag in tags:
                totals[tag]+=1
                if z:
                    totals[tag+'-indef']+=1
                    first.setdefault(tag,(n,m,e,l,u,v,a,b,R,z,quadratic(M,z)))
            if v:
                # For a genuine quadratic support, the untruncated
                # imbalance bound is valid when |A minus B| <= 2e/v.
                if len(R)*v<=4*e:
                    totals['global']+=1
                    A=[[e*v.denominator**2*x-s[i]*s[j]*v.numerator**2 for j,x in enumerate(row)] for i,row in enumerate(M)]
                    y=negative(A)
                    if y:
                        totals['global-fails']+=1
                        first.setdefault('curved',(n,m,e,l,u,v,a,b,R,y,quadratic(A,y)))
    print(totals)
    for k,v in first.items():print(k,v)
if __name__=='__main__':search(int(sys.argv[1]))
