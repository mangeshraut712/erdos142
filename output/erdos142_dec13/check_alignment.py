"""Finite and symbolic consistency checks for alignment.tex.

These checks exercise reductions, including singular weights, small filters,
multiple rounds of pruning, and translations of a nonuniform distribution.
They are independent of the asymptotic bounds.
"""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from math import log, prod

assert __debug__

def normalize(a):
    m=sum(a)
    return [Q(v,m) for v in a]


def marginal(r):
    return [sum(a) for a in r],[sum(a) for a in zip(*r)]


def transpose(r):
    return list(map(list,zip(*r)))


def trim(edge,p,c,frac,k):
    # Every iteration deletes at most one row or column. This deliberately
    # exercises cascading deletions. A new marginal may have zero atoms.
    def check(a,p,c,rho):
        assert all(0<=w<=rho*p[i]*c[j] for i,row in enumerate(a) for j,w in enumerate(row))
    a=[list(row) for row in edge]
    check(a,p,c,k)
    charges=[]
    while True:
        v,w=marginal(a)
        if any(0<v[i]<p[i]*frac for i in range(len(p))):
            i=next(i for i in range(len(p)) if 0<v[i]<p[i]*frac)
            charges.append(v[i])
            a[i]=[0]*len(c)
        elif any(0<w[j]<c[j]*frac for j in range(len(c))):
            j=next(j for j in range(len(c)) if 0<w[j]<c[j]*frac)
            charges.append(w[j])
            for row in a:
                row[j]=0
        else:
            break
    mass=sum(v)
    assert mass>0 and 1-sum(charges)==mass>=1-2*frac
    b=[[Q(u,mass) for u in row] for row in a]
    x,y=marginal(b)
    assert sum(x)==sum(y)==1
    check(b,x,y,k/frac**2)
    return b,len(charges)


def peel_and_move():
    cnt=cuts=chains=lost=0
    p0=normalize([1,12,73])
    c0=normalize([225,27,2])
    frac=Q(1,4)
    for mask in range(1,2**9):
        a=[[x*y*((mask>>(3*i+j))&1) for j,y in enumerate(c0)] for i,x in enumerate(p0)]
        mass=sum(marginal(a)[0])
        k=1/mass
        a,events=trim([[w/mass for w in row] for row in a],p0,c0,frac,k)
        k/=frac**2
        cuts+=events
        chains+=int(events>1)
        for step in range(7):
            p,c=marginal(a)
            alt=normalize([x*(101 if i==step%3 else 1) for i,x in enumerate(p)])
            t=[[u*alt[i]/p[i] if p[i] else Q(0) for u in row] for i,row in enumerate(a)]
            joint,events=trim(t,alt,c,frac,k)
            u,v=marginal(joint)
            assert all(w*(1-2*frac)<=z for w,z in zip(u,alt))
            assert all(w*(1-2*frac)<=k*z for w,z in zip(v,c))
            assert all(x==0 or a[i][j]>0 for i,row in enumerate(joint) for j,x in enumerate(row))
            lost+=sum(Q(p[i])>0 and w==0 for i,w in enumerate(u))
            k/=frac**2
            cuts+=events
            chains+=int(events>1)
            a=transpose(joint)
            cnt+=1
    assert cuts>0 and chains>0 and lost>0
    return cnt,cuts,chains,lost


def maximizer():
    # A two-label simplex. The support deletion derivative is checked
    # using an exhaustive grid and a continuous upper bound at its endpoints.
    tests=0
    for h in [1,2,8,100]:
        for x0 in [Q(1,5),Q(1,2),Q(2,3)]:
            for f,g in [((1,3),(2,2)), ((4,0),(0,2)), ((5,3),(5,3)),
                        ((2,5),(1,4)),((0,1),(3,2))]:
                def field(x):
                    return [x*u+(1-x)*v for u,v in zip(f,g)]
                def dot(y,z):
                    return 2*y[0]*z[0]+5*y[1]*z[1]
                def merit(x):
                    u=field(x)
                    return log(float(dot(u,u)))-log(float(max(x/x0,(1-x)/(1-x0))))/h
                # On each interval with affine cost ratio r, the score
                # increases with ||v||^2/r^(1/h). A convex quadratic
                # divided by a positive concave function has no strict
                # interior maximum where the numerator is nonnegative.
                best=max((Q(0),x0,Q(1)),key=merit)
                v=field(best)
                den=dot(v,v)
                for p,y in [(best,f),(1-best,g)]:
                    if p:
                        assert 2*h*dot(y,v)>=(2*h-1)*den
                for i in range(31):
                    x=Q(i,30)
                    assert merit(x)<=merit(best)+1e-13
                    if best in [0,1] and x!=best: continue
                    k=max(x/best if best else 0,(1-x)/(1-best) if best!=1 else 0)
                    u=[y-z for y,z in zip(field(x),v)]
                    assert float(dot(u,u)/den)<=float(k)**(1/h)-1+1/h+1e-12
                    tests+=1
    return tests


