"""Full outer orbits at prime moduli, with the actual lifted midpoint heights."""
from itertools import count
for q in (101,103,107,109,113,127,131,137,139,149):
    d=1
    orbit=[]
    while min(d,q-d) not in orbit:
        orbit.append(min(d,q-d))
        d=3*d%q
    end=d
    assert d in (1,q-1)
    # Representatives +d and -d+q are opposite parity, with common midpoint 0.
    A={0:0}
    for d in orbit:
        A[d]=d
        A[-d%q]=q-d
    heights=set()
    for i,d in enumerate(orbit):
        x,z=A[d],A[-d%q]
        u,v=A[3*d%q],A[-3*d%q]
        assert {u,v}=={orbit[(i+1)%len(orbit)],q-orbit[(i+1)%len(orbit)]}
        assert (2*x-z-u)%q==(2*z-x-v)%q==0
        heights.add(abs(x+z))
    assert heights=={q}
    if end==q-1:
        print(q,len(orbit),"reversed")
        continue
    orbit=[pow(3,i,q) for i in range(len(orbit))]
    # A free lift with all three heights distinct per pair.
    # Signs rotate around a common center whose midpoint heights alternate.
    B={0:0}
    for i,d in enumerate(orbit):
        B[d]=d+q*(10**(i+1)+d%2)
        B[-d%q]=q*(1+2*(1 if i==len(orbit)-1 and i%3==0 else i%3))-B[d]
    assert all(2*y-x not in B.values() for x in B.values() for y in B.values() if x!=y)
    mids=set()
    for d in orbit:
        x,z=B[d],B[-d%q]
        u,v=B[3*d%q],B[-3*d%q]
        h={abs(x+z),abs(u+z-2*x),abs(v+x-2*z)}
        assert len(h)==3 and all(t%q==0 and t%2 for t in h)
        mids.add(abs(x+z))
    assert len(mids)==3
    print(q,len(orbit),len(heights),len(mids))
