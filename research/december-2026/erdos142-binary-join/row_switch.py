from functools import lru_cache
def rows(n,k):
    end=[[sum(1<<(i-d*j) for j in range(1,k)) for d in range(1,i//(k-1)+1)] for i in range(n)]
    best=[]
    def visit(i,x,s):
        if best and n-i+s<best[0].bit_count():return
        if i==n:
            if best and s>best[0].bit_count():best.clear()
            best.append(x)
            return
        if all(x&e!=e for e in end[i]): visit(i+1,x|1<<i,s+1)
        visit(i+1,x,s)
    visit(0,0,0)
    return [sum(1<<(2*i) for i in range(n) if x>>i&1) for x in best]
def run(n,k):
    A=rows(n,k)
    edges=[sum(1<<(x+i*d) for i in range(k)) for d in range(1,2*n,2) for x in range(2*n-(k-1)*d)]
    def words(x):return tuple(e for e in edges if e&x==e)
    @lru_cache(None)
    def cover(W):
        if not W:return 0
        x=W[0]
        return 1+min(cover(tuple(e for e in W if not e&v)) for v in (1<<i for i in range(x.bit_length()) if x>>i&1))
    cost=min(len(words(a|2*b)) for a in A for b in A)
    out={}
    for a in A:
        for b in A:
            W=words(a|2*b)
            if len(W)==cost:out[cover(W)]=(a,b)
    if n<=14:
        G=2*A[0].bit_count()-rows(2*n,k)[0].bit_count()
        if min(out)>G:
            alt=min((cover(words(a|2*b)),len(words(a|2*b)),a,b) for a in A for b in A)
            print('loss',k,n,G,cost,min(out),alt,flush=True)
    if len(out)>1:
        print(k,n,len(A),cost,out,flush=True)
if __name__=='__main__':
    for k in range(3,7):
        for n in range(k,21):run(n,k)
