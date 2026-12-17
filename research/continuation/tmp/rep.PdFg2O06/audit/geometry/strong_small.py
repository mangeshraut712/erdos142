from functools import cache
def maxset(n,strong=False,cyc=None):
    table=[[0]*n for j in range(n)]
    for a in range(n):
        for b in range(a+1,n):
            if b==a+1 and strong:
                table[a][a]|=1<<b
            for c in range(b+1,n):
                if abs(a+c-2*b)<=int(strong) or (cyc and any((a+b+c-3*x)%cyc==0 for x in (a,b,c))):
                    table[a][b]|=1<<c
    best=[]
    def rec(rem,stack):
        nonlocal best
        if len(stack)>len(best):
            best=stack[:]
        while rem.bit_count()+len(stack)>len(best):
            j=rem & -rem
            b=j.bit_length()-1
            rem^=j
            block=table[b][b]
            for a in stack:block|=table[a][b]
            stack.append(b)
            rec(rem & ~block,stack)
            stack.pop()
    rec((1<<n)-1,[])
    return best
if __name__=='__main__':
    for n in range(1,43):
        a=maxset((n+1)//2)
        b=maxset(n,True)
        print(n,len(a),len(b),b,flush=True)
