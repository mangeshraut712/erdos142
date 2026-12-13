"""Finite checks for (I1)-(I6), independent of the manuscript scripts.

Exact modular arithmetic checks alignments, dilation, coarse roots and cell
counts. The final logarithmic and Fejer estimates use floating point.
These finite calculations do not establish the asymptotic sufficient condition.
"""
from fractions import Fraction as F
from itertools import product
import cmath
import json
from math import ceil, exp, fsum, gcd, log, pi, prod


if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def distance(x, M):
    x %= M
    return min(x, M-x)


def joint_boxes():
    """Enumerate all bounded sums at each stage, on genuine subgroups.

    In the final coordinates marks are digits in base D+1. B' is the
    subgroup annihilating all earlier digits, so the local test is exact.
    """
    trials = sums = separated = collisions = 0
    for D, age in ((2, 6), (4, 5), (6, 4), (10, 3)):
        base = D+1
        M = base**age
        inv2 = pow(2, -1, M)
        for doubles in (tuple(1+i%2 for i in range(age)),
                        tuple(2-i%2 for i in range(age))):
            suffix = inv2  # a final step to an inherited-only candidate
            for j in range(age, 0, -1):
                # Map between the new J' coordinates and the final group.
                a = suffix*doubles[j-1] % M
                mark = pow(a, -1, M)*base**(age-j) % M
                delta = tuple(pow(a, -1, M)*base**(age-i) % M
                              for i in range(1, j))
                old_order = base**(j-1)
                # D' consists of all multiples of M/old_order.
                assert all(x*old_order % M == 0 for x in delta)
                for c in range(1, D+1):
                    assert c*mark*old_order % M
                    separated += 1
                assert base*mark*old_order % M == 0
                suffix = a*inv2 % M
            pulled = []
            for j,d in enumerate(doubles, 1):
                pulled = [x*d*inv2 % M for x in pulled]
                tail = inv2*prod(d2*inv2 for d2 in doubles[j:])
                local = pow(d*tail, -1, M)*base**(age-j) % M
                pulled.append(local*d % M)
            pulled = [x*inv2 % M for x in pulled]
            assert pulled == [base**(age-j) for j in range(1, age+1)]
            box = {sum(a*x for a,x in zip(c,pulled)) % M
                   for c in product(range(base), repeat=age)}
            assert len(box) == M
            # One extra digit produces an actual relation.
            assert (base*pulled[-1]-pulled[-2]) % M == 0
            collisions += 1
            sums += len(box)
            trials += 1
    return dict(box_trials=trials, distinct_box_points=sums,
                local_separations=separated, just_outside_relations=collisions)


