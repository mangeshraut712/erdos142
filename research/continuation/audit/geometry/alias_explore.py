from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from math import comb

def uniform_denominators(n,h):
    from check_jets import row,vp
    H=None
    out=[[] for i in range(5)]
    for j in range(n):
        M=Matrix([row(n,j,h*t) for t in range(n-j)]).T
        A=M if not H else H.row_join(M)
        H=hermite_normal_form(A)
        if j+1==n: break
        v=H.inv()*Matrix(row(n,j+1,0))
        for i,p in enumerate([2,3,5,7,11]):
            out[i].append(max(vp(int(x.q),p) for x in v))
    print(n,h,out)

if __name__=='__main__':
    for n,h in ((13,1),(21,1),(21,2),(21,6),(33,1),(33,2)):
        uniform_denominators(n,h)
