"""Finite search for a quarter-fiber sumset estimate. Exploratory only."""
def search(n):
    full=(1<<n)-1
    def roll(X,i):
        i%=n
        return (X<<i)&full | (X>>(n-i))
    def bits(X):
        while X:
            u=X&-X;X-=u
            yield u.bit_length()-1
    pairs=0;maxval=-2*n;best=None
    for D in range(1,1<<n,2):
        d=D.bit_count()
        if d>n//2 or any(roll(D,i)<D for i in range(1,n)):continue
        A=0
        for i in bits(D):A|=roll(D,i)
        T=A|roll(A,1)|roll(A,-1)
        C=sum((1<<i) for i in range(n) if not ((T>>(2*i%n))&1))
        if min(n//2,C.bit_count())+d<=n/2:continue
        Z=D|roll(D,1)
        G=[roll(Z,i) for i in range(n)]
        def rec(B,U,J):
            nonlocal maxval,pairs,best
            b=B.bit_count()
            if b+d>n/2:
                score=2*(b+d)-U.bit_count()
                pairs+=1
                if score>maxval:
                    maxval=score;best=([*bits(B)],[*bits(D)],U.bit_count())
            if b>=n//2 or 2*(min(n//2,b+J.bit_count())+d)-U.bit_count()<=maxval:return
            while J:
                j=J&-J;J-=j
                k=j.bit_length()-1
                if k>=n//2 and not (B&((1<<(n//2))-1)):continue
                rec(B|j,U|G[k],J)
        rec(0,0,C)
    return pairs,maxval/n,best
if __name__=='__main__':
    import sys
    for n in range(4,int(sys.argv[1])+1,2):print(n,*search(n),flush=True)
