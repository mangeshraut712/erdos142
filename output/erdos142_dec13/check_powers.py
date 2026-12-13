"""Small exact examples and parameter checks for powers.tex.
Runs together with check_grid.py, check_alignment.py, check_concentration.py.
The finite models probe the reductions, not the full asymptotic claim.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd, log, prod
assert __debug__


def linear_coeff(v):
    # Extend a nonzero integer row to a Bezout expression, then reduce.
    m=next(i for i,x in enumerate(v) if x)
    if v[m]<0:v=tuple(-x for x in v)
    r=len(v)
    c=[0]*r
    g=0
    for i,x in enumerate(v):
        a,b,aa,bb,t,u=1,0,0,1,g,x
        while u:
            p=t//u
            (a,b,aa,bb,t,u)=(aa,bb,a-p*aa,b-p*bb,u,t-p*u)
        sign=-1 if t<0 else 1
        c=[sign*a*z for z in c]
        c[i]+=sign*b
        g=sign*t
    assert sum(y*z for y,z in zip(v,c))==g==gcd(*v)
    for i in range(r):
        if i!=m:
            h,c[i]=divmod(c[i],v[m])
            c[m]+=h*v[i]
    assert sum(y*z for y,z in zip(v,c))==g
    return v,g,c


def direction_check():
    totals=raw=excluded=retained=cases=0
    for n,r in ((9,2),(13,3),(6,4),(4,5)):
        # Use the full integer powers of all primes up to 3.
        def power(p):
            v=1
            while v*p<=n:v*=p
            return v
        d=2*power(2)*power(3)
        for v in product(range(1-n,n),repeat=r):
            if not any(v):continue
            w,g,c=linear_coeff(v)
            assert sum(map(abs,c))<=3*r*n
            assert max(map(abs,c))<=1+(r-1)*n
            totals+=1
            gp=g
            for p in (2,3):
                while gp%p==0:gp//=p
            assert (d%(2*g)==0)==(gp==1)
            if gp>1:excluded+=1
            else:retained+=1
    for s,r,limit in ((5,2,2),(9,2,3),(5,3,2),(7,2,5)):
        I=list(product(range(s),repeat=r))
        grid=set(I)
        triples=[(x,y,tuple(2*b-a for a,b in zip(x,y))) for x in I for y in I if x<y]
        triples=[t for t in triples if t[2] in grid]
        for t in triples:
            a,b,_=t
            v,g,c=linear_coeff([y-x for x,y in zip(a,b)])
            left=g
            for p in range(2,limit+1):
                while left%p==0:left//=p
            if left!=1:continue
            f={u:sum((x-y)*z for x,y,z in zip(u,a,c)) for u in I}
            assert [f[u] for u in t]==[0,g,2*g]
            assert max(map(abs,f.values()))<=3*r*s*s
            raw+=1
            for x,y,z in triples:
                assert f[x]+f[z]==2*f[y]
                cases+=1
    return totals,retained,excluded,raw,cases


def rank(rows,p=None):
    a=[[Q(t) if p is None else t%p for t in u] for u in rows]
    i=0
    for col in range(len(a[0]) if a else 0):
        j=next((j for j in range(i,len(a)) if a[j][col]),None)
        if j is None:continue
        a[i],a[j]=a[j],a[i]
        inv=1/a[i][col] if p is None else pow(a[i][col],-1,p)
        base=[v*inv for v in a[i]]
        for m in range(i+1,len(a)):
            x=a[m][col]
            if not x:continue
            a[m]=[b-x*v for b,v in zip(a[m],base)]
            if p is not None:a[m]=[v%p for v in a[m]]
        i+=1
    return i


def lifted():
    # An artificial family of short rational relations exactly realized
    # by integer lifts. The last two use denominators 2 and 3.
    checked=recovered=detected=0
    for a in (2,3,4,5,7):
        for b in (1,2,5):
            # k links 2nd to first and 3rd to preceding entries.
            rows=[]
            for x,y,z in product(range(-7,8), repeat=3):
                u=x+b*y-z
                if u%a:continue
                t=u//a
                if (t+z)%2:continue
                v=(t+z)//2
                if (v-t+x)%3:continue
                w=(v-t+x)//3
                rows.append((x,y,z,t,v,w))
            k=rank(rows)
            assert k==3
            for p in (2,3,5,7,11,13,17):
                projection=[u[:3] for u in rows]
                marked=[u[:4] for u in rows]
                full=rank(rows,p)
                mid=rank(marked,p)
                end=rank(projection,p)
                if mid<full:detected+=1
                if p>3:
                    assert mid==full and end>=full-1
                    if end<full:recovered+=1
                checked+=1
    assert detected and recovered
    # Without saturation, reduction can lose every direction.
    for p in (2,3,5,19,31):
        bad=[(p,0,p),(0,p,p)]
        good=[(1,0,1),(0,1,1)]
        assert rank(bad)==rank(good)==rank(good,p)==2
        assert rank(bad,p)==0
    return checked,recovered,detected


def phase_chain():
    checks=cases=0
    for p in (3,5,7,11,13,17,23,31):
        for den in range(1,p):
            for a in range(2*p+1):
                err=Q(1,100*p*p)
                # Tiny lifted error plus full 1/(10p) remainder budget.
                for drift in (0,-err,err):
                    y=den*(Q(a,p)+drift)
                    if abs(y-round(y))<=Q(1,10*p)+den*err:
                        assert a%p==0
                        cases+=1
                    checks+=1
    return checks,cases


if __name__=='__main__':
    print('Directions, smooth, excluded, base triples, all affine tuples',direction_check())
    print('Lifted ranks, distinguished losses, bad denominator controls',lifted())
    print('Divisibility cases, retained',phase_chain())


def least_repr(x,d):
    return (x+d//2)%d-d//2


def carry():
    # z encodes the initial coordinate before multiplication by A.
    # Vary the translate and check all original steps lying in the box.
    examples=forced=good=bad=0
    for s in (3,7,11):
        for b,A in product((1,2,3),(1,2,3,6,12)):
            d=1+96*s*A*b
            for shift in range(-3*s*A*b,3*s*A*b+1,1+s//2):
                contrib=[(z,least_repr(shift+b*A*z,d)) for z in range(-s,s+1)]
                contrib=[t for t in contrib if abs(t[1])<s]
                if not contrib:continue
                a,c=contrib[0]
                assert all(v-c==b*A*(z-a) for z,v in contrib)
                for p in (2,3,5,7,11):
                    hit=[z for z,v in contrib if v%p==0]
                    x=set(z%p for z in hit)
                    if b*A%p:
                        assert len(x)<=1
                        assert all(t==(a-c*pow(A*b,-1,p))%p for t in x)
                        good+=1
                    elif len(x)>1:bad+=1
                    forced+=len(hit)
                examples+=1
    assert bad
    return examples,forced,good,bad


def lifts():
    # Subset sums of integer representatives give distinct residues.
    # A product torus example with repeated frequencies, a short chain,
    # and a dependent direction tests the factor of two in the strip.
    cases=classes=total=0
    for p in (5,7,11):
        for l in (1,2,3,4):
            vectors=[tuple(int(i==j)*2 for j in range(l))+(i+1,) for i in range(l)]
            shifts=[]
            for bits in product((0,1),repeat=l):
                shifts.append(tuple(sum(b*row[j] for b,row in zip(bits,vectors)) for j in range(l+1)))
            res=lambda u:tuple(x%p for x in u)
            assert len(set(map(res,shifts)))==len(shifts)==2**l
            fiber=[tuple((a+2)*p+i for i in range(l+1)) for a in range(7)]
            assert len(set(map(res,fiber)))==1
            S={tuple(u+v for u,v in zip(x,y)) for y in shifts for x in fiber}
            assert len(S)==len(fiber)*2**l
            classes+=len(shifts)
            total+=len(S)
            cases+=1
    return cases,classes,total


def H(t):
    # Argument t is the first capped logarithm.
    z,r=1.0,0.25
    while t>1:
        v=max(1,log(t))
        z*=(t/v)**r
        t=v
        r/=4
    return z


def recursion():
    count=0
    for k in range(-15,301):
        t=10.0**k
        v=max(1,t); x=max(1,log(v))
        assert H(v)<=v**0.25*(1+1e-11)
        assert abs(H(v)**4/((v/x)*H(x))-1)<1e-10
        for b in (1,0.9,0.4,0.25,1/8,0.00001):
            assert H(b*v)+1e-10>=b**(1/3)*H(v)
            count+=1
    assert Q(99,100)-Q(101,100)*Q(1,4)>Q(72,100)
    assert Q(70,100)-Q(1,100)>=Q(1,2)
    assert Q(99,100)-Q(7,8)>Q(1,10)
    assert Q(1,8)-Q(1,4)<0
    assert Q(1,8)*4<1
    assert Q(1,8)**1==Q(1,2)**3
    return count


if __name__=='__main__':
    print('No-wrap cases, hits, coprime tests, bad multiplier controls',carry())
    print('Shift lists, subset sums, translated points',lifts())
    print('Logarithm comparisons, recursion and rank margins',recursion())
