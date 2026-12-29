def sites(A):
    while A:
        i=A&-A; yield i.bit_length()-1; A-=i
def prog(n,k):
    return [sum(1<<(x+d*i) for i in range(k)) for x in range(n) for d in range(1,(n-x-1)//(k-1)+1)]
def inside(F,A):return [f for f in F if f&A==f]
