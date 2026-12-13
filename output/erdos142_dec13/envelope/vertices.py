"""Vertex verification for the new three-coordinate region.
All comparisons use rational numbers. No optimizer needed.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
assert __debug__
B=10**6
KNOTS=json.loads(Path(__file__).with_name("planes.json").read_text())
def val(form,x,t):return (form[0]+form[1]*x+form[2]*t)/B
def E(fs,x,t):return max(val(f,x,t) for f in fs)
def U(x):return F(676,1000)+F(1169,1000)*x
def V(t):return F(564,1000)+F(1414,1000)*t
def D(t):return max(0,V(t)-1)
def sub(f,g):return tuple(a-b for a,b in zip(f,g))
def vertices(edges,forms):
    # Each edge is (A,B,C), A+Bx+Ct nonnegative. Add break lines.
    lines=edges+[sub(f,g) for f,g in combinations(forms,2)]
    for (a,b,c),(d,e,f) in combinations(lines,2):
        det=b*f-c*e
        if not det:continue
        x=F(c*d-a*f,det)
        t=F(a*e-b*d,det)
        if all(a+b*x+c*t>=0 for a,b,c in edges):
            yield x,t
SQ=[(0,1,0),(1,-2,0),(0,0,1),(1,0,-2),(324,-1169,1000)]
def verify():
    assert KNOTS[0][0]==0 and KNOTS[-1][0]==B//2
    nodes=[(500,156,132),(567,74,163),(643,0,167),(757,0,0),(1000,0,0)]
    check=0
    min_gap=F(10)
    limits=[F(100),F(-100)]
    for g,fs in KNOTS:
        assert all(-2*B<=a<=B and 0<=b<=B and -2*B<=c<1414000 for a,b,c in fs)
        for x,t in vertices(SQ,[]):
            assert E(fs,x,t)<=V(t)-F(g,B) and E(fs,x,t)<F(9,10)
        for x in [F(0),F(1,2)]:
            assert E(fs,x,F(1,2))<=D(F(1,2))
        for i,j,k in nodes:
            x=F(i,1000)
            t=U(x)-1+F(j,1000)
            w=F(k,1000)
            u=t+F(k,1568)
            assert F(2,5)<=t<=u<1 and D(t)>0 and D(t)+w<1
            assert E(fs,x,t)<=D(t)+w and E(fs,x,u)<=D(u)
        domain=SQ[:3]+[(68,-30,-100),SQ[4],(324,1169,-1000)]
        # z at either endpoint or the kink of D
        for label in ['left','right','kink']:
            for side in ['low','high']:
                if label=='kink' and side=='low':continue
                ext=domain.copy()
                sign=1 if side=='high' else -1
                k=F(436,1414)
                if label=='left':
                    ext.append((sign*(F(676,1000)-k),-sign*F(1169,1000),0))
                if label=='right':ext.append((sign*(1-k),0,-sign))
                if label=='kink':
                    ext.extend([(k-F(676,1000),F(1169,1000),0),(1-k,0,-1)])
                for x,t in set(vertices(ext,fs)):
                    a={'left':U(-x),'right':1-t,'kink':k}[label]
                    r=(a-F(676,1000))/F(1169,1000)
                    assert r>=-x and U(r)==a and a+t<=1
                    gap=E(fs,x,t)+D(a)-2*E(fs,(x+r)/2,(t+a)/2)
                    min_gap=min(min_gap,gap)
                    assert gap>=F(2,B),(g,label,x,t,r,a,gap)
                    check+=1
    for (g,fs),(h,ps) in zip(KNOTS,KNOTS[1:]):
        assert g<h
        fs=fs+[(0,0,0),(-436000,0,1414000)]
        ps=ps+[(0,0,0),(-436000,0,1414000)]
        verts=set(vertices(SQ,fs+ps))
        slopes=[(E(ps,x,t)-E(fs,x,t))*B/(h-g) for x,t in verts]
        limits=[min(limits[0],min(slopes)),max(limits[1],max(slopes))]
    assert -2<limits[0]<=limits[1]<2,limits
    return dict(min_transfer_gap=str(min_gap),tests=check,slopes=list(map(str,limits)))
if __name__=="__main__":print(json.dumps(verify(),indent=2))
