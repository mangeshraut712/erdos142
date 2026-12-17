"""Exact finite checks for component selection, carries and product restrictions."""
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as F
from math import gcd,comb,prod
from random import Random
import json


def windows(result):
    for q in [53,79,103,127]:
        b=2*q-1;m=q//10
        for l in range(2,9):
            if gcd(l,b)>1:continue
            for i in range(1,l):
                g=gcd(l,i);L=l//g;I=i//g
                ww=list(range(-(m//4),1+m//4))
                for t in range(b):
                    u=(t*pow(g,-1,b))%b
                    j=min(range(-1,L+2),key=lambda j:abs(u+j*b-L*q))
                    assert abs(u+j*b-L*q)*2<=b
                    choices=0
                    for w,v in product(ww,repeat=2):
                        if (u+b*j-I*(w+v))%L:continue
                        s=(u+b*j-I*(w+v))//L
                        assert (l*s+i*(w+v))%b==t and abs(s-q)*5<=3*q
                        start=max(0,-w,s-(q-1),s+v-(q-1))
                        stop=min(q-1,q-1-w,s,s+v)
                        assert stop-start+1>=q//5
                        choices+=1
                        r=(q//5)//3
                        B=lambda x:l*(x*x+(s-x)**2)+2*i*(w*x+v*(s-x))+i*(w*w+v*v)
                        assert B(start)+B(start+2*r)-2*B(start+r)==4*l*r*r
                        result['smooth_intervals']+=1
                    if 2*(m//4)+1>=L:assert choices>0
                    result['required_residues']+=1


def carries(result):
    for b in [3,5,7,9]:
        # At each residue r take two equiprobable carries 0 and 1+(r mod 2).
        single=[(r+u*b,r,r*r+u) for r in range(b) for u in (0,1+r%2)]
        n=3
        direct=Counter((sum(a[j][0]*b**j for j in range(n))%b**n,
                        sum(x[2] for x in a)) for a in product(single,repeat=n))
        for total in range(b**n):
            seq=Counter({(total,0):1})
            for _ in range(n):
                nxt=Counter()
                for (v,h),w in seq.items():
                    for u,r,f in single:
                        if r==v%b:nxt[((v-u)//b,h+f)]+=w
                seq=nxt
            out=Counter()
            for (v,h),w in seq.items():out[h]+=w
            assert sum(out.values())==2**n
            assert all(direct[total,h]==w for h,w in out.items())
            result['sequential_carry_laws']+=1
            result['carry_atoms']+=len(out)


def chain(result):
    rng=Random(142550)
    for n in range(1,12):
        for _ in range(4):
            gaps=[rng.randrange(3,11) for _ in range(n)]
            sums=Counter()
            for mask in product([0,1],repeat=n):
                sums[sum(w*v for w,v in zip(gaps,mask)),sum(mask)]+=1
            h=rng.randrange(2,16)
            for a in range(sum(gaps)+1):
                sizes=[sum(sums[u,j] for u in range(a,a+h+1)) for j in range(n+1)]
                assert sum(F(sizes[j],comb(n,j)) for j in range(n+1))<=1+h//3
                assert sum(sizes)<=(1+h//3)*comb(n,n//2)
                result['chain_windows']+=1


def truncation(result):
    from check_local_transport import transition
    q=3;b=2*q-1;T=transition(q,1)
    E=[(x,z) for x,z in product(range(q),repeat=2) if T[x][z]]
    TT=lambda e:F(T[e[0]][e[1]],4)
    P=lambda e:TT(e)/q
    Q=lambda e,f:P(e)*P(f)
    Q1=lambda e,f:Q(e,f)*F(int(e[0]==f[0]),7)
    Q0=lambda e,f:Q(e,f)-Q1(e,f)
    r0=Counter();r1=Counter();B1=Counter()
    for e,f in product(E,repeat=2):
        key=(e[1]-e[0],f[1]-f[0])
        s=(sum(e)+sum(f))%b
        r0[key,s]+=Q0(e,f)/TT(e)/TT(f)
        r1[key,s]+=Q1(e,f)/TT(e)/TT(f)
        B1[key]+=Q1(e,f)/TT(e)/TT(f)
    a,c,z=max(r0.values()),max(r1.values()),max(B1.values())
    d=2
    states=list(product(E,repeat=d))
    payload=lambda e:sum(b**j*sum(v) for j,v in enumerate(e))
    height=lambda e:sum(x*x+u*u for x,u in e)
    shift=lambda e:tuple(y-x for x,y in e)
    transition_weight=lambda e:prod(TT(v) for v in e)
    lower=Counter();upper=Counter();discard=Counter();mean=Counter();moment=Counter()
    for e,f in product(states,repeat=2):
        key=(shift(e),shift(f))
        s=(payload(e)+payload(f))%(b**d)
        h=height(e)+height(f)
        Z=transition_weight(e)*transition_weight(f)
        full=prod(Q(x,y) for x,y in zip(e,f))/Z
        drop=prod(Q1(x,y) for x,y in zip(e,f))/Z
        kept=sum(prod((Q1 if t[j] else Q0)(e[j],f[j]) for j in range(d))
                 for t in [(0,0),(0,1),(1,0)])/Z
        assert full==kept+drop and full==F(1,q**(2*d))
        lower[e,f]=kept
        upper[key,s]+=kept
        discard[key]+=drop
        mean[s,h]+=kept*Z
        moment[s,h]+=prod(Q(x,y) for x,y in zip(e,f))
        result['retained_expansions']+=1
    assert max(upper.values())<=a*a+2*a*c
    assert max(discard.values())<=z*z
    assert all(mean[key]<=moment[key] for key in mean)
    result['fixed_increment_caps']+=len(upper)
    result['tilted_means']+=len(mean)
    rng=Random(142535)
    for _ in range(60):
        chosen=rng.sample(states,rng.randrange(len(states)+1))
        J=len({shift(e) for e in chosen})
        assert sum(lower[x,y] for x,y in product(chosen,repeat=2))>=F(len(chosen)**2,q**(2*d))-J*J*z*z
        result['truncated_lower_bounds']+=1


def main():
    result=Counter()
    windows(result);carries(result);chain(result);truncation(result)
    print(json.dumps(dict(result),sort_keys=True,indent=2))


if __name__=='__main__':main()

