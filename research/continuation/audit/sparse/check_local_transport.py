"""Finite exact tests of the projected-sum correction and reflected transition."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random
import json


def conv(a,c):
    b=len(a)
    return [sum(a[j]*c[(s-j)%b] for j in range(b)) for s in range(b)]


def correction(b,E,result):
    u=[F(1,b)]*b
    def cov(a): return sum(x*x for x in a)-sum(a)**2/F(len(a))
    f=[F((s%5)-2,2*b) for s in range(b)]
    mean=sum(f)/b
    f=[x-mean for x in f]
    rng=Random(142+b)
    H=[]
    for s in range(b):
        support=[x for x in E if (s-x)%b in E]
        h=[F(int(x in support),len(support)) for x in range(b)]
        angles=[rng.randrange(-10,11) for _ in range(b)]
        shifted=[angles[x]+angles[(s-x)%b] for x in support]
        v=sum(h[x]*angles[x]*(angles[x]+angles[(s-x)%b]) for x in range(b))
        v-=2*sum(h[x]*angles[x] for x in range(b))**2
        assert v==cov(shifted)/(2*len(support)) and v>=0
        n=len(support)
        table=[[n*int(x in support)*(int(x==y)+int((x+y)%b==s))-2*int(x in support and y in support)
                for y in range(b)] for x in range(b)]
        assert all(sum(row)==0 for row in table)
        push=[F(sum(table[x][(t-x)%b] for x in range(b)),n**2) for t in range(b)]
        err=[push[t]-int(s==t)+u[t] for t in range(b)]
        hh=conv(h,h)
        assert err==[h[(t*pow(2,-1,b))%b]-2*hh[t]+u[t] for t in range(b)]
        assert sum(err)==0
        assert max(err)*b<=F(8*(b-len(E)),b)
        result['correction_matrix_identities']+=1
        H.append((push,err))
    r=-min(f)*b
    for j in range(6):
        weights=[x+r/b for x in f]
        assert min(weights)>=0 and sum(weights)==r
        new=[f[t]-sum(weights[s]*H[s][0][t] for s in range(b)) for t in range(b)]
        assert new==[-sum(weights[s]*H[s][1][t] for s in range(b)) for t in range(b)]
        assert sum(new)==0 and -min(new)*b<=r*F(8*(b-len(E)),b)
        result['residual_contractions']+=1
        f=new;r=-min(f)*b


def transition(q,m):
    # Integer masses. Each row sums to (m+1)^2.
    pi=lambda t:max(0,m+1-abs(t))
    T=[[pi(z-x)+pi(-1-z-x)+pi(2*q-1-z-x) for z in range(q)] for x in range(q)]
    assert all(sum(row)==(m+1)**2 for row in T)
    assert all(pi(z-x)<=T[x][z]<=2*pi(z-x) and T[x][z]==T[z][x]
               for x,z in product(range(q),repeat=2))
    assert all(T[x][z]==pi(z-x) for x in range(m,q-m) for z in range(q))
    for x in range(q):
        row=Counter()
        for i,j in product(range(m+1),repeat=2):
            u=(x+i-j)%(2*q)
            row[min(u,2*q-1-u)]+=1
        assert all(T[x][z]==row[z] for z in range(q))
    return T


def full(q,m,L,I,gamma,result):
    b=2*q-1
    if gcd(b,L)>1 or gcd(L,I)>1:return
    T=transition(q,m)
    pi=(m+1)**2
    states=[(x,z) for x,z in product(range(q),repeat=2) if T[x][z]]
    p=lambda a:(L*a[0]+I*(a[1]-a[0]))%b
    proj={a:p(a) for a in states}
    P={(x,z):F(T[x][z],q*pi) for x,z in states}
    U=Counter();mass=Counter()
    for a,c in product(states,repeat=2):
        x,z=a;y,t=c
        if m<=min(x,y) and max(x,y)<q-m and abs(x-y)<=1:
            val=(1-gamma)*F((1+int(x==y))*T[x][z]*T[y][t],4*q*pi**2)
            U[(proj[a]+proj[c])%b]+=val
            mass[a]+=val
    assert max(U.values())<=(1-gamma)/b
    R=1-sum(U.values())
    nu=[0]*b
    for a in states:
        assert 0<=(P[a]-mass[a]) and (P[a]-mass[a])>=gamma*P[a]
        nu[proj[a]]+=(P[a]-mass[a])/R
    assert sum(nu)==1 and R>=gamma
    result['reflected_mass_tests']+=len(states)
    # L even gives g_0=0. L odd supports an exact discrete phase test when all fibers are large.
    if L%2:g=[F(1 if (4*s+b)%(4*b)<2*b else -1,L*b) for s in range(b)]
    else:g=[F(0)]*b
    mean=sum(g)/b;g=[x-mean for x in g]
    if min(nu)<=0 or any(abs(g[s])>F(3,4)*nu[s] for s in range(b)):return
    defect=[F(1,b)-U[s]-R*(x+y) for s,(x,y) in enumerate(zip(conv(nu,nu),conv(g,g)))]
    assert sum(defect)==0
    # On E=group the correction is exact in a single step.
    d=-min(defect)*b
    alpha=[x+d/b for x in defect]
    assert sum(alpha)==d and min(alpha)>=0
    broad=[[R*(nu[s]*nu[t]+g[s]*g[t])-2*d/b**2 for t in range(b)] for s in range(b)]
    if min(map(min,broad))<0:return
    corrected=[[broad[s][t]+F(int(s==t),b)*d+alpha[(s+t)%b]/b
                 for t in range(b)] for s in range(b)]
    assert all(sum(row)==R*nu[s] for s,row in enumerate(corrected))
    assert all(sum(corrected[x][(s-x)%b] for x in range(b))+U[s]==F(1,b) for s in range(b))
    result['full_exact_couplings']+=1
    result['odd_full_exact_couplings']+=L%2
    result['even_full_exact_couplings']+=1-L%2
    result['uniform_projection_sums']+=b


def main():
    result=Counter()
    for b in [7,11,19,35,51]:
        correction(b,set(range(b)),result)
        if b>=11:correction(b,set(range(1,b)),result)
        if b>=19:correction(b,set(range(1,b-1)),result)
    for q,m in [(7,1),(11,1),(13,2),(19,2)]:
        for L in [2,3,4,5]:
            for I in range(1,L):
                for gamma in [F(1,2),F(3,4)]:full(q,m,L,I,gamma,result)
    assert result['full_exact_couplings']>0
    print(json.dumps(dict(result),sort_keys=True,indent=2))


if __name__=='__main__':main()

