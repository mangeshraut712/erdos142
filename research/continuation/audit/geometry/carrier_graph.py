from wordscan import *
from collections import Counter
from periodic import residual

def core(T,compact=False):
    size=0
    while True:
        X={u[:-1] for u in T}
        Y={u[1:] for u in T}
        S={u for u in T if u[:-1] in Y and u[1:] in X}
        if len(S)==len(T):
            break
        size+=1;T=S
    if not(len(T)==len(X)==len(Y)):return None, size
    return T,size

def profile(D,k,w):
    G=allwords(D,k,w)
    T,r=core(set(G))
    if not T:
        print(D,k,w,'words',len(G),'h',r,'no cycle',flush=True)
        return
    proj={}
    for t in T:
        l=period(t)
        if l<1000:
            R=residual(t[:l],D)
            a=max(R)-min(R)
            proj[l]=min(proj.get(l,F(1)),a)
        else:proj[l]=F(1)
    print(D,k,w,'words',len(G),'core',len(T),'h',r,'periods',{k:str(v) for k,v in proj.items()},flush=True)
if __name__=='__main__':
 for w in [F(337,20736), F(1,50),F(1,40),F(1,32),F(1,25)]:
    for k in [15,16,17]:
       profile(8,k,w)
