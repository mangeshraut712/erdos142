"""Independent small-ring checks of EXACT_TORSION and JET_VALUATIONS.
Run with python3 -B. All tests are deterministic and integer or Fraction based.
The calculations do not establish limiting estimates.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt, prod
from random import Random
import json

stat = Counter()
rng = Random(613622914)

def vp(x, p):
    assert x
    if p == 2:
        return (x & -x).bit_length()-1
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v

def depth(k,p):
    h=1
    while p**h<=k:
        h+=1
    return h

class Ring:
    def __init__(self,p,B):
        self.p,self.B = p,B
        self.m = p**B
        self.pw = [p**i for i in range(B+1)]

    def val(self,x):
        if x==0:
            return self.B
        return min(self.B,vp(x,self.p))

    def dot(self,x,y):
        return sum(u*v for u,v in zip(x,y))%self.m

    def sub(self,x,y,a=1):
        return [(u-v*a)%self.m for u,v in zip(x,y)]

    def mul(self,x,a):
        return [(u*a)%self.m for u in x]

    def diagonal(self,rows):
        """Return log_p orders of the cyclic factors of the span.
        Row operations clear the lowest pivot column below it, after
        which that column and row can both be discarded."""
        work=[r[:] for r in rows if any(r)]
        ans=[]
        while work:
            e,i,j=min((self.val(x),i,j) for i,row in enumerate(work)
                       for j,x in enumerate(row) if x)
            a=work.pop(i)
            pe=self.pw[e]
            iv=pow(a.pop(j)//pe,-1,self.m//pe)
            nxt=[]
            for row in work:
                c=row.pop(j)
                t=self.sub(row,a,(c//pe)*iv) if c else row
                if any(t):
                    nxt.append(t)
            ans.append(self.B-e)
            work=nxt
        return ans

class Kernel:
    """Column operations on the variables, independent from diagonal()."""
    def __init__(self,R,d):
        self.R = R
        self.basis = [[int(i==j) for j in range(d)] for i in range(d)]
        self.log_size=d*R.B

    def proj(self,r):
        return [self.R.dot(r,v) for v in self.basis]

    def order(self,r):
        return self.R.B-min(self.R.val(x) for x in self.proj(r))

    def impose(self,r):
        R=self.R
        a=self.proj(r)
        e,i=min((R.val(x),j) for j,x in enumerate(a))
        if e==R.B:
            return 0
        d=R.pw[e]
        q=R.m//d
        pivot=self.basis[i]
        iv=pow(a[i]//d,-1,q)
        for j,y in enumerate(a):
            if j!=i and y:
                self.basis[j]=R.sub(self.basis[j],pivot,iv*(y//d)%q)
        self.basis[i]=R.mul(pivot,q)
        self.log_size-=R.B-e
        assert not any(self.proj(r))
        return R.B-e

def groups(word):
    T=defaultdict(list)
    for i,b in enumerate(word):
        T[b].append(i)
    return list(T.values())

def avg(T,k,q):
    return sum((F(len(v),len({x%q for x in v})) for v in T),F(0))/k

def lag(nodes,x,i):
    return prod(F(x-t,nodes[i]-t) for j,t in enumerate(nodes) if j!=i)

def test_fibers(R,k,D,c,word,q,h,H,spec):
    p,B=R.p,R.B
    m=len(set(word))
    rank=sum(b>h*H for b in spec)
    assert k*rank<=128*h*m*q
    stat["sample_rank_bounds"]+=1
    if rank:
        stat["active_sample_ranks"]+=1
    if k<q+D:
        return
    steps=[R.sub(c(t+q),c(t)) for t in range(D)]
    gen=[R.mul(v,R.pw[min(B,h*H+1)]) for v in steps]
    def inside(v):
        return sum(R.diagonal(gen+[v]))==sum(max(0,b-h*H-1) for b in spec)
    # Include the smallest and largest rows in each class of residues.
    for a in sorted({0, min(q-1,1), q-1, rng.randrange(q)}):
        ids=list(range(a,k,q))
        if len(ids)<=h:
            continue
        values=[c(t) for t in ids[:D+1]]
        step=R.pw[min(B,h*H)]
        active=any(not inside(R.mul(R.sub(v,values[0]),step)) for v in values[1:])
        stat["rows"]+=1
        if active:
            stat["active_rows"]+=1
            assert max(Counter(word[t] for t in ids).values())<=h
        # Check (42) directly by adjoining the divided-difference generator.
        if len(values)>D:
            raw=values
            for i in range(1,D+1):
                raw=[R.sub(v,u) for u,v in zip(raw,raw[1:])]
                if i>h:
                    b=1+vp(factorial(i),p)
                    A=[R.mul(v,p**b) for v in steps]
                    assert sum(R.diagonal(A+[raw[0]]))==sum(max(x-b,0) for x in spec)
                    stat["factorial_divisibility"]+=1
        for _ in range(3):
            loc=rng.sample(range(len(ids)),h+1)
            z=rng.randrange(len(ids))
            out=R.mul(c(ids[z]),step)
            for j,v in enumerate(loc):
                lam=lag(loc,z,j)*p**(h*H)
                assert lam.denominator%p
                out=R.sub(out,c(ids[v]),lam.numerator*pow(lam.denominator,-1,R.m))
            assert inside(out)
            stat["group_interpolations"]+=1

def torsion(p,B,D,word,brute=False):
    R=Ring(p,B)
    k,m=len(word),len(set(word))
    assert D<k
    T=groups(word)
    H=depth(k,p)
    def bvec(t):
        return [comb(t,i)%R.m for i in range(1,D+1)]
    def delta(t,q):
        return R.sub(bvec(t+q),bvec(t))
    eq=[R.sub(bvec(u),bvec(v[0])) for v in T for u in v[1:]]
    K=Kernel(R,D)
    for row in eq:
        K.impose(row)
    if k<180:
        assert sum(R.diagonal(eq))==D*B-K.log_size
        stat["double_diagonal"]+=1
    if brute:
        good=0
        for a in product(range(R.m),repeat=D):
            if all(R.dot(row,a)==0 for row in eq):
                good+=1
        assert good==p**K.log_size
        stat["exhaustive_coefficients"]+=R.m**D
    def c(t):
        return K.proj(bvec(t))
    def subgroup(q):
        return [K.proj(delta(i,q)) for i in range(D)]
    spec=R.diagonal(subgroup(1))
    assert sum(spec)==K.log_size
    d=len(spec)
    n=p**(depth(D,p)-1)
    q=p*n if p!=2 else 4*n
    if p*n<=k:
        assert d <= 8*D*avg(T,k,n)
    else:
        assert d<=m
    stat["modp_ranks"]+=1
    z=1
    prev=spec
    while z<q:
        u=p*z
        order=(D+(p-1)*z-1)//((p-1)*z)
        lat=subgroup(u)
        now=R.diagonal(lat)
        mult=[R.mul(v,p**order) for v in subgroup(z)]
        assert sum(R.diagonal(lat+mult))==sum(now)
        if u<=k:
            assert sum(prev)-sum(now)<=2*u*avg(T,k,u)*order
        stat["cyclotomic_quotients"]+=1
        prev=now
        z=u
    r=(D+n-1)//n
    specn=R.diagonal(subgroup(n))
    test_fibers(R,k,D,c,word,q,1,H,prev)
    if p>=5 and D*3<n*p:
        test_fibers(R,k,D,c,word,n,r,H,specn)
    assert k*sum(b>H+3 for b in specn)<=128*m*q
    assert k*sum(b>r*H+3 for b in specn)<=512*m*D
    stat["primary_groups"]+=1
    if spec and max(spec)>H+3:
        stat["long_cyclic_factors"]+=1
    if k>=1024*D:
        stat["long_words"]+=1

def jet(D,p,T):
    k=max(T)+1
    H=depth(k,p)
    l=len(T)
    E=F(sum(2*vp(t-u,p) for u,t in combinations(T,2)),l*l)
    B=1+max((vp(t-u,p) for u,t in combinations(T,2)),default=0)*3*D
    R=Ring(p,B)
    K=Kernel(R,D)
    W=Kernel(R,2*D)
    u=isqrt(D-1)+1
    total=0
    for j in range(D):
        raw=[[0]*j+[comb(i,j)*t**(i-j)%R.m for i in range(j,2*D)] for t in T]
        admissible=j*l>=10*D
        if admissible:
            costs=[K.order(r[:D]) for r in raw]
            assert max(costs)<=16*D*E
            assert not max(costs) or len({t%p for t in T})*j<D
            total+=sum(max(0,b-4*H*j) for b in costs)
            assert sum(min(b,4*H*j) for b in costs)<=8*H*(j+D+H*D+2*H*l+2*l)
            stat["jet_sites"]+=l
            stat["nonzero_jet_sites"]+=sum(b>0 for b in costs)
        gain=0
        for r in raw:
            K.impose(r[:D])
            gain+=W.impose(r)
        if admissible:
            # Stronger valuation check prior to truncation. Choose the b-largest
            # sites. No symbolic generic witness is needed for the test.
            top=sorted(range(l),key=costs.__getitem__,reverse=True)[:D]
            for count in range(1,min(l,D)+1):
                t=top[:count]
                det=sum(vp(T[v]-T[a],p) for a,v in combinations(t,2))
                assert gain>=sum(costs[v] for v in t)-det
                stat["multiplier_witnesses"]+=1
            if j>u:
                heavy=[b for b in costs if b>8*H*u]
                assert len(heavy)<=2*u and 4*gain>=sum(heavy)
    assert total<=D*D*(E+F(H,l))
    stat["cap_sums"]+=1
    stat["positive_cap_tails"]+=int(total>0)
    assert K.log_size==0

def deep_example(p):
    # Y(X)=(X-1)^j X^(L-1-j)/p^b, T={1} plus multiples of p^a.
    # All lower jets are integral. Order-j derivative at 1 has depth b.
    L,j,a=400,26,48
    u=isqrt(L-1)+1
    l=161
    H=depth(1+(l-1)*p**a,p)
    b=a*(L-2*j)
    assert all(a*(L-1-j-z)>=b for z in range(j))
    assert j>u and l*j>=10*L and b>8*H*u
    # Direct expansion of the j-th jet at the isolated site
    s=sum((-1)**(j-i)*comb(j,i)*comb(L-1-j+i,j) for i in range(j+1))
    assert s==1
    stat["constructed_heavy_witnesses"]+=1

def main():
    for p in [2,3,5,7,11,13,17,19,23]:
        deep_example(p)
        for D in [1,2,3,4,5,8,9,11,13,16,18,22]:
            # binomial constraints include instances where q>k
            for i,k in enumerate([2*D+3,6*D+11,39*D+1,12*D+7]):
                f=[lambda x:x%(D+1),lambda x:min(x,k-1-x),
                   lambda x:(x*x+x)%(2*D+3),lambda x: rng.randrange(D+2)][i]
                torsion(p,2*depth(k,p)*p+7,D,[f(x) for x in range(k)])
        for D in [5,9,14,17]:
            # Site clusters and sites on a deep p-adic lattice
            for T in [[p**2*i for i in range(24)],
                      [1]+[p**10*i for i in range(70)],
                      [i*p+i%3 for i in range(30)] if p>=3 else [i*4+i%3 for i in range(30)]]:
                jet(D,p,T)
    for p in (2,3,5):
        for deg in range(1,4):
            for a in (1,2,3):
                torsion(p,2,deg,[i%a for i in range(9)],True)
        torsion(p,30,8,[min(i,8191-i) for i in range(8192)])
    print(json.dumps(dict(stat),indent=2,sort_keys=True))
if __name__=="__main__":
    main()
