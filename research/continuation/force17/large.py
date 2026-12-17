# Distinct translates by 5 times ternary 0-1 words. Low second difference
# bounded by 4 hence 0. High triple must be constant by reduction modulo 3.
import numpy as np
import math
for d in (10,11,12):
    A=[0]
    for _ in range(d):A=A+[x+3**_ for x in A]
    U=np.array([5*x+y for x in A for y in range(3)],dtype=np.int64)
    n=int(max(U))+1
    p=next(i for i in range(2*n+1,4*n,2) if all(i%j for j in range(3,math.isqrt(i)+1,2)))
    z=len(U)
    D=(n+2*((n-1)**2//4))/n**3-(z+2*len(A))/z**3
    b=D/(1/z+1/math.sqrt(n*z)+1/n)
    M=math.ceil(4*math.pi/b)
    assert 2<=M<=p
    f=np.zeros(p)
    f[U]=1
    F=np.fft.fft(f)/z
    assert abs(np.sum(F**2*F[(-2*np.arange(p))%p])-p*(z+2*len(A))/z**3)<1e-8
    f[:n]=1
    G=np.fft.fft(f)/n
    a=int(np.argmax(abs(F[1:]-G[1:])))+1
    J=M*((a*U)%p)//p
    probs=np.bincount(J,minlength=M)/z
    ref=np.bincount(M*((a*np.arange(n))%p)//p,minlength=M)/n
    good=probs>ref
    assert abs(F[a]-G[a])>=b and probs[good].sum()-ref[good].sum()>=b/4
    print('ternary',d,n,p,z,M,'forced bins checked')
