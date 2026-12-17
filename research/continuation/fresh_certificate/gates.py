"""Exact polygon checks. Variables r,a,v or b are real. Heights are in millionths."""
from fractions import Fraction as F
from pathlib import Path
assert __debug__
import re
def table(s):
    out={}
    for ln in s.splitlines():
        if ln.count("&")==7 and re.search(r"\d",ln):
            items=re.findall(r'-?\d+',ln)
            assert len(items) in [4,8]
            for i in range(0,len(items),4):
                p,A,B,C=map(int,items[i:i+4])
                out.setdefault(p,[]).append((A,B,C))
    return out
G=table(Path('../GATE_TABLE.tex').read_text())
ce=Path('../../../output/erdos142_dec13/envelopes.tex').read_text()
L=sum(table(ce.split('p&A&B&C&p&A&B&C')[1].split('end{array}')[0]).values(),[])
knots=[(500,159),(505,151),(520,130),(535,111),(540,105),(555,88),(565,77),(580,61),(600,41),(620,22),(640,4),(645,0)]
assert len(G)==8 and sum(map(len,G.values()))==49 and len(L)==31
assert min(B for rows in G.values() for A,B,C in rows)>=0
def parameters():
    with open('tmp/inputs','w') as f:
        for t in knots: print(*t,file=f)
        for p in sorted(G):
            print(p,len(G[p]),file=f)
            for t in G[p]: print(*t,file=f)
        print(119848,16795,233250,file=f)
def clip(P,fun):
    Q=[]
    for u,w in zip(P,P[1:]+P[:1]):
        a,b=fun(*u),fun(*w)
        if a>=0: Q.append(u)
        if a*b<0:
            Q.append(tuple((a*y-b*x)/(a-b) for x,y in zip(u,w)))
    return Q
def val(f,r,a):
    A,B,C=f
    return A+B*r+C*a
D=[(0,0,0),(-436000,0,1414000)]
def pieces(P,rows):
    for f in rows:
        Q=P
        for j in rows:
            if j!=f:Q=clip(Q,lambda r,a:val(f,r,a)-val(j,r,a))
        if Q: yield Q,f
U=lambda b:F(676,1000)+F(1169,1000)*b
b0=F(1,2)
unit=[(F(0),F(0)),(b0,F(0)),(b0,b0),(F(0),b0)]
basic=clip(unit,lambda r,a:a+1-U(r))
if __name__=='__main__': parameters()
def bounds():
    rows=sum(G.values(),[])
    ceilgap=min(min(563999,564000+1414000*a-p)-val(f,r,a)
                for p in G for f in G[p]+D for r,a in basic)
    assert ceilgap>=0
    left=min(val(D[1],r,a)-val(f,r,a) for f in rows
             for r in [0,b0] for a in [b0,1])
    assert left>=0
    right=10**7
    nodes=[(F(y,1000),U(F(y,1000))-1+F(z,1000)) for y,z in knots+[(1000,0)]]
    assert min(a for r,a in nodes)>F('0.4')
    for u,w in zip(nodes,nodes[1:]):
        P=[u,w,(w[0],F(1)),(u[0],F(1))]
        for Q,f in pieces(P,L+D):
            right=min(right,min(val(f,r,a)-val(g,r,a) for r,a in Q for g in rows))
    assert right>=0
    slope=0
    for t,s in zip(sorted(G),sorted(G)[1:]):
        for p,q in [(t,s),(s,t)]:
            for Q,f in pieces(basic,G[p]+D):
                slope=max(slope,max((val(g,r,a)-val(f,r,a))/abs(p-q)
                                    for r,a in Q for g in G[q]+D))
    assert slope<2
    print('ceiling slack',ceilgap,'left',left,'right',right,'max abs slope',slope)
    v1=F(436,1414)
    P=[(F(0),F(0)),(b0,F(0)),(b0,F(1)),(F(0),F(1))]
    P=clip(P,lambda r,a:a+1-U(r))
    P=clip(P,lambda r,a:F('.68')-F('.3')*r-a)
    P=clip(P,lambda r,a:1-a-U(-r))
    # x=U(b). Split at D and J kinks and use all vertices in (x,v).
    import itertools
    gap=10**7
    for p in G:
        for Q,f in pieces(P,G[p]+D):
            for dlo,dhi,d0,d1 in [(0,v1,0,0),(v1,1,-436000,1414000)]:
                for sign in [-1,1]:
                    # Each line is i*x+j*v+A+B*r+C*a >= 0
                    lines=[(1000,0,-676,1169,0),(-1,1,0,0,0),(0,-1,1,0,-1),
                           (0,1,-dlo,0,0),(0,-1,dhi,0,0),
                           (sign*280000,sign*(-280000-F('.65')*d1),sign*(55000-F('.65')*d0),0,0)]
                    for (i,j,*h),(k,l,*g) in itertools.combinations(lines,2):
                        det=i*l-j*k
                        if not det: continue
                        xf=tuple(F(j*B-l*A,det) for A,B in zip(h,g))
                        vf=tuple(F(k*A-i*B,det) for A,B in zip(h,g))
                        W=Q
                        for u,t,*z in lines:
                            W=clip(W,lambda r,a:u*val(xf,r,a)+t*val(vf,r,a)+val(z,r,a))
                        for r,a in W:
                            x=val(xf,r,a); v=val(vf,r,a)
                            b=(1000*x-676)/1169
                            y=max(0,1414000*v-436000)
                            assert b>=-r and U(b)<=v<=1-a and y==d0+d1*v
                            price=y+max(0,55000-F('.65')*y-280000*(v-U(b)))
                            margin=val(f,r,a)+price-2*max(val(g,(r+b)/2,(a+v)/2) for g in G[p])
                            if margin<gap: gap=margin;case=(r,a,b,v,p)
    print('transfer minimum in millionths',gap,case)
    assert gap==F(248466227,38648000)>2
if __name__=='__main__': bounds()
