"""Directed fixed-point and area checks for the coupled-cut optimizer."""
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from itertools import accumulate
from math import factorial
import json


def ceil(a, b):
    return -(-a // b)


def locate(lo, hi, x, y):
    """Enclose roots on an increasing grid, by enclosing knot indices."""
    n = len(lo)-1
    return max(0, bisect_right(hi, x)-1), min(n, bisect_left(lo, y))


def enclosure(a, b, n=4000, rounds=14):
    """A posteriori enclosure of all fixed points for a/1000 <= start <= b/1000."""
    P = 10**14
    a *= P//1000
    b *= P//1000
    L, H = P//2-b, P//2-a
    w = [a+H*i//n for i in range(n+1)]
    W = [b+ceil(L*i,n) for i in range(n+1)]
    low = [0]*n
    high = [46*(P//100)]*n
    sl, sh = [0]*(n+1), [i*P//n for i in range(n+1)]
    for _ in range(rounds):
        # Normalized integrals in units 1/(2nP)
        fl, fh = [0]+list(accumulate(low)), [0]+list(accumulate(high))
        gl = [2*(fl[-1]-t) for t in fl]
        gh = [2*(fh[-1]-t) for t in fh]
        qu = [i*(P//2)+f for i,f in enumerate(fh)]
        ql = [i*(P//2)+f for i,f in enumerate(fl)]
        kl = [i*P-2*f for i,f in enumerate(fh)]
        ku = [i*P-2*f for i,f in enumerate(fl)]
        dl = [n*(P//2)+f-g//2 for f,g in zip(fl,gh)]
        dh = [n*(P//2)+f-g//2 for f,g in zip(fh,gl)]
        minus_lo, minus_hi = [], []
        plus_lo, plus_hi = [], []
        vl, vh = [], []
        G = 2*n*P
        for i in range(n+1):
            u,U = locate(ql,qu,gl[i],gh[i])
            m,M = locate(kl,ku,dl[i]-ceil(b*G,L),dh[i]-a*G//H)
            minus_lo.append(m)
            minus_hi.append(M)
            plus_lo.append(u)
            plus_hi.append(U)
            d,D = dl[i]*L//G, ceil(dh[i]*H,G)
            # z is d plus half the positive excess of the moving left root.
            # If the root may be clamped at the left endpoint, z >= d.
            z = (w[m]+d)//2 if m else d
            Z = ceil(W[M]+D,2) if M else D
            vl.append(max(gl[i]*L//G,w[u]-Z))
            vh.append(max(ceil(gh[i]*H,G),W[U]-z))
        Rl,Rh = plus_lo[::-1],plus_hi[::-1]
        den = [P//2+w[i]+2*vl[i+1] for i in range(n)]
        Den = [P//2+W[i+1]+2*vh[i] for i in range(n)]
        low = [min(46*(P//100),L*(n-i-1)*P//(n*d)) for i,d in enumerate(Den)]
        high = [min(46*(P//100),ceil(H*(n-i)*P,n*d)) for i,d in enumerate(den)]
        spl, sph = [], []
        for i in range(n):
            # s(tau) on the full cell.  tau is the lesser inverse.
            lo = max(0,min(n,bisect_left(minus_hi,i)-1,n-bisect_right(Rl,i+1)))
            hi = min(n,bisect_right(minus_lo,i+1),n+1-bisect_left(Rh,i))
            assert 0 <= lo <= hi <= n
            spl.append(min(P,L*(2*P-sh[i+1]-sh[hi])//Den[i]))
            sph.append(min(P,ceil(H*(2*P-sl[i]-sl[lo]),den[i])))
        sl = [0]+[t//n for t in accumulate(spl)]
        sh = [0]+[ceil(t,n) for t in accumulate(sph)]
        A,B = L*ql[-1]//G,ceil(H*qu[-1],G)
        lower = sum(max(0,vl[i+1]+A-W[minus_hi[i+1]])*spl[i] for i in range(n))//(n*P)-2*(B-a)
        upper = ceil(sum(max(0,vh[i]+B-w[minus_lo[i]])*sph[i] for i in range(n)),n*P)-2*(A-b)
    assert 13*P//100 < A <= B < 14*P//100
    assert 30*P//100 < w[plus_lo[0]] <= W[plus_hi[0]] < 32*P//100
    assert max(high)<36*P//100 and min(den)>8*P//10
    assert 64*P//100<sl[-1]<=sh[-1]<66*P//100
    assert vh[0]<26*P//100
    # p(C) = integral v ds.
    pmax = ceil(sum(x*y for x,y in zip(vh,sph)),n*P)
    assert pmax < 5*P//100
    # sigma is bounded by the angle at the crossing.
    cross = next(i for i in range(n+1) if plus_hi[i] <= minus_lo[i])
    assert sh[cross]<4*P//10
    return dict(start=[a,b], residual=[lower,upper], Z=[A,B], max_beta=max(high),
                min_D=min(den), max_p=pmax, max_v=vh[0], max_sigma=sh[cross],
                C=[sl[-1],sh[-1]])


def interp(X,Y,x):
    i=bisect_left(X,x)
    if i==0:return Y[0]
    if i==len(X):return Y[-1]
    return Y[i-1]+(Y[i]-Y[i-1])*(x-X[i-1])/(X[i]-X[i-1])


def revint(y,h):
    res=[0]
    for l,r in zip(y[::-1],y[-2::-1]):
        res.append(res[-1]+(l+r)*h/2)
    return res[::-1]


def candidates(a=.11055455,n=32768):
    """Numerical search.  No floating-point values enter the proof checks."""
    h=(.5-a)/n
    ws=[a+i*h for i in range(n+1)]
    vs=[max(0,.25-(w-a)*1.25,(.5-w)**2*.5) for w in ws]
    for _ in range(27):
        beta=[(.5-w)/(.5+w+2*v) for w,v in zip(ws,vs)]
        rs=revint(beta,h)
        qs=[.25*(.5-w)+.5*r for w,r in zip(ws,rs)]
        uminus=[w+2*q for w,q in zip(ws,qs)]
        iq=qs[::-1]
        iw=ws[::-1]
        up=[interp(iq,iw,qs[0]-r) for r in rs]
        um=[interp(uminus,ws,3*qs[0]-r) for r in rs]
        z=[.5*((t if t>a else qs[0]-r)+qs[0]-r) for r,t in zip(rs,um)]
        updated=[max(r,u-x) for r,u,x in zip(rs,up,z)]
        vs=[.33*v+.67*u for v,u in zip(vs,updated)]
    sm=[w-a for w in ws]
    first=bisect_right(um,a)
    ind=next(i for i,(x,y) in enumerate(zip(up,um)) if x<=y)
    ustar=up[ind]+(up[ind-1]-up[ind])*(um[ind]-up[ind])/(um[ind]-up[ind]+up[ind-1]-um[ind-1])
    plus=up[::-1]
    minus=um[first:]
    for _ in range(23):
        revsm=sm[::-1]
        subsm=sm[first:]
        def sigma(w):
            return interp(plus,revsm,w) if w>ustar else interp(minus,subsm,w)
        sp=[(2-sigma(w)-s)/(.5+w+2*v) for w,s,v in zip(ws,sm,vs)]
        m=revint(sp,h)
        sm=[.33*u+.67*(m[0]-v) for u,v in zip(sm,m)]
    return beta,qs[0],z,sm,vs,sigma


def trap(y):
    return 2*sum(y)-y[0]-y[-1]


def primal_data(ans,n=32000,P=10**16):
    _,Z,z,sm,v,sigma=ans
    k=round(.11055455*n)
    r=n//2
    s=[sigma(i/n) for i in range(k,r+1)]
    tail=revint(s,1/n)
    gamma=2*k*(P//n)+round(P*tail[0])
    V=[gamma-2*i*(P//n) for i in range(k)]+[round(P*x) for x in tail]
    ss=[interp(z,sm,min(i/n,Z)) for i in range(r+1)]
    cut=revint(ss,1/n)
    B=[max(round(P*(cut[0]-c)),2*i*(P//n)-gamma) for i,c in enumerate(cut)]
    vv,rr=v[::-1],sm[::-1]
    ff=revint([interp(vv,rr,i/n) for i in range(r+1)],1/n)
    f=[round(P*y) for y in ff]
    return n,P,k,gamma,B,V,f


def primal(n,P,k,gamma,B,V,f):
    assert P%n==0 and n%100==0
    r=n//2
    d=P//n
    assert 11*n<100*k<=12*n and 25*P<100*gamma<27*P
    assert len(B)==len(V)==len(f)==r+1
    assert B[0]==V[r]==0 and B[r]==P-gamma
    assert all(0<=y-x<=2*d for x,y in zip(B,B[1:]))
    assert all(V[i]==gamma-2*i*d for i in range(k+1))
    assert all(0<=x-y<=d for x,y in zip(V[k:],V[k+1:]))
    T=[2*i*d-gamma+x for i,x in enumerate(V)]
    assert T[r]==P-gamma and T[33*n//100]==66*P//100-gamma
    lo=bisect_right(B,0)-1
    stop=next(j for j,b in enumerate(B) if b==2*j*d-gamma)
    assert stop<=14*n//100 and lo<stop
    e=[0]*(r+1)
    for i in range(26*n//100):
        e[i]=min(x+y for x,y in zip(B[lo:stop+1],V[i+lo:i+stop+1]))
    f=[max(y,x) for x,y in zip(e,f)]
    assert f[-1]==0 and f[26*n//100]==0 and f[0]<P//20
    assert all(0<=100*(x-y)<=67*d for x,y in zip(f,f[1:]))

    assert all(n*(x-y) <= P-gamma-2*f[0] for x,y in zip(f,f[1:]))

    # Use lower convex hull for the maximum defining c
    hull=[]
    for j in range(26*n//100+1):
        while len(hull)>1:
            a,b=hull[-2:]
            if (f[b]-f[a])*(j-b)<(f[j]-f[b])*(b-a):
                break
            hull.pop()
        hull.append(j)
    assert all((f[0]-y)*n < j*(P-gamma-2*f[0]) for j,y in enumerate(f) if j)
    m=4
    ix=len(hull)-1
    tot=0
    for i in range(k*m,r*m+1):
        u,t=divmod(i,m)
        h=(m-t)*T[u]+(t*T[u+1] if t else 0)
        def pair(j):
            return h-2*m*f[j],2*m*r+2*i+4*m*j
        num,den=pair(hull[ix])
        while ix:
            pn,pd=pair(hull[ix-1])
            if pn*den<num*pd:
                break
            ix-=1
            num,den=pn,pd
        H=h-ceil((m*n-2*i)*num,den)
        tot+=H if i==k*m or i==r*m else 2*H
    bottom=trap([g+gamma-2*i*d for i,g in enumerate(B)])
    raw=F(5,4)-F(bottom,2*n*P)-F(3*trap(T),8*n*P)-F(trap(f)-trap(e),2*n*P)
    gl=(raw+F(tot,4*m*m*n*P)-F(1,4*m*m*n*n))/4
    assert gl>F('0.29747190873')
    return gl


def dual(beta):
    n=len(beta)-1
    P=10**15
    a=11055455*(P//10**8)
    l=P//2-a
    G=4*n*P*P
    step=4*l*P
    W=[a*4*n*P+step*i for i in range(n+1)]
    assert 0<=min(beta)<=max(beta)<=36*P//100 and min(beta[:-1])>0 and beta[-1]==0
    assert all(abs(x-y)*n<=3*l for x,y in zip(beta,beta[1:]))
    assert sum(abs(x-y) for x,y in zip(beta,beta[1:]))<P//2
    rev=[0]
    for y,x in zip(beta[::-1],beta[-2::-1]):
        rev.append(rev[-1]+2*l*(x+y))
    R=rev[::-1]
    Q=[(G//2-w)//4+r//2 for r,w in zip(R,W)]
    Z=Q[0]
    assert Z>W[0] and 0<Z-R[0]<W[0]
    q=[Z-x for x in Q]
    k=[w+2*x for w,x in zip(W,Q)]
    def inverse(arr,y):
        i=bisect_left(arr,y)
        if i==0:
            return W[0]
        if i>n:
            return W[-1]
        return W[i-1]+step*(y-arr[i-1])//(arr[i]-arr[i-1])
    errors=[]
    for w,r,b in zip(W,R,beta):
        d=Z-r
        up=inverse(q,r)
        um=inverse(k,2*Z+d)
        z=(d+um)//2 if d>W[0] else d
        v=max(r,up-z)
        D=G//2+w+2*v
        assert D>84*G//100
        if w==W[0]:
            assert v<29*G//100
        errors.append(ceil(abs((G//2-w)*P-D*b),D))
    # trapezoid integral of Q minus quadratic chord error exactly.
    integral=F(trap(Q)*step,2*G*G)-F((beta[0]-beta[-1])*step**2,24*P*G**2)
    I=F(2*a*Z,P*G)+2*integral-F(Z*Z,G*G)
    err=F(l*trap(errors),2*n*P*P)
    area=(F(5,4)-I+err+F(7*step**2,G**2))/4
    assert err < F(1,10**14)
    assert area < F('0.29747190883')
    return area


def report():
    checks=[]
    for a,b in ((110,111),(110,110),(111,111)):
        result=enclosure(a,b)
        checks.append(result)
        if a==b==110:
            assert result['residual'][1] < -10**11
        if a==b==111:
            assert result['residual'][0] > 10**11

    ans=candidates(n=65536)
    gl=primal(*primal_data(ans,n=64000))
    gu=dual([round(10**15*x) for x in ans[0]])
    lower,upper=F('2.2022129620'),F('2.2022129624')
    z=lower**2/4
    assert gu*(sum(z**i/factorial(i) for i in range(23))+z**23/factorial(23)/(1-z/24))<1
    assert gl*sum((upper**2/4)**i/factorial(i) for i in range(23))>1
    return dict(fixed_point=checks, lower=str(gl),upper=str(gu),verified=True)


if __name__ == '__main__':
    print(json.dumps(report(),sort_keys=True,indent=2))
