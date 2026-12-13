"""Finite tests for two entropy telescopes and the thresholds (U110)--(U122) and (B20).

All input laws are deterministic. Entropy and TV estimates are numerical.
Threshold comparisons that use rationals are exact. These tests do not
establish the asymptotic theorem.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import factorial, fsum, log, prod, sqrt
import json
import cmath

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

TOL = 3e-9

def entropy(p):
    return -fsum(x*log(x) for x in p if x>0)

def tv(p,q):
    return fsum(abs(x-y) for x,y in zip(p,q))/2

def normalize(a):
    s = fsum(a)
    return [x/s for x in a]

def conv(p,q):
    n = len(p)
    return [fsum(p[j]*q[(k-j)%n] for j in range(n)) for k in range(n)]

def corr(p):
    return conv(p,p[:1]+p[:0:-1])

def hat(p,k):
    return sum(x*cmath.exp(2j*cmath.pi*k*i/len(p)) for i,x in enumerate(p))

def e(b,s):
    return entropy(conv(b,s))-entropy(b)

def sample(prior,b,l,W):
    n = len(b)
    # Histograms of ordered observations, weighted by their multinomial counts.
    hs = []
    for y in combinations_with_replacement(range(n),l):
        mult = factorial(l)//prod(factorial(y.count(i)) for i in set(y))
        joint = [prior[j]*prod(b[(t-j)%n] for t in y) for j in range(n)]
        mass = fsum(joint)*mult
        if mass>0:
            hs.append((mass,normalize(joint)))
    assert abs(fsum(p for p,_ in hs)-1)<TOL
    kernel = [0.0]*n
    expected = 0.0
    for prob,u in hs:
        assert not any(u[j] for j in range(n) if j not in W)
        expected += prob*(log(len(W))-entropy(u))
        for i,x in enumerate(corr(u)):
            kernel[i] += prob*x
    assert abs(fsum(kernel)-1)<TOL
    for k in range(n):
        target = fsum(p*abs(hat(u,k))**2 for p,u in hs)
        assert abs(hat(kernel,k)-target)<TOL
    assert expected <= log(len(W))-entropy(prior)+l*e(b,prior)+TOL
    assert fsum(q*e(b,u) for q,u in hs) <= e(b,kernel)+TOL
    return kernel,hs,expected

def trial(n,W,a,b,m,sample0,stats):
    # Small sample sizes stress the individual bounds before choosing constants
    # in the proof. The last estimate uses the actual Cauchy--Schwarz factor.
    J=(m-1).bit_length()
    D1=1+log(n)-entropy(a)
    D2=1+log(n)-entropy(b)
    origin=conv(a,b)
    prior=normalize([int(i in W) for i in range(n)])
    K=lambda s:log(len(W))-entropy(s)
    sum_dh=sum_db=sum_cost=sum_error=0.0
    initial_a,initial_b=entropy(a),entropy(b)
    for j in range(J+1):
        steps=2**j
        l=steps*sample0
        stage_h=entropy(b)
        start_cost=K(prior)+l*e(b,prior)
        assert start_cost<=sample0*(D2+2*sum_db)+TOL
        if j==J:
            kernel,hs,final_cost=sample(prior,b,l,W)
            assert final_cost<=3*sample0*D2+TOL
            assert len(hs)>0
            for t in range(m):
                aa=conv(a,kernel)
                gap=entropy(aa)-entropy(a)
                change=tv(conv(a,b),conv(aa,b))
                assert 2*l*change**2<=gap+TOL
                sum_dh+=gap
                sum_cost+=1/l
                sum_error+=change
                a=aa
            stats["terminal_walk_steps"]+=m
            continue
        candidates=[]
        for i in range(steps):
            kernel,hs,bill=sample(prior,b,l,W)
            assert bill<=start_cost+TOL
            aa,bb=conv(a,kernel),conv(b,kernel)
            change=tv(conv(a,b),conv(aa,bb))
            gap=entropy(aa)-entropy(a)
            half=tv(conv(a,b),conv(aa,b))
            assert change<=2*half+TOL and 2*l*half**2<=gap+TOL
            for q,u in hs:
                candidates.append((q/steps,u,e(b,u)))
            sum_dh+=gap
            sum_db+=entropy(bb)-entropy(b)
            sum_cost+=1/l
            sum_error+=change
            stats["joint_updates"]+=1
            stats["nonzero_joint_updates"]+=int(change>1e-7)
            a,b=aa,bb
        scored=[]
        for q,u,old_e in candidates:
            now=e(b,u)
            assert -TOL<=now<=old_e+TOL
            scored.append((K(u)+2*l*now,q,u))
        avg=fsum(q*x for x,q,_ in scored)
        best,_,newprior=min(scored,key=lambda t:t[0])
        bound=start_cost+2*sample0*(entropy(b)-stage_h)
        assert best<=avg+TOL and avg<=bound+TOL
        stats["stages"]+=1
        stats["candidate_posteriors"]+=len(candidates)
        stats["nonuniform_priors"]+=int(K(newprior)>1e-6)
        prior=newprior
    assert abs(entropy(a)-initial_a-sum_dh)<TOL
    assert abs(entropy(b)-initial_b-sum_db)<TOL
    assert sum_dh<D1 and sum_db<D2
    assert abs(sample0*sum_cost-J-m/2**J)<TOL
    assert tv(origin,conv(a,b))<=sum_error+TOL
    assert sum_error**2<=2*sum_cost*sum_dh+TOL
    stats["paths"]+=1


def parameter_checks():
    # U122. Check prospective rank at the floor U=sqrt(L), and
    # logarithmic width costs before rounding the side of the grid.
    from math import ceil, floor
    grids = periods = 0
    for e in range(10, 81):
        L = 2**e
        for logD in (L*L/8, L**2, L**3):
            for target in (0, sqrt(L)/2, sqrt(L), L**0.75, L):
                U = max(target, sqrt(L))
                dim = ceil(U)
                assert L**3.5 <= 1.0000001*L**3*U
                assert L**3*log(L) < L**3.5
                side = log(2)+logD/dim
                budget = logD+target**2*log(L)
                assert U*(side+U*log(L)) <= 2*budget
                assert side+dim*(log(2)+side) <= 2*logD
                assert 3*U-log(3) > (dim+2)*log(2)
                grids += 1
    # B20. Normalize the coefficient c' to 1 for this algebra check.
    e = Q(1,5)
    assert e/(1-e) == Q(1,4) and 1/(1-e) == Q(5,4)
    b = 0.01
    b0 = (b/4)**0.8
    for y in (2**j for j in range(96, 385, 4)):
        J = (y/log(y))**0.2
        V = J**1.25
        for lam in (log(2), log(16), sqrt(b0*J), b0*J):
            raw = b*V*lam**(-1.25)
            t = floor(raw)
            assert raw>=3.99 and t>=raw/2
            assert log(t*y/2) <= 2*log(y)
            assert log(y/2)+log(t+1)-y/2 < -lam
            cost = V*lam**(-0.25)
            assert t*lam <= 1.0000001*b*cost
            assert J*t**0.2-t*lam >= b*cost
            assert cost >= J
            periods += 1
    return dict(stopping_grids=grids,period_samples=periods)


def check():
    stats=dict.fromkeys(("paths","stages","joint_updates","nonzero_joint_updates",
                         "terminal_walk_steps","candidate_posteriors","nonuniform_priors"),0)
    for n in (3,5,7):
        patterns=([1]+[0]*(n-1),list(range(n)),
                  [int(x in (0,1,n-1)) for x in range(n)],[1+(x*x+3*x)%n for x in range(n)])
        for W in [list(range(n)),[0,1,n-1]]:
            for a,b in product(patterns,repeat=2):
                for m,l in [(2,1),(3,1),(4,1)]+([(5,1),(3,2)] if n==3 else []):
                    trial(n,W,normalize(a),normalize(b),m,l,stats)
    assert stats["nonzero_joint_updates"]>0 and stats["nonuniform_priors"]>0
    # Conservative bounds with e < 3. Do not rely on rounded constants.
    assert 12*(Q(1,2**20)+Q(2,100*20**3))<Q(1,1000)
    assert Q(999,1005)-Q(3,1000)>Q(99,100)
    assert Q(987,1000)*Q(106,100)*Q(999,1000)>Q(104,100)
    rho=Q(1,10**5)
    assert rho*10**9*Q(999,1000)/32>Q(104,100)
    assert Q(2,10**5)+13*rho<Q(1,1000)
    for m in range(2,10001):
        J=(m-1).bit_length()
        assert m<=2**J<2*m and 2**J-1+m<=3*m
        assert Q(J)+Q(m,2**J)<=J+1
    stats.update(threshold_comparisons=5,schedules=9999,tolerance=TOL)
    stats.update(parameter_checks())
    print(json.dumps(stats,sort_keys=True))

if __name__=="__main__":
    check()
