"""Private exact checks for paraboloid_spread.tex."""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter,defaultdict
from math import prod
import json


def digits(q,out):
    b=2*q-1
    K=lambda i,j:(2 if i==j else int(abs(i-j)==1))
    for s in range(b):
        pairs=[(x,s-x) for x in range(q) if 0<=s-x<q]
        assert len(pairs)==q-abs(s-q+1)
        assert sum(K(*p) for p in pairs)==2
        assert all((x-y)**2==s%2 for x,y in pairs if K(x,y))
        out["digit_laws"]+=1
    for v in product((-1,0,1),repeat=q):
        assert sum(K(i,j)*v[i]*v[j] for i,j in product(range(q),repeat=2))==(
             v[0]**2+v[-1]**2+sum((v[i]+v[i+1])**2 for i in range(q-1)))
        out["integer_psd_forms"]+=1


def conv(a,b):
    v=Counter()
    for x,n in a.items():
        for y,m in b.items():v[x+y]+=n*m
    return v


def test_vectors(q,h,m,out):
    b=2*q-1;d=h*h
    vec=list(product(range(q),repeat=d))
    code={x:sum(u*b**i for i,u in enumerate(x))+b**d*sum(u*u for u in x) for x in vec}
    assert len(set(code.values()))==len(vec)
    actual=defaultdict(Counter);data={};joint=Counter()
    for x,y in product(vec,repeat=2):
        s=tuple(u+v for u,v in zip(x,y))
        T=sum((u-v)**2-(u+v)%2 for u,v in zip(x,y))
        p=code[x]+code[y]
        assert p not in data or data[p]==(s,T)
        data[p]=(s,T)
        if p%2==0 and p//2 in code.values():assert x==y
        out["encoded_pairs"]+=1
        denoms=[]
        for j in range(h):
            ids=range(j*h,(j+1)*h)
            a=[2 if x[i]==y[i] else int(abs(x[i]-y[i])==1) for i in ids]
            denoms.append(sum(prod(a[:k]+a[k+1:]) for k in range(h))
                          if j<m else prod(a))
        u=prod(denoms)
        if u:actual[s][T]+=u
        joint[x,y]=u

    total=(2*b)**(d-m)*(q*q*h)**m
    assert sum(joint.values())==total
    for s,counts in actual.items():
        terms=Counter({0:1});scale=1
        for j in range(m):
            z=Counter()
            for i in range(j*h,j*h+h):
                for x in range(q):
                    y=s[i]-x
                    if 0<=y<q:z[(x-y)**2-s[i]%2]+=1
            assert sum(z.values())==sum(q-abs(s[i]-q+1) for i in range(j*h,j*h+h))
            terms=conv(terms,z)
            scale*=sum(z.values())
        assert sum(counts.values())==2**(d-m)*scale
        assert counts==Counter({k:w*2**(d-m) for k,w in terms.items()})
        ratio=F(sum(counts.values())*b**d,total)
        assert ratio==F(scale*b**m,(q*q*h)**m)
        out["conditional_height_laws"]+=1
    # All subsets of a short prefix, with both sparse and dense masks.
    sub=vec[:min(9,len(vec))]
    row={x:sum(joint[x,y] for y in vec) for x in sub}
    upper=max(max(z.values()) for z in actual.values())
    for mask in range(1,1<<len(sub)):
        A=[x for i,x in enumerate(sub) if mask>>i&1]
        Q=sum(joint[x,y] for x,y in product(A,repeat=2))
        assert Q*total>=sum(row[x] for x in A)**2
        assert Q<=len({code[x]+code[y] for x,y in product(A,repeat=2)})*upper
        out["subset_psd_bounds"]+=1


def six_squares(q,out):
    z=Counter(i*i for i in range(-q,q+1))
    triple=conv(z,conv(z,z));six=conv(triple,triple)
    pair=sum(x*x for x in triple.values())
    assert max(six.values())<=pair<=2000*q**4
    assert sum(six.values())==(2*q+1)**6
    out["six_square_levels"]+=len(six)


def occupation(q,h,out):
    # Deterministic choices of s_i in [q/2,3q/2].
    terms=[];L=q*q
    for j in range(h):
        w=Counter()
        for i in range(h):
            s=q//2+(i*i+3*j*i+7*j+1)%q
            for x in range(q):
                if 0<=s-x<q:w[(2*x-s)**2-s%2]+=1
        n=sum(w.values())
        assert 2*sum(a for v,a in w.items() if 100*v>=L)>=n
        terms.append(w)
    m6=Counter({0:1})
    for w in terms[:6]:m6=conv(m6,w)
    occ=Counter({0:F(1)});lower=Counter({0:1})
    for w in terms[6:]:
        lower=conv(lower,w)
        n=sum(lower.values())
        for k,y in lower.items():occ[k]+=F(y,n)
    c=conv(m6,occ)
    peak=max(m6.values())
    keys=sorted(occ);left=right=0;z=F(0)
    for k in sorted(c):
        while right<len(keys) and keys[right]<=k:
            z+=occ[keys[right]];right+=1
        while left<len(keys) and keys[left]<k-6*L:
            z-=occ[keys[left]];left+=1
        assert c[k]<=peak*z and z<=2*(1+600)+1
        out["occupation_bounds"]+=1
    assert sum(c.values())==(h-5)*sum(m6.values())


def interpolation(out):
    for N in range(8,170):
        M=2*N//3
        for n in range(-(N//2),N-N//2):
            assert 2*max(2*M-abs(n),0)-2*max(M-abs(n),0)==2*M
            assert abs(n)+2*M<2*N
            out["exact_reproductions"]+=1
    for q in range(12,161):
        b=2*q-1
        for x in range(q):
            assert 2*x+1<=b
            if q<=4*x<=3*q:
                assert 12*x>=b and 6*(2*x+1)<=5*b
                out["central_phase_intervals"]+=1
        for d in [4,5,6]:
            freq={sum(u*b**j for j,u in enumerate(v))%b**d
                  for v in product((-1,0,1),repeat=d)}
            assert len(freq)==3**d
            out["separated_sign_choices"]+=len(freq)


def main():
    out=Counter()
    for q in range(2,9):digits(q,out)
    for q in [2,3]:
        for m in range(3):test_vectors(q,2,m,out)
    for q in range(1,19):six_squares(q,out)
    for q in [10,12,17]:occupation(q,12,out)
    interpolation(out)
    print(json.dumps(dict(out),indent=2,sort_keys=True))


if __name__=="__main__":main()

