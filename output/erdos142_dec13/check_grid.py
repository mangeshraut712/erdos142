"""Finite checks for grid.tex. Run with assertions and Python 3.

The random variable u is shared across all observations. Several independent
calculations below would be false for the product of the marginal laws.
The integer checks use normalized densities and include zero atom weights.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod, log, exp

assert __debug__

def normalize(weights):
    return [Q(x,sum(weights)) for x in weights]


def collision(group,v,mask,theta,tests):
    # Centers, shifts, and possible y,z are integers modulo group.
    pts=list(range(group))
    support=[i for i in pts if (mask>>i)&1]
    f=[Q(group,len(support))*int(x in support) for x in pts]
    weights=[p for p,_ in tests]
    extra=[p if double else {0:Q(1)} for p,double in tests]
    sums=[{(u+x)%group for u in v for x in p} for p in weights]
    bounds=[len(s)*max(p.values()) for s,p in zip(sums,weights)]
    # H_i numerically integrates the reflected law, M_i its dual.
    H=[];M=[]
    for p,g in zip(weights,extra):
        H.append([sum(py*pz*f[(r-y-2*z)%group] for y,py in p.items()
                      for z,pz in g.items()) for r in pts])
        M.append([sum(py*pz*H[-1][(a+y+2*z)%group] for y,py in p.items()
                      for z,pz in g.items()) for a in pts])
        assert sum(M[-1])==group
    observations=defaultdict(lambda:[Q(0)]*group)
    for u in v:
        for ys in product(*weights):
            j=tuple((u+y)%group for y in ys)
            observations[j][u]+=Q(1,len(v))*prod(p[y] for y,p in zip(ys,weights))
    assert sum(sum(a) for a in observations.values())==1
    ntests=len(weights)
    # Work with a rare-vector cutoff times the reciprocal support bound.
    count=prod(map(len,sums))
    bad=Q(0)
    hist=[]
    posterior_second=Q(0)
    for obs,probs in observations.items():
        mass=sum(probs)
        law=normalize(probs)
        if mass<Q(1,3*count):
            bad+=mass
        else:
            assert max(law)*len(v)<=3*prod(bounds)
        # Conditional likelihood is computed by Bayes and by a fresh
        # product calculation for each allowed trial u.
        like=[prod(p.get((y-u)%group,0) for p,y in zip(weights,obs)) if u in v
              else 0 for u in pts]
        assert normalize(like)==law
        smooth=[sum(law[u]*f[(a+u)%group] for u in v) for a in pts]
        posterior_second+=mass*sum(b*b for b in smooth)/group
        hist.append((obs,mass,smooth))
    assert bad<=Q(1,3)
    low=[Q(0)]*ntests
    prob=weighted=direct=weighted_direct=Q(0)
    for obs,mass,smooth in hist:
        for zs in product(*extra):
            d=mass*prod(p[z] for p,z in zip(extra,zs))/group
            for a in pts:
                passed=[H[i][(a+obs[i]+2*zs[i])%group]>=theta for i in range(ntests)]
                if all(passed):
                    prob+=d
                    weighted+=d*smooth[a]
                for i,yes in enumerate(passed):
                    if not yes:low[i]+=d*smooth[a]
    for x in pts:
        chance=Q(1)
        for i,(p,g) in enumerate(zip(weights,extra)):
            test=sum(py*pz for y,py in p.items() for z,pz in g.items()
                       if H[i][(x+y+2*z)%group]>=theta)
            assert test*theta<=M[i][x]
            chance*=test
        direct+=chance/group
        weighted_direct+=chance*f[x]/group
    assert (prob,weighted)==(direct,weighted_direct)
    assert all(cost<=theta for cost in low)
    assert weighted>=1-sum(low)
    assert weighted**2<=posterior_second*prob
    return len(hist),int(bad>0),int(weighted>prob),int(prob!=1)


def run_posterior():
    totals=[0]*5
    for n in (5,7,11):
        # The actual proof has |V+U|<=2|V|. This test uses the exact
        # support sizes, also exercising nonuniformity and collisions.
        p={0:Q(1,2),1:Q(1,3),n-1:Q(1,6)}
        q={1:Q(2,3),n-1:Q(1,3)}
        conds=[(),((p,False),),((p,True),),((p,True),(q,False)),((q,False),(q,True),(p,False))]
        for tests in conds:
            for mask in (1,5,13,(1<<(n-1))+3,(1<<n)-3):
                for theta in (Q(1,5),Q(4,5)):
                    x=collision(n,[0,1,n-1],mask,theta,tests)
                    totals=[a+b for a,b in zip(totals,(1,*x))]
    assert min(totals)>0
    return totals


def progression_points():
    patterns=views=checks=0
    for q,d,n in ((3,2,7),(5,2,11),(3,3,17),(7,2,19)):
        grid=list(product(range(q),repeat=d))
        pi=[]
        for a in grid:
            for b in grid:
                if a>=b:continue
                c=tuple(2*y-x for x,y in zip(a,b))
                if min(c)<0 or max(c)>=q:continue
                k=next(i for i in range(d) if a[i]!=b[i])
                pi.append((a,b,c,k))
        # Number of ordered endpoint pairs of equal parity less diagonal.
        assert 2*len(pi)==(((q+1)//2)**2+(q//2)**2)**d-q**d
        patterns+=len(pi)
        for case in range(9):
            t=[(3*i*i+17*i*case+5*case+7)%n for i in range(len(pi))]
            image={x:(13*case+sum((x[k]-a[k])*z for (a,b,c,k),z in zip(pi,t)))%n
                     for x in grid}
            for i,(a,b,c,k) in enumerate(pi):
                inc=b[k]-a[k]
                assert inc>0 and gcd(n,2*inc)==1
                law=[0]*n
                for v in range(n):
                    x,y,z=[(image[u]+(v-t[i])*(u[k]-a[k]))%n for u in (a,b,c)]
                    assert x==image[a] and (x+z-2*y)%n==0
                    law[(y-x)%n]+=1
                    checks+=1
                assert set(law)=={1}
                views+=1
    return patterns,views,checks


if __name__=='__main__':
    print('Posterior models, observations, trims, changed weights, nontrivial events',
          run_posterior())
    print('Grid progressions, conditional laws, step identities',progression_points())


def box_count():
    # Verify sizes from the CRT model, and the shell bound.
    totals=[0]*3
    for q,mods in ((3,[31,37]),(5,[53,59]),(7,[73,79]),(3,[31,37,41])):
        v=prod(mods)
        idx=lambda x,r: ((x+r//2)%r)-r//2
        box=[tuple(idx(x,r) for r in mods) for x in range(v)
             if all(abs(idx(x,r))*2<=q for r in mods)]
        assert len(set(box))==len(box)==q**len(mods)
        for x in box:
            for y in box:
                assert x==y or any(a!=b for a,b in zip(x,y))
                z=tuple(idx(2*b-a,r) for a,b,r in zip(x,y,mods))
                if z in box:
                    assert all(a+c==2*b for a,b,c in zip(x,y,z))
                    totals[0]+=1
    for q in (3,19,101,501,2501,100001,10**8+1):
        for r in (1,2,3,12,33,79,200):
            for t in (1,2,3,7,50,10**10):
                den=100*r*t
                sides=[1+2*((den+k)*q//(2*den)) for k in (-1,1)]
                assert t*(sides[1]**r-sides[0]**r)<=q**r
                if q<den:assert sides==[q,q]
                else:
                    assert (den-2)*q<=sides[0]*den and sides[1]*den<=(den+2)*q
                    totals[1]+=1
                totals[2]+=1
    return totals


def product_test():
    def terms(t):
        t=max(1,t)
        while t>1:
            yield t
            t=max(1,log(t))
    def calc(t,c):
        seq=list(terms(t))+[1]
        return prod(max(1,c*seq[i]/seq[i+1]) for i in range(0,len(seq)-1,2))
    count=0
    for j in range(-50,301):
        t=10.0**j
        for b in (0.5,1/3,0.01,1.0,0.93):
            y,x=max(1,t*b),max(1,t)
            delta=[]
            while x>1:
                delta.append(log(x)-log(y))
                x,y=max(1,log(x)),max(1,log(y))
            assert sum(delta[::2])<=-2*log(b)+1e-10
            assert all(z<=x/exp(1)+1e-12 for x,z in zip(delta,delta[2:]))
            for c in (1e-4,0.04,0.17,0.9):
                assert calc(t*b,c)>=b*b*calc(t,c)-1e-12
                h=max(1,log(t))
                rec=max(1,c*max(1,t)/h)*calc(max(1,log(h)),c)
                assert abs(rec/calc(t,c)-1)<1e-10
                count+=1
    return count


def schedule():
    # Domination with m^204 still costs at most L^1.9 as m=L^o(1).
    assert 204-200>Q(2,50)
    assert Q(2,50)-6<-4
    assert -Q(20,50)-2>-4
    assert -47<-12
    assert Q(1,50)-50<-24-4
    assert 2-12+5<-Q(2,50)
    assert 5*5<30
    # If m <= L^(1/1e7), all budget and tolerance powers have slack.
    z=Q(1,10**7)
    assert 206*z+Q(9,5)<Q(19,10)
    assert 200*z<Q(1,3) and 50*z<Q(1,8)
    assert 28*z<Q(1,10**4) and 2*z+z<1
    # Compare scales of the groups using log_L units and d<=L.
    B,W,C,V,U=60,120,180,240,300
    lam=35
    assert B>lam+1 and W-1>B+lam+2
    assert C-1>W+lam+2 and V>C+lam and U>V+lam
    # Operators on the two stability energies are normalized by 1/2.
    for a in range(7):
        for b in range(7):
            c=Q(a+b,2)
            assert max(a,b)<=2*c
    return True


if __name__=='__main__':
    print('CRT progressions, nonzero tolerances, shells',box_count())
    print('Product recurrences and logarithm bounds',product_test())
    print('Asymptotic power margins',schedule())
