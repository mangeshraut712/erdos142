"""Finite tests of the frequency relations and the resulting volume count.

Modular and bin tests use integer arithmetic. Fourier, entropy and logarithmic
estimates are numerical. The finite examples do not prove the limiting bound.
"""
from fractions import Fraction as Q
from itertools import product
from math import ceil, cos, fsum, gcd, isqrt, log, pi, prod, sin, sqrt
import cmath
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

TOL = 3e-9


def dist(x, M):
    """Numerator of distance to zero in R/Z with denominator M."""
    a = x % M
    return min(a, M-a)


def extend(span, x, K, M):
    return {(s+c*x) % M for s in span for c in range(-K, K+1)}


def greedy(candidates, correction, K, M):
    span, chosen, rejected = {0}, [], []
    for x in candidates:
        hit = next(((k, z) for k in range(1, K+1) for z in correction
                    if (k*x-z) % M in span), None)
        if hit is None:
            # All signed sums involving the new frequency must avoid D'.
            assert not any((s+c*x) % M in correction for s in span
                           for c in range(-K, K+1) if c)
            chosen.append(x)
            span = extend(span, x, K, M)
        else:
            rejected.append((x, *hit))
    for x, k, z in rejected:
        assert 1 <= k <= K and z in correction and (k*x-z) % M in span
    return chosen, rejected


def fejer_trials():
    # W consists of multiples of g, and B' = W. The correction spectrum
    # consists of multiples of N, including nonzero terms when g > 1.
    trials = terms = nonunits = centered = exceptions = 0
    for N, g, K in ((135,1,3), (225,5,4), (343,3,7), (405,7,5), (625,3,8)):
        M, L = N*g, K**2
        W = range(0,M,g)
        D = set(range(0,M,N))
        roots = [cmath.exp(2j*pi*j/M) for j in range(M)]
        # Put a frequency of order dividing K! first to exercise rejection
        # by a noninvertible multiplier in the second, stronger selection.
        p = next(k for k in range(2,K+1) if N%k == 0)
        first = N//p
        eps = 1/(4*L**2)
        # Three posterior laws with different phase centers. The third is
        # uniform, testing that high mean square need not hold pointwise.
        laws = [(0.4, 2*g, eps), (0.6-eps, 5*g, eps), (eps, 0, 1.)]
        high = []
        for x in range(M):
            spec = fsum(mass*(1 if x in D else (1-a)**2) for mass, _, a in laws)
            if spec >= 1-1/L**2:
                high.append(x)
        assert len(high) == M
        weak, _ = greedy([first]+[x for x in high if x != first], D, 1, M)
        basis, rejected = greedy(weak, D, K, M)
        assert basis and len(basis) < len(weak)
        nonunits += sum(gcd(k,M)>1 for _,k,_ in rejected)
        # Check the constant term without using the Fourier integral.
        for c in product(range(-K,K+1), repeat=len(basis)):
            if any(c):
                assert sum(j*x for j,x in zip(c,basis)) % M not in D
                terms += 1
        deficit, gain = 0., 0.
        for mass, center, a in laws:
            probs = [a/N+(1-a)*(y==center) for y in W]
            assert abs(fsum(probs)-1) < TOL
            entropy_gap = fsum(q*log(q*N) for q in probs if q)
            factors = [1.]*N
            for x in basis:
                h = sum(q*roots[x*y%M] for q,y in zip(probs,W))
                phase = roots[x*center%M]
                assert abs(h-(1-a)*phase) < TOL
                for i,y in enumerate(W):
                    z = roots[(y-center)*x%M]
                    F = abs(sum(z**j for j in range(K+1)))**2/(K+1)
                    factors[i] *= (1+F)/2
                    if 8*(K+1)*dist((y-center)*x,M)<=M:
                        assert F >= (K+1)/2-TOL
                        centered += 1
                    else:
                        exceptions += 1
            assert abs(fsum(factors)/N-1) < TOL
            val = fsum(q*log(x) for q,x in zip(probs,factors))
            assert val <= entropy_gap+TOL
            gain += mass*val
            deficit += mass*entropy_gap
        assert len(basis)*log(K)/3 < gain <= deficit+TOL
        n = ceil(32*(1+deficit))
        q = ceil(2*n*log(K+2,2))
        assert len(weak) < n and (K+2)**len(weak) < (1 << q)
        trials += 1
    assert nonunits and centered and exceptions
    return dict(fejer_trials=trials, nonempty_sums=terms, nonunit_rejections=nonunits,
                central_phases=centered, off_center_phases=exceptions)


