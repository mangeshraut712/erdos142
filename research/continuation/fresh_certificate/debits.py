"""Deletion charges by exact positive triangle cubature and Newton-Cotes 3/8."""
from gates import F,knots,L,val,U
from math import ceil
assert __debug__
S=10**9
lam=F('.562123')
D=lambda a:max(0,F('1.414')*a-F('.436'))
def height(r,a):
    return max(0,max(val(f,r,a) for f in L)/10**6-D(a))
assert all(c<1414000 for _,_,c in L)
cut=knots+[(k,0) for k in range(649,758,4)]+[(1000,0)]
nodes=[(F(y,1000),U(F(y,1000))-1+F(z,1000)) for y,z in cut]
assert all(F('.41226')<=t<1 for r,t in nodes)
for (x,u),(y,v) in zip(nodes,nodes[1:]):assert 2*abs(v-u)<=3*(y-x)
for r,t in nodes:
    assert height(r,t+(F('.112') if r<F('.757') else 0))==0
def vertical(a,s,h):
    return h*(278692-75628*a+1743*a*a+(1404124-50737*a)*(s+h/2)+396183*(s*s+s*h+h*h/3))/10**6
def point(r,t,i):
    a=t+F(i,500)
    return (a,D(a),F(ceil(S*height(r,a)),S))
def avg(*ps):
    return tuple(sum(x)/len(ps) for x in zip(*ps))
def triangle(t):
    assert all(F('.4')<=a<=F('.6') and F('.12')<=s<=s+h<=F('.45') for a,s,h in t)
    corners=sum(vertical(*p) for p in t)
    mids=sum(vertical(*avg(p,q)) for p,q in zip(t,t[1:]+t[:1]))
    return corners/20+2*mids/15+9*vertical(*avg(*t))/20
active=0
total=0
integral=0
for (x,u),(y,v) in zip(nodes[:-2],nodes[1:-1]):
    for i in range(56):
        a,b,c,d=point(x,u,i),point(y,v,i),point(x,u,i+1),point(y,v,i+1)
        for T in [[a,b,c],[b,c,d]]:
            total+=1
            if max(h for _,_,h in T)>0:
                active+=1
                integral+=triangle(T)*(y-x)/1000
cost=integral*S/(16*lam)
print('triangles, active',total,active,'ceiling',ceil(cost),'charged',ceil(F('1.16')*ceil(cost)))
assert (total,active,ceil(cost),ceil(F('1.16')*ceil(cost)))==(4368,2616,103317,119848)
def nc(fun,a,b):
    return (b-a)*(fun(a)+3*fun((2*a+b)/3)+3*fun((a+2*b)/3)+fun(b))/8
start=F('.0915');stop=F(436,1414)
cuts=[start,start+F(55,280),stop,stop+F(55,1000)/(F('1.414')*F('.65'))]
assert cuts==sorted(cuts) and cuts[-1]<F('.37')
def inner(v):
    y=D(v); f=F('.055')-F('.65')*y
    t=min(v-start,f/F('.28'))
    assert t>=0 and 0<=y<=y+f<F('.085')
    return nc(lambda d:nc(lambda s:F('.29')-F('.07')*v+F('1.56')*s,y,y+f-F('.28')*d),F(0),t)
charge=sum(nc(inner,a,b) for a,b in zip(cuts,cuts[1:]))*F('1.24')*S/(32*F('1.169')*lam)
print('gate ceiling',ceil(charge))
assert ceil(charge)==16795
