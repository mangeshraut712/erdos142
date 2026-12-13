"""Finite checks for ratios.tex. All synthetic contact times use log-log coordinates."""
from fractions import Fraction as Q
from decimal import Decimal as D, getcontext
from itertools import product
from math import log

getcontext().prec = 60


def dec(q):
    return D(q.numerator) / D(q.denominator)


def finite_extrema(nmax=16):
    # Enumerate every subset once. Its largest element gives a prefix of applicability.
    ks = range(3, 8)
    best = {k: [0] * (nmax + 1) for k in ks}
    aps = {k: [sum(1 << (a + j * d) for j in range(k))
               for d in range(1, nmax)
               for a in range(nmax - (k - 1) * d)] for k in ks}
    for mask in range(1, 1 << nmax):
        n = mask.bit_length()
        for k in ks:
            if all(mask & p != p for p in aps[k]):
                best[k][n] = max(best[k][n], mask.bit_count())
    for row in best.values():
        for n in range(1, nmax + 1):
            row[n] = max(row[n-1], row[n])
    for k in ks:
        r = best[k]
        assert r[k-1:k+1] == [k-1, k-1]
        for n in range(1, nmax + 1):
            assert 0 <= r[n]-r[n-1] <= 1
            if k != 7:
                assert r[n] <= best[k+1][n]
            for l in range(1, nmax + 1):
                if (2*n-1)*l <= nmax:
                    assert r[(2*n-1)*l] >= r[n]*r[l]
                if n+l <= nmax:
                    assert r[n+l] <= r[n]+r[l]
                if l >= n:
                    assert n*r[l] <= (l+n-1)*r[n]
    assert best[3][:10] == [0,1,2,2,3,4,4,4,4,5]
    print("AP checks:", (1 << nmax), "masks, lengths 3 to 7, last column",
          [best[k][-1] for k in ks])


def product_test(a,b,m):
    # z_i=log(u_i/X)/log Q in [0,1], maximize sum (z_i-z_{i+1})_+ - a z_0 + w z_j.
    # This grid includes the vertices. Dynamic programming treats all paths, all prefixes.
    H = m//2
    zs = [Q(i,16) for i in range(17)]
    prev = [-a*z for z in zs]
    results = []
    for j in range(m):
        if j:
            prev = [max(p + max(0, x-y) for x,p in zip(zs,prev)) for y in zs]
        for w in [Q(0), b, a, Q(1,2)]:
            top = max(p+w*x for x,p in zip(zs,prev))
            assert top <= H-a
            results.append(top)
    assert max(results) == H-a
    print("Backward-scale exponent, grid 17, m =", m, "max", max(results))


def critical(a,b,m):
    Vpow = (a/(1-a))/(b/(1-b))
    lo,hi = Q(1), Q(2)
    for _ in range(97):
        v = (lo+hi)/2
        if v**(m-1) < Vpow:
            lo = v
        else:
            hi = v
    assert lo**(m-1) <= Vpow <= hi**(m-1)
    for v in (lo,hi):
        d = a/(a+(1-a)*v**(m-1))
        z = d
        loss = Q(0)
        for _ in range(m-1):
            gain = z*(1-z)/(1+(v-1)*z)
            loss += gain
            z = v*z/(1+(v-1)*z)
        assert z == a and loss*a*(v-1)/(a-d) == a
        assert (v <= lo) == (d >= b)
    print("V bracket for m =",m,format(dec(lo),".29f"),format(dec(hi),".29f"))
    return dec((lo+hi)/2)


def affine(samples,t):
    # Ordered knots. Independently compute the maximal monotone 1-Lipschitz extension.
    return min([t] + [w+max(D(0),t-u) for u,w in samples])


def contact_test(a,b,m,theta,edge):
    a,b = dec(a),dec(b)
    d = b if edge else a/(a+(1-a)*theta**(m-1))
    beta = a*(theta-1)/(a-b) if edge else D(0)
    lam = D(0) if edge else a
    ts = [D(10)**9]
    L=D(8)
    for _ in range(m+12):
        t=ts[-1]
        ts.append(theta*t-beta*t.ln()-L)
    z = [d*t-lam*(1+t).ln() for t in ts]
    assert all(b*t<=v<=d*t for t,v in zip(ts,z))
    knots=list(zip(ts,z))
    for l in range(m):
        raw=[(ts[j]-z[j]+z[j+l],z[j+l]) for j in range(len(z)-l)]
        assert all(abs(u-x)<D('1e-35') and w==y for (u,w),(x,y) in zip(knots,raw,strict=True))
        nxt=[]
        for (t,v),(u,w) in zip(knots,knots[1:]):
            assert 0<w-v<u-t and u<=theta*t-beta*t.ln()-1
            pivot=t+(w-v)
            assert abs(affine(knots,pivot)-w)<D('1e-35')
            nxt.append((pivot,w))
        if l<m-1:
            knots=nxt
    # Endpoint deficit is bounded after adding a log; estimate the cancellation.
    rem = [w-a*u+a*(1+u).ln() for u,w in knots]
    assert max(rem)-min(rem)<D('.01')
    print("Recurring contacts",m,"critical" if edge else "interior",
          "levels",m,"final corrected spread below 0.01")

def alternating(a,b,m,U,edge):
    h=D(m//2)
    a,b,U=dec(a),dec(b),dec(U)
    u=D(10)**8
    theta=U if edge else (1+U)/2
    beta=a/(h-a) if edge else D(0)
    v=theta*u-beta*u.ln()
    z0=a*(v-(1+v).ln())
    c=(z0-b*u)/(h*(v-u)) if edge else D(1)
    assert a<c<=1
    z=[z0-j*c*(v-u) for j in range(m//2+1)]
    if edge:
        assert abs(z[-1]-b*u)<D("1e-38")
    else:
        rho=a-(h-a)*(theta-1)
        assert rho>b
        assert abs(z[-1]-rho*u+a*(1+v).ln())<D("1e-38")
    for f in [D(j)/16 for j in range(17)]:
        t=(1-f)*u+f*v
        seq=[a*(t-(1+t).ln())]
        for j in range(1,len(z)):
            seq.append((1-f)*z[j]+f*z[j-1])
            seq.append(z[j] if j<len(z)-1 else b*t)
        assert all(y-x<D('1e-38') for x,y in zip(seq,seq[1:]))
        if f==0 or f==1:
            ii=1 if f==0 else 0
            assert all(abs(seq[i]-seq[i+1])<D('1e-38')
                       for i in range(ii,m if edge else m-1,2))
    print("Alternating contacts",m,"critical" if edge else "interior","17 fractions")


def main():
    finite_extrema()
    for a,b,m,U in [(Q(1,4),Q(1,5),14,Q(136,135)),
                     (Q(1,6),Q(1,7),62,Q(1296,1295))]:
        assert U==(m//2-b)/(m//2-a)
        assert a/(m//2-a)==Q(1,27 if m==14 else 185)
        product_test(a,b,m)
        v=critical(a,b,m)
        assert v>dec(U)>1
        for edge in (True,False):
            alternating(a,b,m,U,edge)
            contact_test(a,b,m,v if edge else (v+1)/2,edge)


if __name__ == "__main__":
    main()
