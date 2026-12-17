#!/usr/bin/env python3
"""Exact scalar identities appearing in the ensemble discussion."""
from fractions import Fraction as F
from itertools import product
import json
n=m=0
for p,c,k,t,v in product((F(1),F(3)),(F(0),F(1,3),F(-1,5)),
                         (F(2),F(4)),(F(1,20),F(1,100)),(F(1,2),F(3,4),F(1))):
    var=k-4*t*v
    assert p*var>=c*c
    plus=p+var+2*c+4*t*(1+v)
    minus=p+var-2*c+4*t*(1+v)
    assert c==(plus-minus)/4
    assert k==(plus+minus)/2-p-4*t
    assert var-c*c/p+4*t*v==k-c*c/p
    n+=1
for v0,theta,b,u in product((F(1,2),F(2,3)),(F(1,100),F(1,1000)),
                              (F(1,10),F(1,1000)),tuple(F(i,40) for i in range(11))):
    t=b*theta
    v=v0+t*u
    rw=t/2+v-v0
    ew=v0-2*theta+t/2
    assert ew+rw==v-2*theta+t
    assert 0<t/2<=rw<=3*t/4<t
    assert (v0-2*theta)+(v-v0)==v-2*theta
    m+=1
print(json.dumps(dict(status='passed',cancellations=n,offset_splits=m),indent=2))
