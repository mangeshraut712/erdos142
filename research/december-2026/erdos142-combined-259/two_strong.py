from verify import *
def cap(A,n,k,q,s):
    I,X,F,*L=families(A,n,k,q)
    if len(F)>40:return None
    vals=[]
    for j in range(4):
        for T in combinations([1,3,5],j):
            E=[e for e in F if e[0] in T]
            if len(E)>24:v=mip(E)
            else:v=dp(E)
            vals.append((s*(3-j)+v,T))
    return min(vals)
def show(A,n):
    return [x for x in range(n) if A>>x&1]
def check():
    for path in ['triple.log']:
        data,r=completed(path)
        for n in range(16,26):
            raw=[(X,p) for k,m,q,X,ni,nx,p in data if m==n]
            for s in [3,4,2]:
                bad=[];good=[]
                for mask,p in raw:
                    if min(p[3:])<s:continue
                    if p[2]<3*s:good.append(mask)
                    else:
                        v=cap(show(mask,n),n,3,3,s)
                        if v and v[0]==3*s:bad.append(mask)
                        elif v:good.append(mask)
                for X,Y in combinations(bad,2):
                    if (X^Y).bit_count()!=4:continue
                    for F in good:
                        if F & ~(X|Y) or (X&Y)&~F:continue
                        cand=cap(show(F,n),n,3,3,s)
                        if not cand:continue
                        print('found',n,s,show(X,n),show(Y,n),show(F,n),cand)
                        return
check()
