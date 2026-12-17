"""Exact rational support and volume calculations for the fourth-coordinate strip.

All rows are in units 10^-6. The cell arithmetic is integer even for the
upper bound on V_* since the spatial grid divides 1000.
"""
from fractions import Fraction as F
from itertools import combinations
import numpy as np

ROWS=((-19340,573763,647914,-2182716,467300),
      (334950,566590,-564680,-7687500,460000))
def determinant(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])+
            a[1]*(b[2]*c[0]-b[0]*c[2])+
            a[2]*(b[0]*c[1]-b[1]*c[0]))
def evaluate(row,point):
    return sum(a*x for a,x in zip(row,point))
def vertices(rows):
    # a+b*r+c*t+d*s>=0, Cramer's rule in homogeneous coordinates
    out=set()
    for basis in combinations(rows,3):
        u,r,t,s=zip(*basis)
        d=determinant(r,t,s)
        if d==0:continue
        x=(d,-determinant(u,t,s),-determinant(r,u,s),-determinant(r,t,u))
        if all(evaluate(v,x)*d>=0 for v in rows):
            out.add(tuple(F(a,d) for a in x))
    assert out
    return out
def support():
    common=[(0,1,0,0),(1,-1,0,0),(0,0,1,0),(1,0,-1,0),
            (324,-1169,1000,0),(0,0,0,1),(436,0,-1414,1000),(564,0,1414,-1000)]
    square=common+[(1,-2,0,0),(1,0,-2,0)]
    external=[(1,2,0,0),(1,-1,0,0),(-676,-1169,1000,0),(1,0,-1,0),
              (0,0,0,1),(436,0,-1414,1000),(3,0,0,-1)]
    groups={
        'right':common+[(-1,2,0,0),(-166481,-370778,161750,10**6)],
        'late':common+[(1,-2,0,0),(-1,0,2,0)],
        'sigma':square+[(-3,0,0,8)],
        'weak':square+[(3,0,0,-8),(-64,0,-1414,1000)],
        'high':square+[(-44,0,100,0),(-176,-1169,1000,0)],
        'external':external,
        'ceil':square,
    }
    out={}
    for k,h in groups.items():
        pts=vertices(h)
        height=lambda x:evaluate((492000,0,-80000,1497000),x)
        if k=='ceil':
            slack=min(height(x)-max(evaluate(row,x),row[-1]) for x in pts for row in ROWS)
        else:
            slack=min(-evaluate(row,x) for x in pts for row in ROWS)
        assert slack>0,(k,slack)
        out[k]={'points':len(pts),'scaled_slack':str(slack)}
    return out
def volume(rate=560679):
    m,q=200,5
    t=np.arange(m//2,dtype=np.int64)[:,None]*q
    s=np.arange(m//4,dtype=np.int64)[None,:]*q
    v=492000+1497*(s+q)-80*t
    assert v.max()<2*460000-4
    total=count=top=0
    for r in range(0,500,q):
        ok=(t*1000>=1169*(r+q)-324000)&(s*1000>=1414*(t+q)-436000)
        h=np.zeros_like(v)
        for a,b,c,d,g in ROWS:
            assert b>=0>d
            p=(a*1000+b*r+c*(t+(c<0)*q)+d*(s+q))//1000
            assert -3000000<p.min() and p.max()<700000
            h=np.maximum(h,(p*(2*g-v-4)-4*g)//(2*g-p))
        h[~ok]=0
        assert h.max()<=500000
        count+=int((h>0).sum())
        top=max(int(h.max()),top)
        # Integrate 0.276-0.081*s_hi+1.46*eta on [0,h/10^6].
        mass=h*(27600000-8100*(s+q)+73*h)
        assert 500000*(27600000+73*500000)*50<2**63
        total+=sum(map(int,mass.sum(axis=1)))
    low=total*10**13//(m**3*256*(rate*1000+1)**2)
    assert low>=5800
    return dict(cells=count,height=top,volume_numerator=total,floor=low)
def profile(X):
    i=np.arange(26,dtype=np.int64)[:,None] # s=i/100
    j=np.arange(501,dtype=np.int64)[None,:] # eta=j/1000
    v=int((X[100:126,:501]-(276000000-810000*i+1460000*j)).min())
    assert v>0
    return v
if __name__=='__main__':
    print(support())
    print(volume())
