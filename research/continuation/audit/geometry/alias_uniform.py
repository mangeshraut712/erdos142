"""Integer aliases on arithmetic lattices, exploratory.
Use variable X for the forward difference on h Z,
D=log(1+X)/h for differentiation."""
from math import factorial
from functools import lru_cache

@lru_cache(maxsize=262144)
def vp(x,p):
    if not x: return 10**9
    if p==2:return (x&-x).bit_length()-1
    v=0
    while x%p==0:
        v+=1;x//=p
    return v

def profile(L,p,h_exp=0,scaled=False, verbose=False):
    V=vp(factorial(L),p)+L*h_exp+4
    powers=[p**i for i in range(V+1)]
    m=powers[-1]
    c=[[0]*L for _ in range(L)]
    c[0][0]=1
    for i in range(1,L):
        for j in range(1,i+1):
            c[j][i]=c[j-1][i-1]-(i-1)*c[j][i-1]
    rows=[]
    for j in range(L):
        row=[]
        for i in range(L):
            d=factorial(i)
            v=vp(d,p)
            row.append(c[j][i]*powers[V-v-h_exp*j]*pow(d//powers[v],-1,m)%m)
        if scaled:
            v=V-min(vp(x,p) for x in row)
            row=[(x*powers[v])%m for x in row]
        rows.append(row)
    # note D^j/j! starts at degree j. row j=0 here is zero mod m.
    # parameterize dual annihilator of new rows
    basis=[[int(i==j) for i in range(L)] for j in range(L)]
    def project(row):
        a=[sum(x*y for x,y in zip(row,v) if x and y)%m for v in basis]
        v,i=min((vp(x,p),i) for i,x in enumerate(a))
        return max(0,V-v),i,a
    def impose(row):
        b,i,a=project(row)
        if b:
            q=powers[b];hv=powers[V-b]; iv=pow(a[i]//hv,-1,q)
            pivot=basis[i]
            for z in range(L):
                if z!=i and a[z]:
                    alpha=(a[z]//hv*iv)%q
                    basis[z]=[(x-alpha*y)%m for x,y in zip(basis[z],pivot)]
            basis[i]=[(x*q)%m for x in pivot]
        return b
    bvals=[]
    for j in range(1,L):
        bvals.append(impose(rows[j]))
        ranks=[bvals[-1]]
        for i in range(1,L-j):
            b=impose([0]*i+rows[j][:-i])
            if b==0: break
            ranks.append(b)
        if verbose:print(p,j,len(ranks),sum(ranks),ranks)
    return bvals
if __name__=='__main__':
    for L in [13,32,64,96]:
        for p in (2,3,5,7,11,17,31):
            for a in (0,1):
                b=profile(L,p,a)
                print(L,p,a,sum(b),b,flush=True)
