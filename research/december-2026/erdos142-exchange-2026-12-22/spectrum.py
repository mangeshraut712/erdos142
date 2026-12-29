from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict, Counter
def data(k):
    files=([Path('front3')] if k==3 else [Path(p+str(k)) for p in ('long','extended','front') if Path(p+str(k)).exists()])
    rows=max((f.read_text().splitlines() for f in files),key=len)
    T=defaultdict(list)
    for line in rows:
        kk,n,m,e,b=map(int,line.split())
        assert kk==k and len(T[n])==m
        T[n].append((e,b))
    return T
def hull(L):
    r=max(j for j,(e,b) in enumerate(L) if not e)
    def ratio(i,j):return Q(L[j][0]-L[i][0],j-i)
    H=[]
    for j in range(r,len(L)):
        while len(H)>1 and ratio(H[-2],H[-1])>=ratio(H[-1],j):H.pop()
        H.append(j)
    return [(j,ratio(H[i-1],j) if i else Q(1),ratio(j,H[i+1]) if i+1<len(H) else None) for i,j in enumerate(H)]
def barrier(L,m,v,h):
    e=L[m][0];a=h+1
    if v==None:return False
    return all(g*(e*a)**a>=e*max(0,e*a-v*(m-i))**a for i,(g,b) in enumerate(L) if i<m)
if __name__=='__main__':
    for k in range(3,8):
        out=Counter();pick={}
        for n,L in data(k).items():
            if n<k:continue
            B=hull(L);r=B[0][0]
            for m,l,v in B[1:-1]:
                e,b=L[m]
                out['total']+=1
                for h in [k-1,k,2*k,4*k]:
                    if barrier(L,m,v,h):out[h]+=1;pick[h]=(n,r,m,e,v)
        print(k,out,pick)

