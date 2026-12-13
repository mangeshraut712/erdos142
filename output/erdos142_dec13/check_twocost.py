"""Diagnostic checks for twocost.tex. All comparisons here are rational."""
from fractions import Fraction as Q
from itertools import product
from math import ceil

assert __debug__


def cyclic(x, y):
    n = len(x)
    assert len(y) == n
    return tuple(sum(x[i] * y[(j-i) % n] for i in range(n)) for j in range(n))


def law(x):
    return tuple(Q(u, sum(x)) for u in x)


def ref(x):
    return x[:1] + x[:0:-1]


def square(x):
    return sum(u*u for u in x)


def rr2(x, prior):
    # exp(2R) is a maximum over a family, including the constant one.
    return max([Q(1)] + [len(x)*square(cyclic(x,p)) for p in prior])


def rules():
    n = 3
    S = sorted(set(law(x) for x in product(range(3), repeat=n) if sum(x)))
    families = [[law([1,1,1])], [law([0,1,2]), law([5,0,1])], [law([1,0,0])]]
    total = strict = same = 0
    for fam in families:
        for P, A in product(S, repeat=2):
            threshold = rr2(P, fam)
            con = rr2(cyclic(P,A), fam)
            assert con <= threshold
            total += 1
            strict += int(con < threshold)
            same += int(con == threshold)
            if all(x or not y for x,y in zip(P,A)):
                scale = max((y/x for x,y in zip(P,A) if x), default=Q(1))
                assert rr2(A, fam) <= threshold*scale**2
                total += 1
    assert strict and same
    return total, strict, same


def by_bins():
    # Heights are counts of equiprobable labels before the shared shift.
    # Group by the exact ratio |T| / number of consistent shifts.  These
    # are finer bins than the floor of its log used in (6).
    total = 0
    for n in (3,5,7):
        fam = [law([(i-k) % n for i in range(n)]) for k in (1,2)]
        fam.append(law([0,1]+[0]*(n-2)) if n==5 else law([i%3 for i in range(n)]))
        for heights in ([(i+1)%3 for i in range(n)], [2]*n, [i%5 for i in range(n)]):
            L = max(heights)
            Y = sum(heights)
            initial = law([(h+1)*(1+(i%2)) for i,h in enumerate(heights)])
            post = law(heights)
            mult = max(b/a for a,b in zip(initial,post))
            for size in range(1,n+1):
                for start in (0,1):
                    shifts = [(start+2*j)%n for j in range(size)]
                    u = law([i in shifts for i in range(n)])
                    counts = {}
                    for x in range(n):
                        for i in range(L):
                            k = sum(heights[(x-t)%n] > i for t in shifts)
                            if k:
                                counts.setdefault(k,[0]*n)[x] += k
                    sums = tuple(sum(arr[i] for arr in counts.values())
                                 for i in range(n))
                    assert law(sums) == cyclic(post,u)
                    for k,arr in counts.items():
                        prob = Q(sum(arr),size*Y)
                        c = law(arr)
                        assert max(c)*prob <= mult*max(initial)*Q(k,size)
                        assert rr2(c,fam)*prob**2 <= rr2(initial,fam)*mult**2
                        total += 1
    return total


def dual():
    total = nonrev = 0
    for n in (3,5,7):
        S = range(n)
        beta_size = n-1
        f = tuple(beta_size*x for x in law([(i+2)%3 if i else 0 for i in S]))
        def ev(x, y):
            return sum(u*v for u,v in zip(x,y))/beta_size
        laws = [law([i==0 for i in S]),law([1]*n),law([i%3 for i in S]),
                law([1+(i%2) for i in S]),law([i for i in S])]
        for T,C,R,W in product(laws, repeat=4):
            J = tuple((v+w)/2 for v,w in zip(T,ref(T)))
            z = cyclic(cyclic(cyclic(cyclic(f,C),ref(C)),J),J)
            assert sum(z)==beta_size
            assert ev(f,z)==square(cyclic(cyclic(f,C),J))/beta_size
            W = tuple(beta_size*w for w in W)
            y = cyclic(z,R)
            d = ev(cyclic(W,ref(R)),z)
            assert d == ev(W,y)
            nonrev += int(d != ev(cyclic(W,R),z))
            for s in (2,3,5):
                def moment(F):
                    return sum(u**s for u in F)/beta_size
                assert d**s <= max(W)*moment(y)
                assert moment(y) <= moment(cyclic(cyclic(f,C),R))
                total += 1
    assert nonrev
    return total, nonrev


def schedules():
    trials = paired = 0
    for u in (Q(1,8000),Q(1,4),Q(1),Q(2**300)):
        for p in (2**20,2**50,2**120):
            j = u*p**60
            for h in (j,3*j,2**100*j,2**5000*j):
                q = p**44
                T = q*u
                x0 = h/p**13
                eps = Q(1,p**8)
                assert 18*T/j+Q(1,p**50) < eps
                assert Q(100,p**6)+8*T/j <= Q(1,p**4)
                assert x0**2*j/(h*h*u)==p**34
                n = ceil(10**15*u*h*p**13/j)
                assert 10**9*h*h*u/(j*n) <= x0
                assert n*x0 <= 2*10**15*h*h*u/j
                assert 4*x0/n <= eps*q/100
                # Integer upper bounds on the two logarithms, log x <= log2 x.
                l = 100*p.bit_length()
                lp = ceil(1+4*h*u).bit_length()
                for x in (x0, 3*x0, h*u/3,4*h*u):
                    t = (x*j)//(10**5*h*u)
                    assert t*u >= x*j/(2*10**5*h)
                    assert Q(t,j) <= Q(4,10**5)
                    # exp(-z) <= 1/z at z=t*u
                    assert ((8*T+6*t*u)/j+Q(1,p**50)+2/(t*u)+Q(l,q)
                            <= x/(10*h))
                    assert 2*t*lp/j <= t*x/(10*h)
                    assert 8*t*x/(10*h) >= x*x*j/(10**8*h*h*u)
                    trials += 1
    for power in (10000,20000):
        L = 10**power
        H = 10**8*L**2
        for J in (10**(3*power//2),H):
            for s in (2,17,10**(power//1000)):
                assert Q(1000*J,s) >= (10**9*s)**180*L
                assert Q(3*L+1,1000*J) <= Q(1,10000)
                paired += 1
    # log(1+x) >= x-x^2/2 at x >= 0. Check the log gain margins.
    assert Q(1,20)-Q(1,800)-Q(300001,10**8)-Q(1,1000)>Q(44,1000)
    assert Q(995,1000)*Q(4,100)-Q(8,1000)>Q(31,1000)
    return trials, paired


if __name__=='__main__':
    print('Cost rules, strict contractions, equalities', rules())
    print('Posterior bins', by_bins())
    print('Dual and power inequalities, sign-sensitive examples', dual())
    print('Two-price schedules, order choices',schedules())
