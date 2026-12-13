"""Exact table for the clustered numerical obstruction."""
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Assertions must be enabled. Run without -O.")

a, b = Q(1452,1000), Q(1054,1000)
slack = Q(1,10**6)
factor = Q(998,1000)
sigma = Q(10001,10000)
assert sigma**(-12) > factor
assert a**2 > 2*b+slack and 2*a > 2*b+slack
assert b < a/b == Q(726,527)
kappa = Q(1,10**14)
assert a*(1-kappa) > b and a**2*(1-kappa)**2 > 2*b
assert 2*a*(1-kappa) > 2*b and a*b*kappa < slack
assert a/((a-1)*(a*(1-kappa)-1)) < 9
assert a**198 >= 2*kappa**-2
lower = iter([14644, 17846, 17802, 15435])
for p in (1,b):
    for q in (a,a*b):
        r = 2*p-q
        print('p,q',float(p),float(q), 'r', float(r))
        assert r + slack < 1/a
        rows = []
        def check(prefix,min_age):
            rem = r-sum(u*a**(-h) for h,u in prefix)
            assert 0 < rem < a**(1-min_age)-slack
            # Check of this upper bound applies when no age was excluded
            # by the case choice. Otherwise a separate assertion verifies it.
            return rem
        def table(prefix,age):
            rem = r-sum(u*a**(-h) for h,u in prefix)
            assert rem>0
            cost=sum(h*u*a**(-h) for h,u in prefix)+age*rem
            assert factor*cost > q
            rows.append(cost)
        if p == 1 and q == a*b:
            check([],3)
            assert 2*a**(-3)>r+slack
            table([],4)
            for u in (1,b):
                check([(3,u)],6)
                table([(3,u)],6)
        else:
            assert 2*a**(-2)>r+slack
            table([],3)
            for u in (1,b):
                if p==1 and u==b:
                    rem=check([(2,b)],9)
                    assert 2*a**(-9)>rem+slack
                    table([(2,b)],10)
                    for d in (1,b):
                        check([(2,b),(9,d)],12)
                        table([(2,b),(9,d)],12)
                else:
                    age=5 if p==b and q==a else 7
                    check([(2,u)],age)
                    table([(2,u)],age)
        bound = Q(next(lower),10000)
        assert min(rows) > bound and bound*factor > q
        print('min age cost',float(min(rows)), 'after factor',float(min(rows)*factor))
print('Threshold',a/b,float(a/b))