def gram():
    n=5
    pts=list(range(n))
    laws=[normalize(x) for x in [[1,3,0,1,8],[2,4,5,3,0],[4,4,4,4,4]]]
    fields=negatives=orders=0
    for p,c in product(laws,repeat=2):
        for sets in [({0,2},{0,4}),({0,3},{0,2,3}),({1},{1,3})]:
            f=[[Q(int((x+y)%n in sets[0])) for x in pts] for y in pts]
            g=[[Q(int((x+z)%n in sets[1])) for x in pts] for z in pts]
            def avg(w,r):
                return sum(a*b for a,b in zip(w,r))
            def arr(q,w):
                return [avg(q,r) for r in zip(*w)]
            a,b=arr(p,f),arr(c,g)
            tot=sum(x*x*y*y for x,y in zip(a,b))
            assert tot
            v=[[(z-x)*y for x,y,z in zip(a,b,line)] for line in f]
            w=[[(z-y)*x for x,y,z in zip(a,b,line)] for line in g]
            def kernel(a,b):
                return [[avg(x,z)/tot for z in b] for x in a]
            h,k,mixed=kernel(v,v),kernel(w,w),kernel(v,w)
            negatives+=sum(r<0 for row in h for r in row)
            for i,j in product(pts,repeat=2):
                fy=sum(x*y*y*z for x,y,z in zip(a,b,f[i]))/tot
                gz=sum(x*x*y*z for x,y,z in zip(a,b,g[j]))/tot
                both=sum(x*y*r*s for x,y,r,s in zip(a,b,f[i],g[j]))/tot
                assert mixed[i][j]==both-fy-gz+1
                fz=sum(x*y*y*z for x,y,z in zip(a,b,f[j]))/tot
                assert h[i][j]+fy+fz-1==sum(x*x*y*z for x,y,z in zip(b,f[i],f[j]))/tot
                fields+=1
            for r in range(1,11):
                def mom(mat,p,c):
                    return sum(p[i]*c[j]*mat[i][j]**r for i,j in product(pts,repeat=2))
                aa,bb=mom(h,p,p),mom(k,c,c)
                assert min(aa,bb)>=0 and mom(mixed,p,c)**2<=aa*bb
                orders+=1
    assert negatives
    return fields,orders,negatives

