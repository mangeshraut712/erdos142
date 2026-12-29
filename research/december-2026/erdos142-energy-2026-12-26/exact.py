# Exact arithmetic instantiation of AK.3 on dyadic plateaus.
for j in (2,3,4,8,16):
    i=32*j+4
    N=1<<(i*i-1)
    L=1<<(i*i-i)
    K=1<<(i//2-5)
    Q=4*K
    assert (i-1)**2+((i-1)**2-1).bit_length()<=i*i-i
    assert N>=4*Q*Q*(L+K)
    m=(N>>j)+2
    assert 2*m<=N
    assert Q*m*(N-m)>192*9*N*N
    print('i',i,'delta=2^(-%d)+2/N'%j,'required E squared strictly above 9')
