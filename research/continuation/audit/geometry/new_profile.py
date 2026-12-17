from fractions import Fraction as F
from pathlib import Path
import json,os
PINS=((500,159),(505,151),(510,144),(515,137),(520,130),(525,124),(530,118),
      (535,111),(540,105),(545,100),(550,94),(555,88),(560,83),(565,77),(570,72),
      (575,67),(580,61),(585,56),(590,51),(595,46),(600,41),(605,37),(610,32),
      (615,27),(620,22),(625,18),(630,13),(635,9),(640,4),(645,0))
POLY=json.loads((Path(os.environ['E'])/'planes.json').read_bytes())
planes=set(tuple(vec) for g,forms in POLY for vec in forms)
slope=F('1.568')
def levels(nodes=PINS):
    data=[]
    for y,z in list(nodes)+[(757,0)]:
        w=F(y,1000)
        t=F('1.169')*w-F('.324')+F(z,1000)
        D=F('1.414')*t-F('.436')
        high=max([F(0)]+[((a+b*w+c*t)/10**6-D)*max(1,slope/(F('1.414')-F(c,10**6))) for a,b,c in planes])
        h=F(-(-high*10**6//1),10**6)
        assert F('.4')<=t<=t+h/slope<=F('.6')
        for a,b,c in planes:
            assert (a+b*w+c*t)/10**6<=D+h
            assert (a+b*w+c*(t+h/slope))/10**6<=D+F('1.414')*h/slope
        assert F('.12')<=D<=D+h<=F('.45')
        data.append((w,t,h))
    assert data[-1][2]==0
    return data
def charge(nodes=PINS,rate=560675):
    pts=levels(nodes)
    def f(w,t,h):
        v=t+h/(3*slope)
        s=F('1.414')*v-F('.436')+h/3
        return h*h/(2*slope)*(F('.263')-F('.075')*v+F('1.59')*s)
    cost=F(0)
    for a,b in zip(pts,pts[1:]):
        m=tuple((x+y)/2 for x,y in zip(a,b))
        cost+=(b[0]-a[0])*(f(*a)+4*f(*m)+f(*b))/6
    return -(-cost*10**15//(16*rate))
if __name__=='__main__':
    print('new',charge(),'old nodes w/optimal a',charge([(500,156),(567,74),(643,0)]))
    print([(int(1000*w),int(1000000*h)) for w,t,h in levels()])
KNOTS=((500,159),(505,151),(520,130),(535,111),(540,105),(555,88),
       (565,77),(580,61),(600,41),(620,22),(640,4),(645,0))
