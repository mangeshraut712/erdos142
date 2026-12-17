"""Rigorous extra credit from the high-slice variant of cut 1.
All quantities use exact Fractions, with the new proof multiplier mu.
The input core is the already certified piecewise bilinear difference.
"""
from fractions import Fraction as F
from pathlib import Path
import json, os
assert __debug__
S = 10**9
def check_inactivity(knots):
    # y=(r,t) has t>=.44, r<=(t-.176)/1.169.
    # Every listed plane has nonnegative r-slope.
    # On this edge all plane gaps are affine in t.
    gaps=[]
    for t in [F('.44'),F('.5')]:
        r=(t-F('.176'))/F('1.169')
        D=F('1.414')*t-F('.436')
        for knot, rows in knots:
            for a,b,c in rows:
                assert b>=0
                gaps.append(D-(a+b*r+c*t)/10**6)
    assert min(gaps)>0
    return min(gaps)

def exact_credit(core,rate):
    mu=F(rate,10**6)+F(1,10**9)
    # h=1.436-1.414t. Active cuts are all old grid intervals
    # with .022<=h<.19168, up to the discarded boundary gaps.
    def h(t): return F('1.436')-F('1.414')*t
    assert h(F('.88'))==F('.19168') and h(F(1))==F('.022')
    def P(h): return (h-F('.00002'))/(F('.784')-F('.697')*h)
    def G(h,x): return (F('.284')+F('.035')*h)*x*x/2+F('.22')*x**3+F(11,240)*x**4
    def exact_primitive(j,k):
        # Core row j=0..200 for parameter j/100-1. Argument k in [0,1000000].
        i,z=divmod(k,1000)
        row=[int(v) for v in core[j,:1001]]
        base=F(sum(row[:i])+sum(row[1:i+1]),2000)
        if z: base+=F(z*((2000-z)*row[i]+z*row[i+1]),2*10**9)
        return base
    def removal(row,start):
        j,q=divmod(row,10)
        t=[]
        for n in [100+j,100+j+1] if q else [100+j]:
            t.append((exact_primitive(n,1000000)-exact_primitive(n,start))/2)
        return t[0] if q==0 else ((10-q)*t[0]+q*t[1])/10
    result=F(0)
    parts=[]
    for i in range(880,1000):
        t,u=F(i,1000),F(i+1,1000)
        hlo,hhi=h(u),h(t)
        # The numerator G_h(x)-G_h(x-p) increases with h, x and p.
        x=F('.38097')-F('1.097')*hhi-F('.08')*u
        p=F('.216')-F('.8')*hhi
        assert F(0)<p<x<F('.33')
        gain= S*P(hlo)*(G(hlo,x)-G(hlo,x-p))/(8*mu)
        start=10**6*(1-hhi)
        assert start.denominator==1
        cost=max(removal(i,int(start)),removal(i+1,int(start)))
        assert gain>cost
        width=1+(t-F('.676'))/F('1.169')
        part=(gain-cost)*width/(16000*mu)
        result+=part
        parts.append(part)
    return result,parts

if __name__=="__main__":
    import lower
    import numpy as np
    print("margin", check_inactivity(lower.KNOTS))
    for rate in [560675,560676]:
        lower.RATE=rate
        core=(lower.supplements(0)*1000000+rate-1)//rate
        g,v=exact_credit(core,rate)
        print("rate",rate,"floor",g//1,"partwise floor(1e4*)",sum(x*10000//1 for x in v),"min/max", min(v)//1,max(v)//1)
