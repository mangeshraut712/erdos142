"""Independent finite tests for the four-fiber argument.
All arithmetic is integer. Grid tests use open arcs, so shared endpoints
have no effect. The proposition in quartet_bound.tex is proved separately.
"""
from itertools import combinations_with_replacement
from collections import Counter
import json
assert __debug__

def dyadic():
    ntests=0
    for r in range(9):
        n=1<<r
        def k(i,j,level):
            return min((((i-1)>>q)+((j-1)>>q)+1)<<q for q in range(level+1))
        for i in range(1,n+1):
            for j in range(1,n+1):
                v=k(i,j,r)
                assert v==k(n+i,j,r+1)-n
                assert ((i-1)^(j-1))+1<=v
                assert i!=1 or v==j
                ntests+=1
    return ntests

def test_packing(n,m):
    levels=list(combinations_with_replacement(range(m+1),n))
    xs=[v[::-1] for v in levels if v[-1]]
    ys=[v[::-1] for v in levels if v[(n-1)//2] and 2*sum(v)<=n*m]
    k={(i,j):min((((i>>r)+(j>>r)+1)<<r) for r in range(n.bit_length()))-1
       for i in range(n) for j in range(n)}
    count=eq=0
    for x in xs:
        for y in ys:
            if n*x[0]+sum(y)>n*m:continue
            vals=[0]*n
            for i,u in enumerate(x):
                if not u:break
                for j,v in enumerate(y):
                    if not v:break
                    idx=k[i,j]
                    vals[idx]=max(vals[idx],min(m,u+v))
            for j in range(n-2,-1,-1):vals[j]=max(vals[j],vals[j+1])
            count+=1
            assert sum(vals)>=sum(x)+sum(y)
            eq+=sum(vals)==sum(x)+sum(y)
    return dict(size=n,scale=m,checks=count,equalities=eq)

def support(D,n):
    return [i for i in range(n) if (D>>i)&1]

def grid(n):
    # At grid points i/n use the interior of [(i/n),(i+1)/n].
    # For 2B against D+D it suffices to test the three neighboring
    # residue offsets. Count all pairs after requiring D to contain 0.
    out=Counter()
    for D in range(1,1<<n,2):
        ii=support(D,n)
        d=len(ii)
        if 2*d>n:continue
        blocked={(j+k+s)%n for j in ii for k in ii for s in (-1,0,1)}
        A=[i for i in range(n) if (2*i)%n not in blocked]
        if 2*(len(A)+d)<=n:continue
        for mask in range(1<<len(A)):
            b=mask.bit_count()
            if 2*b>n or 2*(b+d)<=n:continue
            jj=[A[j] for j in support(mask,len(A))]
            sm={(i+j+s)%n for i in ii for j in jj for s in (0,1)}
            assert 2*len(sm)>=4*(b+d)-n
            out['pairs']+=1
            out['equality']+=2*len(sm)==4*(b+d)-n
            out['strong_shortfall']+=len(sm)<b+2*d
            # Projection claim is exact on half-open representatives
            # for purposes of measure.
            def proj(I,m):
                return {(i*m+s)%n for i in I for s in range(m)}
            m=2
            while len(proj(ii,m))<2*d:m*=2
            assert len(proj(jj,m))<=n-2*d
            out['higher']+=m>2
            out['max_m']=max(m,out['max_m'])
    return dict(size=n,**dict(out))

if __name__=='__main__':
    data=dict(binary_pairs=dyadic(),
              packing=[test_packing(n,m) for n,m in [(2,32),(4,11),(8,5),(16,3)]],
              grid=[grid(n) for n in range(4,17,2)])
    print(json.dumps(data,indent=2,sort_keys=True))