def interval_majorants():
    # Test the Fourier majorant when the small auxiliary interval has
    # nonzero Fourier coefficients outside its large spectrum.
    trials = 0
    for M, K, radius, pair in ((4095,3,12,(128,512)), (8191,4,16,(200,1000)),
                               (8191,5,18,(160,960))):
        width = M//3
        q = ceil(2*len(pair)*log(K+2,2))
        outer = width + q*radius
        assert 2*outer < M
        for a,b in product(range(-K,K+1),repeat=2):
            if a or b:
                z = (a*pair[0]+b*pair[1]) % M
                mag = abs(fsum(cos(2*pi*i*z/M) for i in range(-radius,radius+1)))
                assert mag < (2*radius+1)/2
        def factor(x):
            if x%M == 0:
                return (K+2)/2
            t = pi*(x%M)/M
            return (1+(sin((K+1)*t)/sin(t))**2/(K+1))/2
        for y,z in ((0,0),(12,371),(M//5,M//2)):
            mean = fsum(prod(factor(x*i-c) for x,c in zip(pair,(y,z)))
                        for i in range(-width,width+1))/(2*width+1)
            bound = (2*outer+1)/(2*width+1)*(1+(K+2)**len(pair)*2**(-q))
            assert mean <= bound+TOL and bound < 2
            trials += 1
    return trials


def multiple_trials():
    # Independent check of multiple descent for true large spectra of
    # asymmetric-width Bohr sets, including some with short periods.
    tests = long_runs = nonzero = 0
    for M, axes in ((315, [(1,47)]), (385, [(7,42),(11,36)]),
                    (495, [(9,54),(5,40)]), (525, [(3,62),(6,52)])):
        B = {i for i in range(M) if all(dist(x*i,M)<=w for x,w in axes)}
        D = [z for z in range(M) if abs(fsum(cos(2*pi*(z*i%M)/M) for i in B)) >= len(B)/2-TOL]
        for x in range(M):
            # All consecutive translations through j_max have small L1 error.
            j_max = 0
            for j in range(1, min(64,M)+1):
                loss = sum((i+j*x)%M not in B for i in B)
                if 8*loss > len(B):
                    break
                j_max = j
            if not j_max:
                continue
            for z in D:
                d = dist(x*z,M)
                assert all(8*dist(x*z*j,M)<=M for j in range(1,j_max+1))
                assert 8*j_max*d<=M
                tests += 1
                long_runs += int(j_max>=3 and d>0)
                nonzero += int(d>0)
    assert long_runs>0 and nonzero>0
    return dict(multiple_descent=tests, nonzero_descent=nonzero, long_nonzero_runs=long_runs)


def volume_trials():
    # A small model of the ancestry induction. All frequency relations are
    # constructed before the current dilation. Comparisons use the final
    # pullbacks, so halving the wrong frequency changes the tests.
    M = 45*2003
    inv2 = pow(2,-1,M)
    multipliers, coeffs = (3,5,3), (2,-2,3)
    base = (3,2,1)
    other = (2+M//3, 8*M//15, 1+31*M//45)
    bins = 11
    assert all(gcd(M,k)>1 and 2*k<bins for k in multipliers)
    chains = checks = nontrivial = failures = corrected = 0
    for dilations in ((2,1,2), (1,2,1)):
        # Extra final factor models one inherited-only descent to a candidate.
        for length, terminal, extra in ((1,1,1), (2,1,1), (3,1,1), (3,2,inv2)):
            suffix = extra
            pulls = []
            for a in reversed(dilations[:length]):
                pulls.append(suffix*a % M)
                suffix = suffix*a*inv2 % M
            pulls.reverse()
            issued, inherited = [], []
            for j,g in enumerate(pulls):
                x,y = (a*pow(g,-1,M)%M for a in (base[j],other[j]))
                z = inherited[-1][1] if inherited else 0
                # z = twice the preceding extra axis on the divided list.
                assert (multipliers[j]*y-coeffs[j]*x-z)%M == 0
                issued.append((x,y,z))
                d = dilations[j]
                inherited = [(d*inv2*u%M,d*inv2*v%M) for u,v in inherited]
                inherited.append((d*x%M,d*y%M))
            final = [(extra*u%M,extra*v%M) for u,v in inherited]
            assert final == list(zip(base[:length],other[:length]))
            # Basis frequency precision is fixed once, with one optional
            # extra terminal shrink. The other axes always use coarse bins.
            fine = 128*terminal
            cells = {}
            good = volume = 0
            for z in range(M):
                key = tuple(((u*z%M)*fine//M,(v*z%M)*bins//M) for u,v in final)
                cells[key] = cells.get(key,0)+1
                volume += int(all(8*terminal*2**(length-i-1)*max(dist(u*z,M),dist(v*z,M))<=M
                                  for i,(u,v) in enumerate(final)))
                # Every same-cell difference passes these necessary tests.
                if any(fine*dist(u*z,M)>=M for u,_ in final):
                    continue
                if any(bins*dist(v*z,M)>=M for _,v in final):
                    failures += int(any(8*terminal*dist(v*z,M)>M for _,v in final))
                    continue
                good += 1
                nontrivial += int(z!=0)
                for j,(x,y,correction) in enumerate(issued):
                    arg = pulls[j]*z % M
                    dx, dy = dist(x*arg,M),dist(y*arg,M)
                    assert multipliers[j]*dy == dist(multipliers[j]*y*arg,M)
                    dc = dist(correction*arg,M)
                    if dc:
                        prev = [max(dist(u*z,M),dist(v*z,M))*2**(j-i-1)
                                for i,(u,v) in enumerate(final[:j])]
                        J = M//(16*max(prev))
                        assert J>=1
                        assert all(8*dist(correction*arg*t,M)<=M for t in range(1,J+1))
                        assert 8*J*dc<=M
                        corrected += 1
                    assert multipliers[j]*dy <= abs(coeffs[j])*dx+dc
                    target = 8*terminal*4**(length-j-1)
                    assert target*max(dx,dy)<=M
                    # Recheck older coordinates at their newly inherited widths.
                    for i,(u,v) in enumerate(final[:j]):
                        assert target*(2**(j-i))*max(dist(u*z,M),dist(v*z,M))<=M
                    checks += 1
            assert len(cells)<=(fine*bins)**length
            assert volume>=good>=max(cells.values())
            assert max(cells.values())*(fine*bins)**length>=M
            chains += 1
    assert failures>0 and corrected>0 and nontrivial>0
    return dict(ancestry_chains=chains, stage_comparisons=checks, nonzero_differences=nontrivial,
                coarse_bin_negative_controls=failures, nonzero_corrections=corrected)


def full_precision_chain(Q0, old, fresh):
    # Repeat the three-stage relations with the proof's full bin precision.
    # The large group is tested on explicit points, not enumerated.
    T = 3
    coarse = ceil(2/fresh)
    for scale in (1,101):
        fine = scale*Q0**(T+1)
        M = 45*(2*fine*101+1)
        axes = ((3,2+M//3), (2,8*M//15), (1,1+31*M//45))
        for i,(x,y) in enumerate(axes):
            z = 0 if i==0 else 2*axes[i-1][1]
            assert ((3,5,3)[i]*y-(2,-2,3)[i]*x-z)%M==0
        # 1 and 0 agree in every fine bin, but fail the coarse test.
        assert all(x*fine<M for x,_ in axes)
        assert coarse*axes[0][1]>=M
        for point in (45,90,450,1350):
            assert all((x*point%M)*fine<M and (y*point%M)*coarse<M for x,y in axes)
            for stage in range(1,T+1):
                for born,(x,y) in enumerate(axes[:stage],1):
                    width = (fresh/2)*old**(stage-born)
                    distance = max(dist(x*point,M),dist(y*point,M))
                    assert scale*Q0**(T-stage)*distance <= width*M


def parameters():
    # Choose D+2 dyadic for exact rounding of b even for very large n.
    # L can be nonintegral. X denotes the initial loss L_0.
    widths = costs = grids = full_chains = 0
    for exponent in range(32,97,4):
        X = 2**exponent
        cap = X**4
        eps = Q(1,10**9)
        lam = eps/(100*cap)
        for j in range(10,exponent//2+1):
            for fraction in (Q(0), Q(1,2)):
                L = (2**j-2)**2+fraction
                m = ceil(L**4)
                D = isqrt(int(L))
                assert D+2 == 2**j and D**2<=L<(D+1)**2
                entropy = L**3*j+Q(1,99)
                n = ceil(32*(1+entropy))
                b = 2*n*j
                assert n <= cap and b>=2*n
                prime_eps = eps/m**3
                prime_lam = lam/m**3
                # Lower endpoints of all regularization intervals.
                v1 = lam/16
                v = lam*v1/16
                W = lam*v/(32*m)
                aux = lam*W/(4*b)
                old = prime_lam*aux/16
                fresh = prime_eps/(100*n*(D+1))
                assert 7*n*fresh < prime_eps
                assert 2*D*fresh < 1
                assert b*2*aux <= lam*W
                A = max(100,cap,b,m,D,ceil(1/old),ceil(2/fresh))
                assert A <= (2*X)**100
                Q0 = 100*A**3
                # One step of the bin induction, after dividing out the
                # target precision. The fresh width may be halved.
                assert Q(1,Q0) <= old
                assert Q(4*A+n*D,Q0) < fresh/2
                if j==10 and fraction:
                    full_precision_chain(Q0,old,fresh)
                    full_chains += 2
                # Phase exceptions and exponential suppression off the
                # high threshold 1-L^(-2), checked on a log scale.
                bad = 8*(D+1)**2/L**2
                assert (1-float(bad))*log((D+1)/4)-float(bad)*log(2)>log(D)/2
                assert m/L**2 > 2*L+log(48*10**10)
                widths += 1
                # Rescale each rank by its log density gain. For the first
                # high case the gain is of order log L. For the first low
                # case the cost L^(13/4) is paid only for gain L^(3/4).
                raw = (L**3, L**2.75*log(L), L**2.5, L**2.75)
                effective = (raw[0]/log(D),raw[1]/log(D),raw[2],raw[3])
                assert max(raw) <= 2*X**3
                assert max(effective)*log(X) <= 4*X**3
                costs += 1
        # Refining the basis bins alone for the terminal short shifts.
        for logD in (X**2/8, X**2, X**3):
            for target in (0, sqrt(X), X**0.75, X):
                U = max(sqrt(X),target)
                side = log(2)+logD/ceil(U)
                assert X**3.25 <= X**3*U/log(X)
                assert U*(U*log(X)+side)/log(X) <= 3*(target**2+logD/log(X))
                grids += 1
    return dict(width_checks=widths, local_costs=costs, stopping_grids=grids,
                full_precision_chains=full_chains)


def check():
    stats = fejer_trials()
    stats["interval_majorants"] = interval_majorants()
    stats.update(multiple_trials())
    stats.update(volume_trials())
    stats.update(parameters())
    stats['tolerance'] = TOL
    print(json.dumps(stats,sort_keys=True))


if __name__ == "__main__":
    check()
