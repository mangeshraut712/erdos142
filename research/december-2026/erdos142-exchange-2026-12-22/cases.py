from pairs import *
import sys
def possible(L,m):
    # (j-i)sqrt(E_m) <= (j-m)sqrt(E_i)+(m-i)sqrt(E_j)
    for i in range(m):
        for j in range(m+1,len(L)):
            a=(j-i)**2*L[m][0]
            b=(j-m)**2*L[i][0]
            c=(m-i)**2*L[j][0]
            if a>b+c and (a-b-c)**2>4*b*c:return False
    return True
def cases(start,end):
    for n,m,e,l,u,Z in samples(end):
        if n<start:continue
        v=witness2(T[n],m)
        assert possible(T[n],m)==bool(v),(n,m,e,l,u)
        p,q=(v.numerator,v.denominator) if v else (0,1)
        for a,b in combinations(Z,2):
            print(n,m,e,a,b,p,q)
if __name__=='__main__':cases(*map(int,sys.argv[1:]))

