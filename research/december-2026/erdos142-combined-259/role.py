"""Search for sharpness on one-representative restrictions of actual maxima."""
from verify import *
from math import factorial,gcd
def search():
    for path in ['triple.log','four.log']:
        best=0
        for k,n,_,mask,*_ in completed('sample/'+path)[0]:
            A=[x for x in range(n) if mask>>x&1]
            for q in range(5,2*n//(2*max(1,best)+1)+1,2):
                if gcd(q,factorial(k-1))!=1:continue
                D=defaultdict(lambda:defaultdict(list))
                for t in range(1,2*n//q+1,2):
                    for w in words(A,2*n,k,t*q):
                        if len(set(x%q for x in w))<k:continue
                        for p in combinations(sorted(w),2):D[p][t].append(w)
                for p,d in D.items():
                    if len(d)<=best:continue
                    for l in range(min(k,len(d)),best,-1):
                        if l<=best:break
                        for T in combinations(d,l):
                            for W in product(*(d[t] for t in T)):
                                Y=sorted(set().union(*W))
                                if len(Y)!=len(set(y%q for y in Y)):continue
                                if l>best:
                                    best=l
                                    print(k,n,q,A,p,T,W,Y,flush=True)
            if best==k:break
if __name__=='__main__':search()
