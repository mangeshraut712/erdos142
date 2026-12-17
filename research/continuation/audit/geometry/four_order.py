"""Exact test of parity-clique pressure on small 4-torsion grids."""
def optimum(d):
    n=2**d
    m=2**n
    cl=[0]*m
    for mask in range(1,m,2):
        A=[i for i in range(n) if mask>>i&1]
        diff=0
        for a in A:
            for b in A: diff|=1<<(a^b)
        cl[diff]=max(len(A),cl[diff])
    for mask in range(1,m,2):
        cl[mask]=max([cl[mask]]+[cl[mask^(1<<i)] for i in range(1,n) if mask>>i&1])
    score=[(0,0)]*m
    for mask in range(1,m):
        best=(0,0)
        A=[i for i in range(n) if mask>>i&1]
        for a in A:
            h=sum(1<<(a^b) for b in A)
            best=max(best,(score[mask^(1<<a)][0]+cl[h],a))
        score[mask]=best
    mask=m-1
    opt=score[mask][0]
    order=[]
    while mask:
        a=score[mask][1]
        order.append((a,score[mask][0]-score[mask^(1<<a)][0]))
        mask^=1<<a
    return opt,list(reversed(order))
for i in range(1,5):print(i,optimum(i))
