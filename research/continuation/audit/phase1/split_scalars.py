#!/usr/bin/env python3
"""Exact rational certificate for all scalar coefficients in SPLIT_POSTERIORS.tex."""
from fractions import Fraction as F
import json


def recurrence(x,d,b):
    x,d,b=map(F,(x,d,b))
    O=[x]
    E=[F(0)]
    row=[F(4)]
    rows=[]
    for m in range(1,10):
        E.append(2*x+2*O[m-1]-d+2*b)
        if m==9: break
        if m==1:
            O.append((3*x+3*E[m]-d+3*b)/2)
            continue
        rows.append(row)
        c=sum(row)
        assert c>1 and all(v>=0 for v in row)
        q=(c-1)*(x+E[m])-c*d+(3*c-1)*b
        for j,r in enumerate(row):
            q+=r*(O[j]+E[m-j]+O[m-1-j]+E[j+1])
        O.append(q/(2*c-1))
        cost=[O[j]+E[m-j]-O[m]+b for j in range(m)]
        u=d-O[m]-cost[0]
        assert d-O[m]==u+sum(r*(cost[j]+cost[m-1-j]-u) for j,r in enumerate(row))
        row=[(v+w+(2*(c-1) if j==0 else 0))/c
             for j,(v,w) in enumerate(zip([F(0)]+row,row+[F(0)]))]
        assert sum(row)==4-2/c
    return E,O,rows


if __name__=='__main__':
    E,O,rows=recurrence(13,42,0)
    assert O==list(map(F,["13","27/2","94/7","559/42","11267/861","108611/8610",
        "3983458/342965","22343287/2351760","462002165531/91728047040"]))
    assert E[-1]==-F(271822210789,45864023520)
    A,D,C=[recurrence(*t)[0][-1] for t in [(1,0,0),(0,-1,0),(0,0,1)]]
    assert min(A,D,C)>0 and 13*A-42*D==E[-1]<0
    c=2*D/A
    assert c>F(13,21)
    assert 3-F(13,21)==F(50,21)<F(2381,1000)
    assert F(42,13)*c/2>1
    print(json.dumps(dict(odd=list(map(str,O)),even=list(map(str,E)),
      rows=[list(map(str,v)) for v in rows],A=str(A),D=str(D),C=str(C),
      lower=str(c),gap=str(c-F(13,21))),indent=2))