def line_test():
    # Unfold the zero-coefficient construction for nonuniform laws.
    # All labels other than t_j are fixed. A step through the base must
    # have the law of a translate of b*t_j, including when b>1.
    steps=mass_tests=neg=0
    for n,m,weights in [(7,3,[1,0,2,0,0,2,0]),(11,5,[1,0,4]+[0]*7+[2]),
                        (13,6,[3,1,2]+[0]*10)]:
        q=normalize(weights)
        support=[x for x in range(n) if q[x]]
        def draw(w,h):
            return (w[0]+sum((h-i)*w[i] for i in range(1,m+1)))%n
        for j in range(1,m-1):
            for b in range(1,(m-j)//2+1):
                for fixed in product(support,repeat=m):
                    w=list(fixed)
                    w.insert(j,0)
                    base=draw(w,j)
                    rem=sum(w[1:])
                    predicted=defaultdict(Q)
                    seen=defaultdict(Q)
                    alt=set()
                    for u in support:
                        w[j]=u
                        h=b*(rem+u)%n
                        predicted[h]+=q[u]
                        assert draw(w,j)==base
                        assert draw(w,j+2*b)==(base+2*h)%n
                        seen[(draw(w,j+b)-base)%n]+=q[u]
                        alt.add(draw(w,j+b))
                        steps+=1
                    assert predicted==seen and sum(predicted.values())==1
                    mass_tests+=1
                    neg+=int(len(alt)>1)
    assert neg==mass_tests
    return steps,mass_tests,neg


def gap_test():
    # Compare the global squared norm with the integral of the local
    # conditional norms. Here a greedy projection or derivative may fail.
    tests=errors=0
    for n,m in [(5,3),(7,4)]:
        p=normalize([1,3,7]+[0]*(n-3))
        inds=range(3)
        for law in ([2,7,1]+[0]*(n-3),[4,0,5]+[0]*(n-3)):
            v=normalize(law)
            for k in [1,2]:
                f=[(x*x+4*x+1)%n for x in range(n)]
                F=[sum(p[y]*f[(x+y)%n] for y in inds) for x in range(n)]
                R=[sum(p[y]*f[(x-y)%n] for y in inds) for x in range(n)]
                e=[a*a+b*b for a,b in zip(F,R)]
                upper=max(e)
                gaps=[Q(0)]*m
                sums=[[Q(0)]*m for _ in range(m)]
                for w in product(inds,repeat=m+1):
                    weight=prod(v[t] for t in w)
                    sites=[k*(w[0]+sum((j-i)*w[i] for i in range(1,m+1)))%n for j in range(1,m+1)]
                    for j,x in enumerate(sites):
                        gaps[j]+=weight*(upper-e[x])
                    for idx,j in product(range(m),repeat=2):
                        x=sites[j]
                        base=x-k*(j-idx)*w[idx+1]
                        local=sum(v[u]*e[(base+k*(j-idx)*u)%n] for u in inds)
                        sums[idx][j]+=weight*(upper-local)
                        errors+=int(local!=e[x])
                assert all(val==gaps[j] and 0<=val<=sum(gaps) for row in sums
                           for j,val in enumerate(row))
                tests+=m*m
    assert errors
    return tests,errors

def fields_test():
    tested=ap=unfold=0
    for n in [5,7,9]:
        def average(op):
            return sum(op(i) for i in range(n))/Q(n)
        pts=range(n)
        pairs=list(product(pts,repeat=2))
        for raw in [[(x+1)%4 for x in pts],[int(x in [0,1,3]) for x in pts]]:
            p=normalize(raw)
            r=[sum(p[y]*p[(y+x)%n] for y in pts) for x in pts]
            assert sum(r)==1 and r==[r[-i] for i in pts]
            def mix(x,prob,fn,step=1):
                return sum(prob[i]*fn[(x+i*step)%n] for i in pts)
            for mask in range(1,2**n):
                support={x for x in pts if mask>>x & 1}
                tab=[int(i in support) for i in pts]
                phi=[mix(x,r,tab) for x in pts]
                q=[mix(x,r,phi,2) for x in pts]
                assert q==[sum(r[y]*r[z]*tab[(t+2*z-y)%n] for y,z in pairs) for t in pts]
                assert average(lambda t:q[t]*phi[t])==average(lambda t:mix(t,p,phi,2)**2)
                assert average(lambda t:q[t]*phi[t])>=Q(len(support),n)**2
                tested+=1
                if any((x+d)%n in support and (x+2*d)%n in support
                       for x in support for d in range(1,n)): continue
                for t in pts:
                    for y,z in pairs:
                        if (t+2*z-y)%n not in support:continue
                        for h in pts:
                            assert not (tab[(t+h+z)%n] and tab[(t+2*h+y)%n]) or (h+y-z)%n==0
                            ap+=1
        # Weighted disintegration over the pair (u,v) of hidden labels.
        for case in range(1,11):
            joint=normalize([((i+case)*(j+2)+i)%7 for i,j in pairs])
            # Use uniform independent rare-event budget as the baseline here.
            u0=Q(1,n)
            d=max(joint)*n*n
            for scale in [1,2,3,7,10,100]:
                rare=Q(0)
                for j in pts:
                    c=sum(joint[i*n+j] for i in pts)
                    if c*n<Q(1,scale):rare+=c
                    elif c:
                        assert max(joint[i*n+j]*n/c for i in pts)<=d*scale
                    unfold+=1
                assert rare<=Q(1,scale) and u0*n==1
    return tested,ap,unfold


def derivative_pruning():
    # The retained probability is controlled by the deletion margin,
    # even when most derivatives are barely below the threshold.
    ntests=wrong=0
    for weights in ([1,1,1],[1,2,9],[1,5,30],[1,4,15],[10,10,1]):
        p=normalize(weights)
        for v in product(range(5),repeat=6):
            points=list(zip(v[:3],v[3:]))
            a,b=[sum(t*w for t,w in zip(x,p)) for x in zip(*points)]
            e=a*a+b*b
            u=[a*x+b*y for x,y in points]
            assert sum(t*w for t,w in zip(u,p))==e
            for r in (Q(1,10),Q(1,2),Q(1)):
                good=[i for i in range(3) if u[i]>=e-r]
                s=sum(p[i] for i in good)
                if s==1:continue
                cap=32
                assert s>=r/(cap+r)
                wrong+=int(s<e/cap)
                xx,yy=[sum(p[i]*x[i] for i in good)/s for x in zip(*points)]
                assert a*xx+b*yy>e+(1-s)*r/s
                assert xx*xx+yy*yy-e>2*(1-s)*r/s
                ntests+=1
    # A stronger estimate used in a preliminary derivation fails.
    assert wrong>0
    return ntests,wrong


def growth():
    # Evaluate W(exp(t)) from the first logarithm. This avoids direct
    # evaluation of nested exponentials even at very large arguments.
    def product_from_log(t):
        v,expo=1.0,0.25
        while t>1:
            other=max(1.0,log(t))
            v*=(t/other)**expo
            t=max(1.0,log(other))
            expo/=4
        return v
    count=0
    for z in range(-5,301):
        t=10.0**z
        for b in (1.0,0.75,0.375,0.05,1/20000):
            y=max(1.0,b*t)
            x=max(1.0,t)
            assert product_from_log(y)>=b**(1/3)*product_from_log(x)-1e-13
            u,v=x,y
            while u>1:
                assert v+1e-10>=b*u and v<=u
                u,v=max(1,log(u)),max(1,log(v))
            other=max(1.0,log(x))
            xn=max(1.0,log(other))
            check=product_from_log(x)**4
            assert abs(check/((x/other)*product_from_log(xn))-1)<1e-12
            count+=1
    # Power margins for the auxiliary construction as functions of m.
    # Use K<=m^(1/50); negative powers on the right mean decay.
    assert 82-80>Q(2,50)
    assert 1-80+60<-4 and Q(2,50)-6<-4
    assert -Q(20,50)-2>-4
    assert -12<-Q(12,50)
    assert Q(1,50)-15<-Q(24,50)-4
    assert 82+2<10000
    return count


def numerical():
    assert Q(998,1000)**17*4>Q(108,100)**17
    assert Q(1,20)/(1+Q(1,20))-Q(1,1000)>Q(4,100)
    # Parameter budgets. All powers are integers at L=10^(10000*m).
    trials=0
    for m in [1,3,9,20]:
        k=10000*m
        # k log(10) is between 2k and 3k. Compare exponents directly.
        ls=3*k
        assert 1+3*(3+ls)+10<10**(k//10)
        assert 2*(ls+4)<(10**(k//2))//2
        assert 2*10**(k*17//10)+1<10**(k*18//10)
        assert 10**(k*33//20)+100+3*(ls+2)<10**(k*17//10)
        assert 3*10**(k*19//10)<10**(2*k)
        assert 3*m<k//10 and 4*m<3*k//1000
        # Relative coefficient of log L in the price deduction.
        assert Q(3,10**10)<Q(4,10000)
        trials+=1
    return trials


if __name__=='__main__':
    print('Alternating changes, cuts, cascades, lost rows',peel_and_move())
    print('Score maximizers and tilts',maximizer())
    print('Mixed and Gram checks, negative entries',gram())
    print('Index identities, step laws, alternative dependencies',line_test())
    print('Conditioned gap identities, strict differences',gap_test())
    print('Difference distributions, AP sites, conditional labels',fields_test())
    print('Derivative prunings, failures of stronger shortcut',derivative_pruning())
    print('Nested logarithm comparisons',growth())
    print('Large parameter schedules',numerical())
