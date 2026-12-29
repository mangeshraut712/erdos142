"""Adjacent cycles with prescribed shared extension heights."""
from math import isqrt
for q in range(5,410,24):
    if any(q%i==0 for i in range(2,isqrt(q)+1)): continue
    orbit=[1]
    while True:
        t=orbit[-1]*3*pow(2,-1,q)%q
        if t==1:break
        orbit.append(t)
    r=len(orbit)
    if r<4:continue
    z=[(-d)%q+q*(10**(i+2)+1-((-d)%q)%2) for i,d in enumerate(orbit)]
    b=[q*(1+2*(i%2)) for i in range(r)]
    if r%2:b[-1]=5*q
    x=[2*y-q+h for y,h in zip(z,b)]
    A=set(x+z+[q])
    assert len({y%q for y in A})==2*r+1
    assert all(2*y-u not in A for y in A for u in A if y!=u)
    allrows=set()
    for i in range(r):
        j=(i+1)%r
        a=x[j]+z[i]-2*x[i]
        c=x[i]+z[i]-2*z[j]
        assert a+b[i]+c==b[j]
        assert len({abs(a),abs(c),b[i]})==3
        assert all(h%q==0 and h%2 for h in (a,c,b[i]))
        assert x[i]%2==0 and z[i]%2==1
        for leaf in (x[j],z[j],q):
            allrows.add(frozenset((x[i],z[i],leaf)))
    assert len(allrows)==3*r
    print(q,r,len(set(b)),r-len(set(b)))
