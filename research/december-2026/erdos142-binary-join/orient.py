from surplus import solve
from itertools import combinations,product
def maxima(n):
    top=0; out=[]
    def visit(A,B):
        nonlocal top
        if len(A)+B.bit_count()<top:return
        if not B:
            if len(A)>top:top=len(A);out.clear()
            out.append(A)
            return
        bit=B&-B
        x=bit.bit_length()-1
        C=B^bit
        for y in A:C&=~(1<<(2*x-y))
        visit(A+(x,),C)
        visit(A,B^bit)
    visit((),(1<<n)-1)
    return out
def expand(n,i,A):
    F=frozenset(x for x in A if x%2==i)
    X=frozenset(A)-F
    def completes(S):
        return {2*x-y for x in S for y in S}|{(x+y)//2 for x in S for y in S if not (x+y)%2}
    cand=set(range(1-i,n,2))-completes(F)-completes(X)
    def walk(Z,C):
        if not C:
            if not cand-completes(Z):yield F,Z
            return
        x=min(C)
        yield from walk(Z,C-{x})
        yield from walk(Z|{x},C-completes(Z|{x}))
    yield from walk(X,cand)
def calc(g,R,S):
    best=low=2*g
    example=None
    for (A,X),(B,Y) in product(R,S):
        U=[x for x in X if not any(2*y+1-x in A for y in B)]
        V=[y for y in Y if not any(2*x-y-1 in B for x in A)]
        base=2*g-len(A)-len(B)-len(U)-len(V)
        if base>=max(best,low):continue
        edges=tuple([(2*x,2*y) for x,y in combinations(sorted(U),2) if (x+y)//2 in A]+[(2*x+1,2*y+1) for x,y in combinations(sorted(V),2) if (x+y)//2 in B]+[(2*x,2*y+1) for x in sorted(U) for y in sorted(V) if 2*y+1-x in A or 2*x-y-1 in B])
        t,m=solve(edges)
        if base+m<low:example=(sorted(A),sorted(B),U,V,edges,base,t,m)
        best=min(best,base+t);low=min(low,base+m)
    return best,low,example
if __name__=='__main__':
 for n in range(6,46):
    M=maxima(n);g=len(M[0])
    R=[set(r for a in M for r in expand(n,i,a)) for i in range(2)]
    print(n,g,len(M),*map(len,R),flush=True)
    if max(map(len,R))>600:continue
    for i,j in product(range(2),repeat=2):
        if n%2==0 and (i,j)==(1,1):continue
        if n%2 and (i,j)==(1,0):continue
        b,l,w=calc(g,R[i],R[j])
        print(' ',i,j,b,l,w if b!=l else '',flush=True)
