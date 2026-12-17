"""Exploration of finite no-crossing interval maps. All widths rational."""
import z3 as z
from itertools import combinations_with_replacement, permutations
def placement(J,N=11):
    t=[z.Real("s%d"%i) for i in range(len(J))]
    y=[(u+t[i],v+t[i]) for i,(u,v) in enumerate(J)]
    S=z.Solver()
    for u,v in y:
        S.add(u>=0,v<=N)
    for i,j in combinations_with_replacement(range(len(J)),2):
        if i<j:
            S.add(z.Or(y[i][1]<=y[j][0],y[j][1]<=y[i][0]))
        for k in range(len(J)):
            if i==k==j:
                continue
            S.add(z.Or(t[i]+t[j]==2*t[k],y[i][0]+y[j][0]>=2*y[k][1],y[i][1]+y[j][1]<=2*y[k][0]))
    if S.check()!=z.sat:
        return None
    m=S.model()
    return [m[u] for u in t]
def split(U,j,lo,hi):
    return U[:j]+[(U[j][0],hi),(lo,U[j][1])]+U[j+1:]
if __name__=="__main__":
    U=[(2*i,2*i+1) for i in range(4)]
    for j in range(2):
        for i in range(10):
            J=split(U,j,2*j+i/10,2*j+(i+1)/10)
            print(j,i,placement(J),flush=True)

