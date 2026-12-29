from row_switch import rows
def check(n,k):
    R=rows(n,k)
    g=R[0].bit_count()
    mixed=[sum(1<<(x+j*d) for j in range(k)) for d in range(1,2*n,2) for x in range(2*n-(k-1)*d)]
    even=sum(1<<(2*i) for i in range(n))
    def capacity(a):
        forbid=[(e&~even)>>1 for e in mixed if e&even&a==e&even]
        end=[[] for _ in range(n)]
        for f in forbid:
            end[(f.bit_length()-1)//2].append(f)
        for i in range(n):
            end[i]+=[sum(1<<(2*(i-j*d)) for j in range(k)) for d in range(1,i//(k-1)+1)]
        best=0
        def visit(i,b,s):
            nonlocal best
            if s+n-i<=best:return
            if i==n:
                best=s
                return
            v=b|1<<(2*i)
            if all(v&f!=f for f in end[i]):visit(i+1,v,s+1)
            visit(i+1,b,s)
        visit(0,0,0)
        return best
    B=[capacity(a) for a in R]
    if n<=14 or k==3 and n<=18:
        r=rows(2*n,k)[0].bit_count()
        if r>g+max(B):print(k,n,g,len(R),min(B),max(B),r,flush=True)
if __name__=='__main__':
    for k in range(3,7):
        for n in range(k,19 if k==3 else 15):check(n,k)
