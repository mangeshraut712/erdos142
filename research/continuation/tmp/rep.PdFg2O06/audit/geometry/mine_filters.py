"""Find short integer filter lists. The resulting certificate is standalone.

For n consecutive sites any D+2 of them give a Vandermonde annihilator
for degree ≤D. Dividing by (z−1)^(D+1) gives a constraint on the carry
word. The search chooses just enough such rows to induce a short graph.
Neither search optimality nor any floating-point result is used in proof.
"""
from math import comb
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from wordscan import constraints,lift
import sys

STAGES=[(2,7,2,5),(2,23,3,5),(2,39,7,10),
        (4,9,1,9),(4,17,1,4),(8,13,1,81),(8,17,1,50),
        (8,17,1,32),(8,18,1,25)]
def filters(D,n,numer,den):
    w=F(numer,den)
    bound=(2**D*numer-1)//den
    G={()}
    rows=[]
    for k in range(D+2,n+1):
        s=k-D-1
        allowed=set()
        if s==1:
            G={(v,) for v in range(-bound,bound+1)}
            continue
        J,C=constraints(D,k)
        norm=abs(C).sum(axis=1)//2
        # express the constraints on carry words
        B=np.zeros((len(C),k),dtype=np.int64)
        B[np.arange(len(C))[:,None],J]=C
        H=np.array([lift([0]*i+[1]+[0]*(s-i-1),D) for i in range(s)],dtype=np.int64)
        R=B@H.T
        scale=den*bound*max(abs(R).sum(axis=1))
        assert int(scale)<2**61
        norm=numer*norm
        E=np.array([V+(j,) for V in sorted(G)
                for j in range(-bound,bound+1) if V[1:]+(j,) in G],dtype=np.int64)
        # max values for one constraint at a time, in bounded chunks
        def violations(E):
            for i in range(0,len(E),96):
                L=E[i:i+96]
                yield i,abs(L@R.T)*den>=norm
        keep=[]
        for i,U in violations(E):
            keep.extend(np.flatnonzero(~np.any(U,axis=1))+i)
        G=set(tuple(x) for x in E[keep].tolist())
        tocut=np.ones(len(E),dtype=bool)
        tocut[keep]=False
        F0=E[tocut]
        # bounded precomputation, at most 40 MB of booleans
        if len(F0)*len(R)<40_000_000:
            Test=[x for i,x in violations(F0)]
            Test=np.concatenate(Test) if Test else []
        else:Test=None
        while len(F0):
            if Test is None:
                votes=sum(np.count_nonzero(U,axis=0) for i,U in violations(F0))
            else:votes=np.count_nonzero(Test,axis=0)
            a=int(np.argmax(votes))
            assert votes[a]>0
            Z=R[a]
            miss=abs(F0@Z)*den<norm[a]
            F0=F0[miss]
            if Test is not None:Test=Test[miss]
            rows.append(tuple(int(v) for v in Z))
        if len(C)>5000:constraints.cache_clear()
    print(D,n,w,'rows',len(rows),'words',len(G),flush=True)
    return rows

if __name__=='__main__':
    data=[]
    for params in STAGES:
        v=filters(*params)
        data.append(' '.join(str(x) for x in (*params,len(v))))
        data.extend(' '.join(str(x) for x in [len(u),*u]) for u in v)
    Path('arc_filters.txt').write_text(str(len(STAGES))+'\n'+'\n'.join(data)+'\n')
