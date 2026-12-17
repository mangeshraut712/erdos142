from explore_columns_lp import *
from fractions import Fraction as F
from itertools import combinations,product


def triples(d):
    valid=[]
    I=list(combinations(range(d+1),2))
    for (a,b),(x,y),(i,j) in product(I,repeat=3):
        m,n,p=b-a,y-x,j-i
        L=max(b-x+max(m,n),y-i+max(n,p))
        span=j-a+2*L
        l,r=max(a,x,i),min(b,y,j)
        if r<=l:
            l=r=0
        if span>=3*d:continue
        valid.append((a,b,x,y,i,j,l,r,span))
    return np.array(valid,dtype=np.int32).T


def oracle(d,rad,rat,iterations=8):
    M=d*rad
    V=triples(d)
    print('size',V.shape)
    a,b,x,y,i,j,l,r,span=V
    extra=[]
    for rnd in range(iterations):
        res,A,bound,tags=program(d,rad,F(5,2),rat=rat,extra=extra)
        R=res.x[:M+1];C=res.x[M+1:]
        f=C[b]-C[a]+C[y]-C[x]+C[j]-C[i]+C[l]-C[r]
        vals=[]
        for length in sorted(set(span)):
            X=np.where(span==length)[0]
            op=X[np.argmax(f[X])]
            value=f[op]
            j0=[(M+1+int(V[u,op]),1 if u in (1,3,5,6) else -1) for u in range(8)]
            for u in range(1,M+1):
                t=F(5*u,6*int(length))
                mi=int(t)
                base=[0,1,2,2,3,4,4,4,4,5,5,6,6,7,8,8,8]
                if mi+1>=len(base):continue
                v=base[mi]+(t-mi)*(base[mi+1]-base[mi])
                if rat:
                    for p in range(1,rat+1,2):
                        q=(3*p*int(length)+u-1)//u
                        v1=F((5*p+1),2*q)
                        a1=int(v1)
                        if a1+1>=len(base):continue
                        v=max(v,base[a1]+(v1-a1)*(base[a1+1]-base[a1]))
                if value*float(v)>R[u]+1e-6:
                    tag=('tr',tuple(int(z) for z in V[:,op]),u,str(v))
                    items=[(h,t0*v) for h,t0 in j0]+[(u,-1)]
                    vals.append((value*float(v)-R[u],tag,items))
        print('violations',len(vals),sorted(vals,reverse=True)[:1],flush=True)
        if not vals:
            print('cdf',np.round(C,4))
            print('r',np.round(R[:3*d+1],4))
            break
        extra.extend((tag,items) for _,tag,items in vals)
    return res

