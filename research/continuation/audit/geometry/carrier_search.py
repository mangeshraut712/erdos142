from wordscan import *
from functools import reduce

def periodset(words,h):
 return {tuple(v[:h]) for v in words if period(v)==h}

def describe(D,w,stop=24):
 for i in range(D+2,stop+1):
    G=allwords(D,i,w)
    ops={p:periodset(G,p) for p in set(map(period,G))}
    unsolved=1000 in ops
    if not unsolved:
        # each word both in a periodic orbit and determines a unique successor
        v0={x[:-1] for x in G}
        v1={x[1:] for x in G}
        if len(v0)==len(v1)==len(G) and v0==v1:
            print('ok',D,w,'n',i,'N',len(G),[(p,len(z)) for p,z in ops.items()],flush=True)
            return i,G
    if i==stop:
        print('end',D,w,i,len(G),'nonperiod',len(ops.get(1000,[])),flush=True)
        return None
if __name__=='__main__':
 for d,w in [(2,F(2,5)),(2,F(1,2)),(2,F(3,5)),(4,F(1,9)),(4,F(25,144)),(4,F(1,5)),(4,F(1,4)),(8,F(1,81))]:
    describe(d,w,stop=19)