def precision_chains():
    """Test full Q and enormous D on explicit cyclic chains.

    A, Q stay fixed when D changes. Every multiplier k shares factors
    with M, including one k = D and one k = 3 with coefficient -D.
    A torsion shift makes the necessity of coarse bins testable.
    """
    A = 2000
    Q = 100*A**3
    chains = signs = passes = failures = large = 0
    for exponent in (4, 36, 130, 512, 1100):
        D = 2**exponent-1
        K = (D, 3, D)
        T = 4
        # The fourth stage has no new axes.
        for terminal in (1, 115):
            fine = [D*terminal*Q**(T-j+1) for j in (1,2,3)]
            # Signed rigid lifts before division, with integral coefficients.
            base = 2*D+1
            marks = [prod(K)*base**i for i in range(3)]
            coeff = (D-1, -D, D)
            roots = []
            for i in range(3):
                gamma = roots[-1] if i else 0
                num = gamma+coeff[i]*marks[i]
                assert num % K[i] == 0
                roots.append(num//K[i])
            # Give all roots nonnegative representatives for the cell of 0.
            # Reverse the sign of an entire root and its relation if needed.
            root_sign = [1 if x >= 0 else -1 for x in roots]
            scale = 10**6*max(max(map(abs,roots)),max(marks))*max(fine)*D
            M = prod(K)*(2*scale+1)
            assert M%2 and all(gcd(k,M)==k for k in K)
            shifts = [M//K[0]]
            for j in (1,2):
                # k_j * z_j agrees with z_{j-1} modulo M, so torsion
                # is propagated to the later correction terms.
                shifts.append(shifts[-1]//K[j])
            final = [(u, s*(v+shift) % M)
                     for u,v,s,shift in zip(marks,roots,root_sign,shifts)]
            # Each marked circle has an independent inverse dilation.
            inv2 = pow(2, -1, M)
            for doubles in ((1,2,1), (2,1,2)):
                c = [d*inv2%M for d in doubles]+[inv2]
                pull = [prod(c[i+1:])%M for i in range(3)]
                born = [(u*pow(pull[i],-1,M)%M, v*pow(pull[i],-1,M)%M)
                        for i,(u,v) in enumerate(final)]
                axes = []
                for i,(u,v) in enumerate(born):
                    axes = [(c[i]*a%M,c[i]*b%M) for a,b in axes]
                    gamma = axes[-1][1]*root_sign[i-1]*root_sign[i] if i else 0
                    assert (K[i]*v-root_sign[i]*coeff[i]*u-gamma)%M == 0
                    axes.append((u,v))
                    signs += int(root_sign[i]*coeff[i]<0 or gamma<0)
                assert [(a*c[-1]%M,b*c[-1]%M) for a,b in axes] == final
                assert all(u*f<M for (u,_),f in zip(final,fine))
                assert distance(final[0][1],M)*A*K[0]>M
                failures += 1
                for point in (prod(K), 3*prod(K), 11*prod(K)):
                    assert all((a*point%M)*f<M and (b*point%M)*A*k<M
                               for (a,b),k,f in zip(final,K,fine))
                    for i in range(3):
                        # Check the correction and no-wrap independently.
                        y = point*pull[i]%M
                        u,v = born[i]
                        qinv = terminal*Q**(T-i)
                        if i:
                            correction = c[i]*born[i-1][1]
                            assert 10*(qinv//A)*distance(correction*y,M)<=M
                        assert qinv*D*distance(u*y,M)<=M
                        assert distance(K[i]*v*y,M)==K[i]*distance(v*y,M)
                        assert qinv*K[i]*distance(v*y,M)<=3*A*M
                    for j in range(1,T+1):
                        for i,(u,v) in enumerate(final[:j],1):
                            w = terminal*Q**(T-j)*A**(j-i+1)
                            assert w*D*distance(u*point,M)<=M
                            assert w*K[i-1]*distance(v*point,M)<=M
                            passes += 1
                large = max(large, M.bit_length())
                chains += 1
    return dict(chains=chains, maximum_group_bits=large,
                signed_relations=signs, width_comparisons=passes,
                coarse_bin_negative_controls=failures)


def exact_cells():
    """Enumerate small volume models with relaxed precision.

    Use two marks u1,u2 and two roots v1,v2, with relations
    3 v1 = 2 u1 and 5 v2 = v1 - 4 u2. M is divisible by 15.
    """
    checks = good = bad = 0
    for M in (15*3001, 15*5099):
        for a,b in ((2,1), (3,2), (7,2)):
            u = (3*a,5*b)
            v = (2*a+M//3, 0)
            # Choose v2 by finding a lift divisible by 5; only lifts on
            # the image of multiplication by 5 have a solution.
            v = (v[0]*5, (v[0]*5-4*u[1])//5)
            u = (u[0]*5, u[1])
            assert (3*v[0]-2*u[0])%M == (5*v[1]-v[0]+4*u[1])%M == 0
            for shrink in (1,2):
                # A reduced analogue with Q=4, D=5, w_mark=1/(8D),
                # w_root=1/(8k), one inherited shrink by 2.
                fine = (5*8*4*shrink, 5*8*shrink)
                coarse = (8*3, 8*5)
                cells = {}
                volume = counted = 0
                for x in range(M):
                    key = tuple((x*f%M)*n//M for f,n in zip(u+v,fine+coarse))
                    cells[key] = cells.get(key,0)+1
                    du,dv = [tuple(distance(x*f,M) for f in pair)
                             for pair in (u,v)]
                    inside = (max(80*du[0],40*du[1],48*dv[0],40*dv[1])*shrink<=M)
                    volume += inside
                    if any(n*d>=M for n,d in zip(fine,du)):
                        continue
                    if any(n*d>=M for n,d in zip(coarse,dv)):
                        bad += not inside
                        continue
                    assert inside
                    counted += 1
                    good += x!=0
                assert volume>=counted>=max(cells.values())
                assert prod(fine+coarse)*max(cells.values())>=M
                checks += 1
    assert good and bad
    return dict(cell_counts=checks, nonzero_cell_differences=good,
                small_precision_negative_controls=bad)


def fejer_and_cost():
    """Check expected log factors and asymptotic budgets numerically."""
    tests = budgets = 0
    for s in (8,12,15):
        degree = int(exp(s/4))
        M = (2*degree+1)**3
        # Two atoms with an exceptional phase, the second chosen to keep
        # the defect strictly below exp(-s).
        rare = exp(-s)/5
        for axis in (1,2*degree+1,(2*degree+1)**2):
            z = cmath.exp(2j*pi*(axis*(M//2)%M)/M)
            r = 1-rare+rare*z
            assert 0 < 1-abs(r)**2 < exp(-s)
            center = r.conjugate()/abs(r)
            def factor(z):
                return (1+abs(sum(z**j for j in range(degree)))**2/degree)/2
            val = (1-rare)*log(factor(center))+rare*log(factor(center*z))
            assert val>s/10
            tests += 1
    for j in (40,90,170):
        X = 2**j
        for eta in (0.05, 0.15, 0.24):
            for scale in (1, 1-eta/4, 0.8):
                L = X**scale
                logD = X**(1-eta)
                # Integer width comparisons are independent of D.
                n = ceil(L**3*log(L))
                b = ceil(2*n*(logD+1)/log(2))
                R = X**4
                m = ceil(L**4)
                eps = F(1,10**9)
                lam = eps/(100*R)
                old = lam**5/(16*16*32*m*4*b*16*m**3)
                fresh = eps/(200*R*m**3)
                A = max(100, R, b, ceil(1/old), ceil(1/fresh))
                assert A<=(2*X)**100 and n<=R
                assert 3*A*A <= 100*A**3
                assert (1-eta/4)*4 <= 4-eta+1e-12
                assert X**(3.75)*X*log(X) <= 100*X**(5-eta)
                assert abs(fsum((4*log(X),log(logD),-(5-eta)*log(X))))<1e-10
                budgets += 1
    return dict(fejer_factors=tests, budgets=budgets)


if __name__ == '__main__':
    report = {}
    for test in (joint_boxes, precision_chains, exact_cells, fejer_and_cost):
        report.update(test())
    print(json.dumps(report, sort_keys=True))
