from fractions import Fraction as Q
def f(r):
    return (8*r*r-3)/5 if r>=1 else 0
def gain(r):
    return f(r)-f(r/3)-2*f(2*r/3)
for i in range(12001):
    r=Q(i,1200)
    assert gain(r)>=int(r>=1)
assert gain(Q(1))==gain(Q(3,2))==1 and gain(Q(3))==Q(6,5)
assert Q(1,3)**3+2*Q(2,3)**3==Q(17,27)
print('12001 grid values and exact breakpoint equalities passed')
